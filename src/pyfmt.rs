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
//! `ruff format --stdin-filename <name> -` call ([`format_source`]) did,
//! following the caller's Ruff configuration and exclusions the same way; the
//! staged tree it runs over is built for that (see `src/pyfmt/stage.rs`).

use std::io::Write;
use std::process::{Command, Stdio};

use crate::error::{Error, Result};

mod stage;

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

/// Format every `(name, source)` in `sources` with one `ruff format` process,
/// returning the formatted texts in the same order. Each name is the path,
/// relative to the working directory, that [`format_source`] would pass as
/// `--stdin-filename`, and each text comes back as that call would return it:
/// the sources are staged in a temporary tree built so that each resolves the
/// Ruff configuration and exclusions its per-file call resolved (see
/// `src/pyfmt/stage.rs`), and ruff runs over that tree.
///
/// A missing or failing `ruff` is an [`Error::Format`] with the message
/// [`format_source`] gives, naming the first file, or the first file ruff
/// reported, as that call would have.
pub fn format_sources(sources: &[(&str, &str)], width: usize) -> Result<Vec<String>> {
    let Some(&(first, _)) = sources.first() else {
        return Ok(Vec::new());
    };
    let _format = crate::profile::phase(crate::profile::Phase::Format);
    let context = stage::Context::current().map_err(|source| Error::Format {
        file: first.to_string(),
        message: format!("could not read the working directory: {source}"),
    })?;
    format_sources_in(&context, sources, width)
}

/// [`format_sources`] for the per-file calls `context` describes.
fn format_sources_in(
    context: &stage::Context,
    sources: &[(&str, &str)],
    width: usize,
) -> Result<Vec<String>> {
    let Some(&(first, _)) = sources.first() else {
        return Ok(Vec::new());
    };
    let fail = |file: &str, message: String| Error::Format {
        file: file.to_string(),
        message,
    };
    let stage = stage::Stage::new(context, sources)
        .map_err(|(index, message)| fail(sources[index].0, message))?;

    let mut ruff = crate::profile::spawn(crate::profile::Program::Ruff);
    let mut command = Command::new("ruff");
    command
        .args([
            "format",
            "--no-cache",
            "--no-respect-gitignore",
            "--line-length",
        ])
        .arg(width.to_string())
        .arg(".")
        .current_dir(stage.root())
        .stdin(Stdio::null())
        .stdout(Stdio::piped())
        .stderr(Stdio::piped());
    if let Some(path) = context.child_path() {
        command.env("PATH", path);
    }
    let child = command
        .spawn()
        .map_err(|source| spawn_error(first, &source))?;
    ruff.started();
    let output = child
        .wait_with_output()
        .map_err(|source| fail(first, format!("waiting on ruff failed: {source}")))?;
    drop(ruff);

    if !output.status.success() {
        let stderr = stage.unstage(&String::from_utf8_lossy(&output.stderr));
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
        .enumerate()
        .map(|(index, &(name, _))| {
            let bytes = std::fs::read(stage.staged(index))
                .map_err(|source| fail(name, format!("could not read ruff's output: {source}")))?;
            String::from_utf8(bytes)
                .map_err(|source| fail(name, format!("ruff produced non-UTF-8 output: {source}")))
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::{format_source, format_sources_in, stage::Context, LINE_LENGTH};
    use crate::error::Error;
    use std::path::{Path, PathBuf};

    /// Python whose layout a target version decides: ruff splits a long `with` of
    /// two items differently before Python 3.9.
    const SOURCE: &str = "with open(\"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\") as f, \
                          open(\"bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\") as g:\n    \
                          x = {'k': \"v\"}\n";

    /// The names the sources are given, relative to the working directory.
    const NAMES: [&str; 4] = [
        "src/acme/client.py",
        "src/acme/fleet/client.py",
        "src/acme/fleet/raw_client.py",
        "src/acme/templates/client.py",
    ];

    /// The base's per-file call for `name` run in `cwd`, with `home` as the
    /// user's home and `path` as `PATH`.
    fn per_file(cwd: &Path, home: &Path, path: &std::ffi::OsStr, name: &str) -> String {
        let mut child = std::process::Command::new("ruff")
            .current_dir(cwd)
            .args([
                "format",
                "--line-length",
                "120",
                "--stdin-filename",
                name,
                "-",
            ])
            .env("PATH", path)
            .env("HOME", home)
            .env("USERPROFILE", home)
            .env("XDG_CONFIG_HOME", home.join(".config"))
            .env("APPDATA", home.join("AppData").join("Roaming"))
            .stdin(std::process::Stdio::piped())
            .stdout(std::process::Stdio::piped())
            .stderr(std::process::Stdio::piped())
            .spawn()
            .expect("ruff runs");
        std::io::Write::write_all(&mut child.stdin.take().unwrap(), SOURCE.as_bytes()).unwrap();
        let output = child.wait_with_output().unwrap();
        assert!(output.status.success(), "{name}: {output:?}");
        String::from_utf8(output.stdout).unwrap()
    }

    /// The user's Ruff settings directory under `home`, as ruff finds it here.
    fn user_dir(home: &Path) -> PathBuf {
        if cfg!(windows) {
            home.join("AppData").join("Roaming").join("ruff")
        } else {
            home.join(".config").join("ruff")
        }
    }

    fn write(path: &Path, text: &str) {
        std::fs::create_dir_all(path.parent().unwrap()).unwrap();
        std::fs::write(path, text).unwrap();
    }

    /// One `ruff format` formats every file as its per-file call in the same
    /// working directory did, in each place a directory walk resolves
    /// configuration differently from a `--stdin-filename` call.
    #[test]
    fn one_process_formats_each_file_as_its_per_file_call_did() {
        type Setup = fn(&Path, &Path);
        let cases: [(&str, Setup, bool); 6] = [
            // `ruff` found through a relative `PATH` entry, from the working directory.
            ("relative PATH", |_, _| {}, false),
            // No configuration: the target version is the nearest `requires-python`
            // below the working directory.
            (
                "requires-python under the working directory",
                |cwd, _| {
                    write(
                        &cwd.join("src/acme/pyproject.toml"),
                        "[project]\nrequires-python = \">=3.7\"\n",
                    )
                },
                true,
            ),
            // The user's settings: `requires-python` above the working directory
            // replaces their target version.
            (
                "user settings under requires-python",
                |cwd, home| {
                    write(
                        &cwd.parent().unwrap().join("pyproject.toml"),
                        "[project]\nrequires-python = \">=3.7\"\n",
                    );
                    write(
                        &user_dir(home).join("ruff.toml"),
                        "target-version = \"py312\"\n[format]\nquote-style = \"single\"\n",
                    );
                },
                true,
            ),
            // An outer forced exclusion never reaches a nested configuration's files.
            (
                "nested configuration under a forced exclusion",
                |cwd, _| {
                    write(
                        &cwd.join("pyproject.toml"),
                        "[tool.ruff]\nforce-exclude = true\nextend-exclude = [\"fleet\"]\n",
                    );
                    write(
                        &cwd.join("src/acme/fleet/ruff.toml"),
                        "[format]\nquote-style = \"single\"\n",
                    );
                },
                true,
            ),
            // `format.exclude` patterns with a directory in them, nested and extended:
            // matched against the relative name, where the platform's ruff does.
            (
                "format.exclude with a directory",
                |cwd, _| {
                    write(&cwd.parent().unwrap().join("shared.toml"), "[format]\nexclude = [\"src/acme/templates/*.py\"]\nquote-style = \"single\"\n");
                    write(
                        &cwd.join("ruff.toml"),
                        "force-exclude = true\nextend = \"../shared.toml\"\n",
                    );
                    write(&cwd.join("src/acme/fleet/ruff.toml"), "force-exclude = true\n[format]\nexclude = [\"src/acme/fleet/raw_client.py\", \"cl*.py\"]\n");
                },
                true,
            ),
            // An extended configuration above the working directory excludes a
            // directory under it.
            (
                "anchored exclusion from above",
                |cwd, _| {
                    write(&cwd.parent().unwrap().join("shared.toml"), "force-exclude = true\nextend-exclude = [\"work/src/acme/templates\"]\n[format]\nquote-style = \"single\"\n");
                    write(&cwd.join(".ruff.toml"), "extend = \"../shared.toml\"\n");
                },
                true,
            ),
        ];
        let ruff = std::env::split_paths(&std::env::var_os("PATH").unwrap())
            .map(|dir| dir.join(format!("ruff{}", std::env::consts::EXE_SUFFIX)))
            .find(|path| path.is_file())
            .expect("ruff on PATH");
        let plain = tempfile::tempdir().unwrap();
        let empty = plain.path().join("home");
        let defaults: Vec<String> = NAMES
            .iter()
            .map(|name| {
                per_file(
                    plain.path(),
                    &empty,
                    ruff.parent().unwrap().as_os_str(),
                    name,
                )
            })
            .collect();
        for (case, setup, discriminates) in cases {
            let root = tempfile::tempdir().unwrap();
            let cwd = root.path().join("work");
            let home = root.path().join("home");
            std::fs::create_dir_all(&cwd).unwrap();
            setup(&cwd, &home);
            // crozier finds ruff only through a relative entry holding a copy of it;
            // the per-file calls are given the directory it names.
            let bin = cwd.join("bin");
            std::fs::create_dir_all(&bin).unwrap();
            std::fs::copy(&ruff, bin.join(ruff.file_name().unwrap())).unwrap();
            let path = std::ffi::OsString::from("bin");
            let user = std::fs::read_dir(user_dir(&home))
                .ok()
                .and_then(|mut entries| entries.next())
                .map(|entry| entry.unwrap().path());
            let context = Context {
                cwd: cwd.clone(),
                user_settings: user,
                path: Some(path.clone()),
            };
            let sources: Vec<(&str, &str)> = NAMES.iter().map(|name| (*name, SOURCE)).collect();
            let batch = format_sources_in(&context, &sources, LINE_LENGTH)
                .unwrap_or_else(|error| panic!("{case}: {error}"));
            let expected: Vec<String> = NAMES
                .iter()
                .map(|name| per_file(&cwd, &home, bin.as_os_str(), name))
                .collect();
            for ((name, got), want) in NAMES.iter().zip(&batch).zip(&expected) {
                assert_eq!(got, want, "{case}: {name}");
            }
            if discriminates {
                assert_ne!(
                    expected, defaults,
                    "{case} changes what ruff makes of the files"
                );
            }
        }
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
