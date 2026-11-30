//! Formatting generated Python by delegating to `ruff format`.
//!
//! Fern runs `ruff format` (line length 120) over its output, so crozier must
//! wrap identically to match byte-for-byte. Rather than reproduce ruff's line
//! layout in Rust, crozier emits content-correct Python and hands the final
//! wrapping to `ruff` itself — the same tool Fern uses. `ruff format` is
//! deterministic and its style has been verified byte-identical, on the shapes
//! crozier emits, to the version Fern pins (see `.ruff-version` and
//! `docs/matching.md`).
//!
//! `ruff` is invoked as an external process (not the unstable `0.0.x` library
//! crates), so it is a runtime prerequisite of `crozier generate`; a missing or
//! failing `ruff` surfaces as [`Error::Format`] with an actionable message.
//!
//! A generation formats all its files with **one** `ruff format` process
//! ([`format_sources`]), run over a staged copy of the files to format. A
//! process per file cost most of a generation's time, most of all on Windows.
//! The one process must still format each file exactly as the per-file
//! `ruff format --stdin-filename <name> -` call ([`format_source`]) did, so it
//! follows the caller's Ruff configuration the same way. That call names the
//! file relative to the working directory, and ruff searches a relative
//! `--stdin-filename` for configuration only from the file's directory up to
//! the working directory, never above it. The staged tree therefore copies the
//! configuration files found on those directories into the same relative
//! places, and runs ruff from the staged root. Where none is at the root, a
//! stand-in stops ruff's search there, as a relative name stops it. See
//! [`format_sources`] for how exclusions keep the per-file rules.

use std::io::Write;
use std::path::{Component, Path, PathBuf};
use std::process::{Command, Stdio};

use crate::error::{Error, Result};

/// ruff's line length for the generated SDK files (Fern's `[tool.ruff]`
/// `line-length = 120`). The worked example snippets embedded in docstrings are
/// pre-wrapped at ruff's default 88 before emission and are opaque string
/// content here, so a single file-level width is correct.
pub const LINE_LENGTH: usize = 120;

/// Format one Python source string with `ruff format`, returning the formatted
/// text. `file` names the logical output for error messages. `width` is the
/// target line length. Runs `ruff format --stdin-filename <file> -`, piping the
/// source through stdin so nothing touches disk.
pub fn format_source(file: &str, source: &str, width: usize) -> Result<String> {
    let _format = crate::profile::phase(crate::profile::Phase::Format);
    let mut ruff = crate::profile::spawn(crate::profile::Program::Ruff);
    let mut child = Command::new("ruff")
        .arg("format")
        .arg("--line-length")
        .arg(width.to_string())
        // A filename lets ruff apply the right syntax rules and appear in its
        // diagnostics; `-` reads the actual source from stdin.
        .arg("--stdin-filename")
        .arg(file)
        .arg("-")
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .spawn()
        .map_err(|source| spawn_error(file, &source))?;
    ruff.started();

    child
        .stdin
        .take()
        .expect("stdin was piped")
        .write_all(source.as_bytes())
        .map_err(|source| Error::Format {
            file: file.to_string(),
            message: format!("could not write source to ruff: {source}"),
        })?;

    let output = child.wait_with_output().map_err(|source| Error::Format {
        file: file.to_string(),
        message: format!("waiting on ruff failed: {source}"),
    })?;

    if !output.status.success() {
        let stderr = String::from_utf8_lossy(&output.stderr);
        return Err(Error::Format {
            file: file.to_string(),
            message: format!("ruff exited with {}: {}", output.status, stderr.trim()),
        });
    }

    String::from_utf8(output.stdout).map_err(|source| Error::Format {
        file: file.to_string(),
        message: format!("ruff produced non-UTF-8 output: {source}"),
    })
}

/// The [`Error::Format`] for a `ruff` that could not be started.
fn spawn_error(file: &str, source: &std::io::Error) -> Error {
    Error::Format {
        file: file.to_string(),
        message: match source.kind() {
            std::io::ErrorKind::NotFound => "`ruff` was not found on PATH; install it (e.g. \
                                             `pip install ruff` or see \
                                             https://docs.astral.sh/ruff/installation/) — \
                                             crozier defers Python formatting to ruff"
                .to_string(),
            _ => format!("could not run `ruff`: {source}"),
        },
    }
}

/// The files ruff reads its configuration from, in its order of precedence.
const SETTINGS_FILES: [&str; 3] = [".ruff.toml", "ruff.toml", "pyproject.toml"];

/// Format every `(name, source)` in `sources` with one `ruff format` process,
/// returning the formatted texts in the same order. Each name is the path,
/// relative to the working directory, that [`format_source`] would pass as
/// `--stdin-filename`, and each text comes back as that call would return it.
///
/// The sources are written into a temporary directory at their names, and
/// `ruff format` runs over that directory from its root. Every Ruff
/// configuration file in the working directory, or in a directory under it
/// that a name passes through, is copied to the same place in the staged tree,
/// so each file resolves the configuration its per-file call found. A copy
/// changes only what a directory walk would read differently from a
/// `--stdin-filename` call:
///
/// - `extend` is made absolute, since the copy sits elsewhere.
/// - `include` is ruff's default: a `--stdin-filename` call never reads it.
/// - Without `force-exclude`, a `--stdin-filename` call formats a file whatever
///   its exclusions say, while a walk skips what they match. So such a copy and
///   every configuration it extends have their exclusions emptied.
/// - With `force-exclude`, the exclusions stay and match the copied tree as they
///   matched the working directory. Only a `format.exclude` pattern naming a
///   directory is dropped, because a `--stdin-filename` call matches those
///   against the relative name, which such a pattern never matches.
///
/// Where the working directory itself has no configuration, the staged root
/// gets a stand-in for what ruff falls back to: the user's own Ruff settings,
/// or its defaults. That stops ruff's search at the staged root, as a relative
/// name stops it at the working directory.
///
/// A missing or failing `ruff` is an [`Error::Format`] with the message
/// [`format_source`] gives, naming the first file, or the first file ruff
/// reported, as that call would have.
pub fn format_sources(sources: &[(&str, &str)], width: usize) -> Result<Vec<String>> {
    let Some(&(first, _)) = sources.first() else {
        return Ok(Vec::new());
    };
    let _format = crate::profile::phase(crate::profile::Phase::Format);
    let fail = |file: &str, message: String| Error::Format {
        file: file.to_string(),
        message,
    };
    let cwd = std::env::current_dir().map_err(|source| {
        fail(
            first,
            format!("could not read the working directory: {source}"),
        )
    })?;
    let stage = tempfile::Builder::new()
        .prefix("crozier-ruff-")
        .tempdir()
        .map_err(|source| fail(first, format!("could not stage sources for ruff: {source}")))?;
    let root = stage.path().join("t");
    let mut dirs = std::collections::BTreeSet::from([PathBuf::new()]);
    for &(name, source) in sources {
        let staged = root.join(name);
        staged
            .parent()
            .map_or(Ok(()), std::fs::create_dir_all)
            .and_then(|()| std::fs::write(&staged, source))
            .map_err(|source| fail(name, format!("could not write source to ruff: {source}")))?;
        let mut dir = Path::new(name).parent();
        while let Some(parent) = dir.filter(|parent| !parent.as_os_str().is_empty()) {
            if !dirs.insert(parent.to_path_buf()) {
                break;
            }
            dir = parent.parent();
        }
    }
    let mut mirror = Mirror {
        side: stage.path().join("x"),
        copies: 0,
        origins: Vec::new(),
    };
    for dir in &dirs {
        for file in SETTINGS_FILES {
            let from = cwd.join(dir).join(file);
            if from.is_file() {
                mirror
                    .copy(&from, &root.join(dir).join(file))
                    .map_err(|source| {
                        fail(
                            first,
                            format!(
                                "could not stage the Ruff configuration {}: {source}",
                                from.display()
                            ),
                        )
                    })?;
            }
        }
    }
    if !has_settings(&cwd) {
        mirror
            .stand_in(&root.join(".ruff.toml"))
            .map_err(|source| {
                fail(
                    first,
                    format!("could not stage the fallback Ruff configuration: {source}"),
                )
            })?;
    }

    let mut ruff = crate::profile::spawn(crate::profile::Program::Ruff);
    // ruff prints a file relative to its working directory, so its messages
    // name the file as the per-file `--stdin-filename` call did.
    let child = Command::new("ruff")
        .args([
            "format",
            "--no-cache",
            "--no-respect-gitignore",
            "--line-length",
        ])
        .arg(width.to_string())
        .arg(".")
        .current_dir(&root)
        .stdin(Stdio::null())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .spawn()
        .map_err(|source| spawn_error(first, &source))?;
    ruff.started();
    let output = child
        .wait_with_output()
        .map_err(|source| fail(first, format!("waiting on ruff failed: {source}")))?;
    drop(ruff);

    if !output.status.success() {
        let stderr = mirror.unstage(&String::from_utf8_lossy(&output.stderr), &root);
        let os_name = |name: &str| name.replace(['/', '\\'], std::path::MAIN_SEPARATOR_STR);
        let names = |line: &str, name: &str| {
            let name = os_name(name);
            line.starts_with(&format!("{name}:")) || line.contains(&format!(" {name}:"))
        };
        // The per-file call stopped at the first file that failed, so the
        // error names that file and keeps none of the others' lines.
        let file = sources
            .iter()
            .map(|&(name, _)| name)
            .find(|name| stderr.lines().any(|line| names(line, name)))
            .unwrap_or(first);
        // It names the file as it was given, where ruff prints the staged path.
        let lines: Vec<String> = stderr
            .lines()
            .filter(|line| {
                !sources
                    .iter()
                    .any(|&(name, _)| name != file && names(line, name))
            })
            .map(|line| line.replace(&format!(" {}:", os_name(file)), &format!(" {file}:")))
            .collect();
        return Err(fail(
            file,
            format!(
                "ruff exited with {}: {}",
                output.status,
                lines.join("\n").trim()
            ),
        ));
    }

    sources
        .iter()
        .map(|&(name, _)| {
            let bytes = std::fs::read(root.join(name))
                .map_err(|source| fail(name, format!("could not read ruff's output: {source}")))?;
            String::from_utf8(bytes)
                .map_err(|source| fail(name, format!("ruff produced non-UTF-8 output: {source}")))
        })
        .collect()
}

/// Whether ruff finds its configuration in `dir`: a `.ruff.toml`, a
/// `ruff.toml`, or a `pyproject.toml` with a `[tool.ruff]` table. One that
/// cannot be read counts, since ruff fails on it.
fn has_settings(dir: &Path) -> bool {
    let pyproject = dir.join("pyproject.toml");
    dir.join(".ruff.toml").is_file()
        || dir.join("ruff.toml").is_file()
        || (pyproject.is_file()
            && read_table(&pyproject).is_none_or(|doc| ruff_section(&doc, true).is_some()))
}

/// The TOML document at `path`, or `None` where it cannot be read or parsed.
fn read_table(path: &Path) -> Option<toml::Table> {
    std::fs::read_to_string(path).ok()?.parse().ok()
}

/// Whether ruff reads `path` as a `pyproject.toml` (its `[tool.ruff]` table)
/// rather than a `ruff.toml` (the whole document).
fn is_pyproject(path: &Path) -> bool {
    path.ends_with("pyproject.toml")
}

/// The table of `doc` holding ruff's options.
fn ruff_section(doc: &toml::Table, pyproject: bool) -> Option<&toml::Table> {
    if pyproject {
        doc.get("tool")?.as_table()?.get("ruff")?.as_table()
    } else {
        Some(doc)
    }
}

/// [`ruff_section`], mutably.
fn ruff_section_mut(doc: &mut toml::Table, pyproject: bool) -> Option<&mut toml::Table> {
    if pyproject {
        doc.get_mut("tool")?
            .as_table_mut()?
            .get_mut("ruff")?
            .as_table_mut()
    } else {
        Some(doc)
    }
}

/// The file the options `ruff`, read from `origin`, extend: the `extend` value
/// with `~` and environment variables expanded, joined to `origin`'s directory
/// and normalized without touching the filesystem, as ruff resolves it.
fn extend_target(ruff: &toml::Table, origin: &Path) -> Option<PathBuf> {
    let extend = expand(ruff.get("extend")?.as_str()?)?;
    Some(dedot(&origin.parent()?.join(extend)))
}

/// Whether the options `ruff`, read from `origin`, resolve to `force-exclude`:
/// the first value set along its `extend` chain, as ruff merges it.
fn force_exclude(ruff: &toml::Table, origin: &Path, seen: &mut Vec<PathBuf>) -> bool {
    if let Some(force) = ruff.get("force-exclude").and_then(toml::Value::as_bool) {
        return force;
    }
    let Some(next) = extend_target(ruff, origin).filter(|next| !seen.contains(next)) else {
        return false;
    };
    seen.push(next.clone());
    let Some(doc) = read_table(&next) else {
        return false;
    };
    ruff_section(&doc, is_pyproject(&next))
        .is_some_and(|options| force_exclude(options, &next, seen))
}

/// Empty every exclusion of the options `ruff`, as a configuration without
/// `force-exclude` applies none to a `--stdin-filename` call.
fn neutralize(ruff: &mut toml::Table) {
    ruff.insert("exclude".into(), toml::Value::Array(Vec::new()));
    ruff.remove("extend-exclude");
    if let toml::Value::Table(format) = ruff
        .entry("format")
        .or_insert_with(|| toml::Value::Table(toml::Table::new()))
    {
        format.insert("exclude".into(), toml::Value::Array(Vec::new()));
    }
}

/// `path` with `.` and `..` resolved lexically, as ruff normalizes a path.
fn dedot(path: &Path) -> PathBuf {
    let mut out = PathBuf::new();
    for component in path.components() {
        match component {
            Component::CurDir => {}
            Component::ParentDir => {
                out.pop();
            }
            other => out.push(other),
        }
    }
    out
}

/// `value` with a leading `~` and `$NAME`/`${NAME}` expanded, as ruff expands
/// `extend`; `None` where a variable is unset, which ruff refuses too.
fn expand(value: &str) -> Option<String> {
    let mut out = String::new();
    let mut rest = value;
    if let Some(after) = rest.strip_prefix('~') {
        if after.is_empty() || after.starts_with(['/', '\\']) {
            out.push_str(&home_dir()?.to_string_lossy());
            rest = after;
        }
    }
    while let Some(at) = rest.find('$') {
        out.push_str(&rest[..at]);
        let after = &rest[at + 1..];
        let (name, tail) = if let Some(braced) = after.strip_prefix('{') {
            let end = braced.find('}')?;
            (&braced[..end], &braced[end + 1..])
        } else {
            let end = after
                .find(|c: char| !(c.is_ascii_alphanumeric() || c == '_'))
                .unwrap_or(after.len());
            (&after[..end], &after[end..])
        };
        if name.is_empty() {
            out.push('$');
            rest = after;
            continue;
        }
        out.push_str(&std::env::var(name).ok()?);
        rest = tail;
    }
    out.push_str(rest);
    Some(out)
}

/// The user's home directory.
fn home_dir() -> Option<PathBuf> {
    let var = if cfg!(windows) { "USERPROFILE" } else { "HOME" };
    std::env::var_os(var)
        .filter(|home| !home.is_empty())
        .map(PathBuf::from)
}

/// The user's own Ruff settings, where ruff falls back to them when no
/// configuration is found for a file: `ruff/` in the user's configuration
/// directory, and on macOS its deprecated `Application Support` location.
fn user_settings() -> Option<PathBuf> {
    let config = if cfg!(windows) {
        std::env::var_os("APPDATA")
            .map(PathBuf::from)
            .or_else(|| Some(home_dir()?.join("AppData").join("Roaming")))?
    } else {
        std::env::var_os("XDG_CONFIG_HOME")
            .map(PathBuf::from)
            .filter(|dir| dir.is_absolute())
            .or_else(|| Some(home_dir()?.join(".config")))?
    };
    let mut dirs = vec![config.join("ruff")];
    if cfg!(target_os = "macos") {
        dirs.extend(home_dir().map(|home| home.join("Library/Application Support/ruff")));
    }
    dirs.iter()
        .flat_map(|dir| SETTINGS_FILES.map(|file| dir.join(file)))
        .find(|path| path.is_file())
}

/// Copies of Ruff configuration files for the staged tree; configurations they
/// extend are copied under `side`, which ruff never walks.
struct Mirror {
    side: PathBuf,
    copies: usize,
    /// Each copy under `side` and the file it copies.
    origins: Vec<(PathBuf, PathBuf)>,
}

impl Mirror {
    /// ruff's `stderr` with the staged tree's paths as the per-file call printed
    /// them: a file under `root` relative to the working directory, and a copied
    /// extended configuration as the file it copies.
    fn unstage(&self, stderr: &str, root: &Path) -> String {
        let mut text = stderr.to_string();
        for (copy, origin) in self.origins.iter().rev() {
            text = text.replace(&*copy.to_string_lossy(), &origin.to_string_lossy());
        }
        // ruff prints the directory it runs in as the system reports it, which can
        // be the canonical spelling of the temporary directory's path.
        let canonical = std::fs::canonicalize(root).unwrap_or_else(|_| root.to_path_buf());
        let canonical = canonical.to_string_lossy();
        let roots = [
            root.to_string_lossy().into_owned(),
            canonical.to_string(),
            canonical.trim_start_matches(r"\\?\").to_string(),
        ];
        for root in roots {
            text = text.replace(&format!("{root}{}", std::path::MAIN_SEPARATOR), "");
        }
        text
    }

    /// Copy the configuration file `from` to `to`, rewritten as
    /// [`format_sources`] describes.
    fn copy(&mut self, from: &Path, to: &Path) -> std::io::Result<()> {
        let pyproject = is_pyproject(from);
        let Some(mut doc) = read_table(from).filter(|doc| ruff_section(doc, pyproject).is_some())
        else {
            // No options to rewrite: ruff reads it, or fails on it, as it is.
            return std::fs::copy(from, to).map(drop);
        };
        let ruff = ruff_section_mut(&mut doc, pyproject).expect("checked above");
        self.rewrite(ruff, from)?;
        write_toml(to, &doc)
    }

    /// Write, at `to`, the stand-in for the configuration ruff falls back to
    /// when none is found: the user's settings, rewritten, or its defaults.
    fn stand_in(&mut self, to: &Path) -> std::io::Result<()> {
        let Some(user) = user_settings() else {
            let mut defaults = toml::Table::new();
            neutralize(&mut defaults);
            return write_toml(to, &defaults);
        };
        let Some(doc) = read_table(&user) else {
            return std::fs::copy(&user, to).map(drop);
        };
        let mut ruff = if is_pyproject(&user) {
            ruff_section(&doc, true).cloned().unwrap_or_default()
        } else {
            doc
        };
        self.rewrite(&mut ruff, &user)?;
        write_toml(to, &ruff)
    }

    /// Rewrite the options `ruff`, read from `origin`, for the staged tree.
    fn rewrite(&mut self, ruff: &mut toml::Table, origin: &Path) -> std::io::Result<()> {
        let force = force_exclude(ruff, origin, &mut vec![origin.to_path_buf()]);
        let target = extend_target(ruff, origin);
        ruff.insert(
            "include".into(),
            toml::Value::Array(vec!["*.py".into(), "*.pyi".into()]),
        );
        if force {
            if let Some(format) = ruff.get_mut("format").and_then(toml::Value::as_table_mut) {
                if let Some(toml::Value::Array(patterns)) = format.get_mut("exclude") {
                    patterns.retain(|pattern| {
                        !pattern
                            .as_str()
                            .is_some_and(|p| p.contains(std::path::MAIN_SEPARATOR))
                    });
                }
            }
            if let Some(target) = target {
                ruff.insert(
                    "extend".into(),
                    target.to_string_lossy().into_owned().into(),
                );
            }
        } else {
            neutralize(ruff);
            if let Some(target) = target {
                let extend = self
                    .neutral_copy(&target, &mut vec![origin.to_path_buf()])?
                    .unwrap_or(target);
                ruff.insert(
                    "extend".into(),
                    extend.to_string_lossy().into_owned().into(),
                );
            }
        }
        Ok(())
    }

    /// A copy of the extended configuration `from` with its exclusions, and
    /// those of every configuration it extends, emptied; `None` leaves ruff to
    /// read `from` itself (one it cannot parse, or a cycle, which ruff reports).
    fn neutral_copy(
        &mut self,
        from: &Path,
        seen: &mut Vec<PathBuf>,
    ) -> std::io::Result<Option<PathBuf>> {
        if seen.iter().any(|path| path == from) {
            return Ok(None);
        }
        seen.push(from.to_path_buf());
        let pyproject = is_pyproject(from);
        let Some(mut doc) = read_table(from) else {
            return Ok(None);
        };
        let Some(ruff) = ruff_section_mut(&mut doc, pyproject) else {
            return Ok(None);
        };
        neutralize(ruff);
        if let Some(target) = extend_target(ruff, from) {
            let extend = self.neutral_copy(&target, seen)?.unwrap_or(target);
            ruff.insert(
                "extend".into(),
                extend.to_string_lossy().into_owned().into(),
            );
        }
        self.copies += 1;
        let dir = self.side.join(self.copies.to_string());
        std::fs::create_dir_all(&dir)?;
        let to = dir.join(from.file_name().expect("a configuration file has a name"));
        write_toml(&to, &doc)?;
        self.origins.push((to.clone(), from.to_path_buf()));
        Ok(Some(to))
    }
}

/// Write `doc` to `path` as TOML.
fn write_toml(path: &Path, doc: &toml::Table) -> std::io::Result<()> {
    let text = toml::to_string(doc).map_err(std::io::Error::other)?;
    std::fs::write(path, text)
}

#[cfg(test)]
mod tests {
    use super::{dedot, expand, format_source, LINE_LENGTH};
    use crate::error::Error;
    use std::path::{Path, PathBuf};

    #[test]
    fn an_extend_path_expands_variables_and_normalizes_as_ruff_does() {
        // ruff expands `extend` with `shellexpand::full`: `$NAME` and `${NAME}`
        // name variables, a lone `$` stays, and an unset variable is refused.
        let path = std::env::var("PATH").unwrap();
        assert_eq!(
            expand("$PATH/x").as_deref(),
            Some(format!("{path}/x").as_str())
        );
        assert_eq!(
            expand("${PATH}x").as_deref(),
            Some(format!("{path}x").as_str())
        );
        assert_eq!(expand("a$/b").as_deref(), Some("a$/b"));
        assert_eq!(expand("$CROZIER_NO_SUCH_VARIABLE/x"), None);
        assert_eq!(
            expand("plain/../x.toml").as_deref(),
            Some("plain/../x.toml")
        );
        // A `~` only at the start, followed by a separator or nothing.
        assert!(!expand("~/x").unwrap().starts_with('~'));
        assert_eq!(expand("~x").as_deref(), Some("~x"));
        // `..` resolves against the path, not the filesystem.
        assert_eq!(
            dedot(Path::new("/a/b/./../c/ruff.toml")),
            PathBuf::from("/a/c/ruff.toml")
        );
    }

    #[test]
    fn formats_poorly_spaced_source() {
        // ruff normalizes spacing and adds the trailing newline — proof the real
        // formatter ran over the piped source.
        let out = format_source("x.py", "x={'a':1,'b':2}", LINE_LENGTH).unwrap();
        assert_eq!(out, "x = {\"a\": 1, \"b\": 2}\n");
    }

    #[test]
    fn wraps_at_the_requested_width() {
        // A call that overflows the width is split across lines with a trailing
        // comma; a wide width leaves it flat. Same input, width drives the layout.
        let src = "f(aaaaaaaaaa, bbbbbbbbbb, cccccccccc, dddddddddd, eeeeeeeeee)\n";
        assert_eq!(format_source("x.py", src, 200).unwrap(), src);
        assert!(format_source("x.py", src, 20).unwrap().contains(",\n"));
    }

    #[test]
    fn invalid_python_is_a_format_error() {
        // ruff exits non-zero on a syntax error; that surfaces as Error::Format
        // rather than a panic or silent pass-through.
        let err = format_source("x.py", "def (:\n", LINE_LENGTH).unwrap_err();
        assert!(matches!(err, Error::Format { .. }));
    }
}
