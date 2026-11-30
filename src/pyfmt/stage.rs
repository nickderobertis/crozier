//! The tree [`super::format_sources`] runs its one `ruff format` over, built so
//! that every file resolves the Ruff configuration and exclusions its per-file
//! `ruff format --stdin-filename <name> -` call resolved.
//!
//! A per-file call names the file relative to the working directory. ruff then
//! takes the nearest configuration file from the file's directory up to the
//! working directory, never above it. Where there is none, it falls back to the
//! user's own settings or its defaults. It applies exclusions only under that
//! configuration's `force-exclude`, checking the file and its directories up to
//! the configuration's own directory, and matches `format.exclude` against the
//! relative name. A directory walk differs on each count, so the tree is built
//! around them:
//!
//! - **One group per governing configuration.** Every file is staged at its
//!   name under a copy of the working directory, `g<k>/<working directory's
//!   name>/`, in the group of the configuration that governs it. A group holds
//!   only that configuration, at its own directory and once more one level up,
//!   so the directory itself is checked against it, as a per-file call checks
//!   it. No other configuration's exclusions reach a group's files.
//! - **Exclusions are rewritten into the copy.** Without `force-exclude` they are
//!   emptied. With it, the whole `extend` chain's exclusions move into the copy,
//!   a pattern with a directory in it made absolute at its place in the staged
//!   tree. A `format.exclude` pattern matches the relative name: it is anchored
//!   at the staged working directory, and one that ruff only anchors (a
//!   platform separator in it) is dropped, as it never matched. The chain's
//!   own copies carry none, and `include` is ruff's default, which a per-file
//!   call never reads.
//! - **The fallback is a stand-in configuration.** It is the user's settings, or
//!   the defaults. Its target version comes from the `requires-python` that ruff
//!   would have found: below the working directory per file for the defaults,
//!   above it for the user's settings.
//!
//! The staged root itself carries an empty configuration, so ruff's search never
//! leaves the tree and nothing outside it is excluded or read.

use std::collections::{BTreeMap, HashMap};
use std::ffi::{OsStr, OsString};
use std::path::{Component, Path, PathBuf, MAIN_SEPARATOR};

/// The files ruff reads its configuration from, in its order of precedence.
const SETTINGS_FILES: [&str; 3] = [".ruff.toml", "ruff.toml", "pyproject.toml"];

/// What a per-file call's configuration came from.
pub(super) struct Context {
    /// The working directory the names are relative to.
    pub cwd: PathBuf,
    /// The user's own Ruff settings file, if any.
    pub user_settings: Option<PathBuf>,
    /// The `PATH` crozier found `ruff` on.
    pub path: Option<OsString>,
}

impl Context {
    /// This process's working directory, user settings and `PATH`.
    pub fn current() -> std::io::Result<Self> {
        Ok(Self {
            cwd: std::env::current_dir()?,
            user_settings: user_settings(),
            path: std::env::var_os("PATH"),
        })
    }

    /// The `PATH` to look `ruff` up on: [`Context::path`] with each relative
    /// entry joined to the working directory, since ruff runs in the staged
    /// tree and a per-file call looked it up from the working directory.
    pub fn child_path(&self) -> Option<OsString> {
        let path = self.path.as_ref()?;
        let dirs: Vec<PathBuf> = std::env::split_paths(path).collect();
        if dirs.iter().all(|dir| dir.is_absolute()) {
            return Some(path.clone());
        }
        std::env::join_paths(dirs.into_iter().map(|dir| {
            if dir.is_absolute() {
                dir
            } else {
                self.cwd.join(dir)
            }
        }))
        .ok()
        .or_else(|| Some(path.clone()))
    }
}

/// What governs a file in its per-file call.
#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]
enum Governor {
    /// The configuration file in this directory, relative to the working
    /// directory: the nearest one to the file.
    Config(PathBuf),
    /// None: ruff's fallback, its target version from the `requires-python` of
    /// this `pyproject.toml`, if any.
    Fallback(Option<PathBuf>),
}

/// The staged tree; removed when dropped.
pub(super) struct Stage {
    dir: tempfile::TempDir,
    /// The directory ruff runs in and formats, spelled as ruff will see it.
    root: PathBuf,
    /// Each source's staged path, in the sources' order.
    staged: Vec<PathBuf>,
    /// Text ruff prints for the staged tree, and what the per-file call printed
    /// in its place.
    renames: Vec<(String, String)>,
}

/// Why the tree could not be staged: the index of the source to name, and
/// what went wrong.
pub(super) type StageError = (usize, String);

impl Stage {
    /// Stage `sources` (relative name, text) for one `ruff format` as `context`
    /// says each per-file call resolved its configuration.
    pub fn new(context: &Context, sources: &[(&str, &str)]) -> Result<Self, StageError> {
        let dir = tempfile::Builder::new()
            .prefix("crozier-ruff-")
            .tempdir()
            .map_err(|source| (0, format!("could not stage sources for ruff: {source}")))?;
        // ruff anchors patterns at its working directory as the system reports
        // it: off Windows that is the resolved path (macOS's temporary directory
        // sits behind a symlink), so the staged patterns are built on it too.
        let base_dir = if cfg!(windows) {
            dir.path().to_path_buf()
        } else {
            std::fs::canonicalize(dir.path())
                .map_err(|source| (0, format!("could not stage sources for ruff: {source}")))?
        };
        let mut stage = Self {
            dir,
            root: base_dir.join("t"),
            staged: Vec::new(),
            renames: Vec::new(),
        };
        let root = stage.root();
        let base = context
            .cwd
            .file_name()
            .map_or_else(|| OsString::from("root"), OsStr::to_os_string);
        let mut resolver = Resolver {
            cwd: &context.cwd,
            settings: HashMap::new(),
            python: HashMap::new(),
        };
        // With the user's settings, ruff takes `requires-python` from above the
        // working directory, once for every file.
        let user_target = context
            .user_settings
            .as_ref()
            .map(|_| requires_python_above(&context.cwd));
        let mut groups: BTreeMap<Governor, usize> = BTreeMap::new();
        for (index, &(name, source)) in sources.iter().enumerate() {
            let governor = resolver.governor(Path::new(name), user_target.as_ref());
            let next = groups.len();
            let group = *groups.entry(governor).or_insert(next);
            let path = root.join(format!("g{group}")).join(&base).join(name);
            path.parent()
                .map_or(Ok(()), std::fs::create_dir_all)
                .and_then(|()| std::fs::write(&path, source))
                .map_err(|source| (index, format!("could not write source to ruff: {source}")))?;
            stage.staged.push(path);
        }

        let mut copies = Copies {
            side: stage.dir.path().join("x"),
            count: 0,
            renames: Vec::new(),
        };
        let staging = |path: &Path, source: std::io::Error| {
            (
                0,
                format!(
                    "could not stage the Ruff configuration {}: {source}",
                    path.display()
                ),
            )
        };
        write_toml(&root.join(".ruff.toml"), &neutral())
            .map_err(|source| staging(&root.join(".ruff.toml"), source))?;
        for (governor, group) in &groups {
            let top = root.join(format!("g{group}"));
            let mirror = top.join(&base);
            let mut written = Vec::new();
            match governor {
                Governor::Config(dir) => {
                    let from = resolver
                        .settings(dir)
                        .expect("a governing directory has one");
                    let file = from.file_name().expect("a configuration file has a name");
                    let text = copies
                        .governing(&from, &context.cwd, &mirror)
                        .map_err(|source| staging(&from, source))?;
                    let upper = match dir.parent() {
                        Some(parent) => mirror.join(parent),
                        None => top.clone(),
                    };
                    let display = dir.join(file).to_string_lossy().into_owned();
                    for at in [mirror.join(dir), upper] {
                        written.push((at.join(file), text.clone(), display.clone()));
                    }
                    // A `ruff.toml` without a target version takes the one its
                    // directory's `pyproject.toml` requires.
                    let pyproject = context.cwd.join(dir).join("pyproject.toml");
                    if !is_pyproject(&from) && pyproject.is_file() {
                        let text = std::fs::read(&pyproject)
                            .map_err(|source| staging(&pyproject, source))?;
                        written.push((
                            mirror.join(dir).join("pyproject.toml"),
                            text,
                            dir.join("pyproject.toml").to_string_lossy().into_owned(),
                        ));
                    }
                }
                Governor::Fallback(target) => {
                    let user = context.user_settings.as_deref();
                    let text = copies
                        .fallback(user, target.is_some(), &context.cwd, &mirror)
                        .map_err(|source| staging(user.unwrap_or(&context.cwd), source))?;
                    let display = user.map_or_else(String::new, |u| u.display().to_string());
                    for at in [&mirror, &top] {
                        written.push((at.join(".ruff.toml"), text.clone(), display.clone()));
                    }
                    if let Some(version) = target.as_deref().and_then(requires_python) {
                        let mut project = toml::Table::new();
                        project.insert("requires-python".into(), version.into());
                        let mut doc = toml::Table::new();
                        doc.insert("project".into(), project.into());
                        let text = toml::to_string(&doc).map_err(std::io::Error::other);
                        let text = text.map_err(|source| staging(&mirror, source))?;
                        written.push((
                            mirror.join("pyproject.toml"),
                            text.into_bytes(),
                            String::new(),
                        ));
                    }
                }
            }
            for (path, text, display) in written {
                path.parent()
                    .map_or(Ok(()), std::fs::create_dir_all)
                    .and_then(|()| std::fs::write(&path, text))
                    .map_err(|source| staging(&path, source))?;
                stage.rename(&path, &display);
            }
            let mut prefix = mirror.into_os_string();
            prefix.push(MAIN_SEPARATOR.to_string());
            stage.rename(Path::new(&prefix), "");
        }
        for (copy, origin) in copies.renames {
            stage.rename(&copy, &origin);
        }
        // The longest first, so a copy's path is renamed before its directory's.
        stage
            .renames
            .sort_by_key(|(from, _)| std::cmp::Reverse(from.len()));
        Ok(stage)
    }

    /// The directory ruff runs in and formats.
    pub fn root(&self) -> PathBuf {
        self.root.clone()
    }

    /// Where source `index` was staged.
    pub fn staged(&self, index: usize) -> &Path {
        &self.staged[index]
    }

    /// Record that ruff prints `path` (absolute, or relative to the root it runs
    /// in, possibly through the root's canonical spelling) where the per-file
    /// call printed `display`.
    fn rename(&mut self, path: &Path, display: &str) {
        let root = self.root();
        let canonical = std::fs::canonicalize(&root).unwrap_or_else(|_| root.clone());
        let canonical = PathBuf::from(canonical.to_string_lossy().trim_start_matches(r"\\?\"));
        let text = path.to_string_lossy().into_owned();
        let mut forms = vec![text.clone()];
        if let Ok(relative) = path.strip_prefix(&root) {
            forms.push(relative.to_string_lossy().into_owned());
            forms.push(canonical.join(relative).to_string_lossy().into_owned());
        }
        // A directory prefix keeps its trailing separator through each form.
        let separator = text.ends_with(MAIN_SEPARATOR);
        for mut form in forms {
            if separator && !form.ends_with(MAIN_SEPARATOR) {
                form.push(MAIN_SEPARATOR);
            }
            if !form.is_empty() && form != MAIN_SEPARATOR.to_string() {
                self.renames.push((form, display.to_string()));
            }
        }
    }

    /// ruff's `stderr` with the staged tree's paths as the per-file calls
    /// printed them.
    pub fn unstage(&self, stderr: &str) -> String {
        self.renames
            .iter()
            .fold(stderr.to_string(), |text, (from, to)| {
                text.replace(from, to)
            })
    }
}

/// The per-file call's configuration lookups, cached per directory.
struct Resolver<'a> {
    cwd: &'a Path,
    /// Directory (relative) to its configuration file, if any.
    settings: HashMap<PathBuf, Option<PathBuf>>,
    /// Directory (relative) to whether its `pyproject.toml` names a
    /// `requires-python`.
    python: HashMap<PathBuf, bool>,
}

impl Resolver<'_> {
    /// The configuration file ruff reads in `dir` (relative): a `.ruff.toml`, a
    /// `ruff.toml`, or a `pyproject.toml` with a `[tool.ruff]` table. One that
    /// cannot be read counts, since ruff fails on it.
    fn settings(&mut self, dir: &Path) -> Option<PathBuf> {
        let cwd = self.cwd;
        self.settings
            .entry(dir.to_path_buf())
            .or_insert_with(|| {
                let dir = cwd.join(dir);
                SETTINGS_FILES
                    .iter()
                    .map(|file| dir.join(file))
                    .find(|path| {
                        path.is_file()
                            && (!is_pyproject(path)
                                || read_table(path)
                                    .is_none_or(|doc| ruff_section(&doc, true).is_some()))
                    })
            })
            .clone()
    }

    /// What governs `name` (relative) in its per-file call; `user_target` is
    /// the fallback's target file where the user has settings.
    fn governor(&mut self, name: &Path, user_target: Option<&Option<PathBuf>>) -> Governor {
        let dirs: Vec<&Path> = name
            .parent()
            .map_or_else(Vec::new, |dir| dir.ancestors().collect());
        if let Some(dir) = dirs.iter().find(|dir| self.settings(dir).is_some()) {
            return Governor::Config(dir.to_path_buf());
        }
        if let Some(target) = user_target {
            return Governor::Fallback(target.clone());
        }
        let cwd = self.cwd;
        let target = dirs.iter().find(|dir| {
            *self
                .python
                .entry(dir.to_path_buf())
                .or_insert_with(|| requires_python(&cwd.join(dir).join("pyproject.toml")).is_some())
        });
        Governor::Fallback(target.map(|dir| cwd.join(dir).join("pyproject.toml")))
    }
}

/// The `[project] requires-python` of the `pyproject.toml` at `path`.
fn requires_python(path: &Path) -> Option<String> {
    let doc = read_table(path)?;
    Some(
        doc.get("project")?
            .get("requires-python")?
            .as_str()?
            .to_string(),
    )
}

/// The nearest `pyproject.toml` naming a `requires-python` in `cwd` or above.
fn requires_python_above(cwd: &Path) -> Option<PathBuf> {
    cwd.ancestors()
        .map(|dir| dir.join("pyproject.toml"))
        .find(|path| requires_python(path).is_some())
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

/// Options that exclude nothing: the root's configuration, and the stand-in for
/// ruff's defaults.
fn neutral() -> toml::Table {
    let mut table = toml::Table::new();
    neutralize(&mut table);
    table
}

/// Empty every exclusion of the options `ruff`, as a configuration without
/// `force-exclude` applies none to a `--stdin-filename` call.
fn neutralize(ruff: &mut toml::Table) {
    ruff.insert("exclude".into(), toml::Value::Array(Vec::new()));
    ruff.remove("extend-exclude");
    format_table(ruff).insert("exclude".into(), toml::Value::Array(Vec::new()));
}

/// The `[format]` table of the options `ruff`, created where absent. One that is
/// not a table is replaced by a fresh one in the copy: ruff refuses either.
fn format_table(ruff: &mut toml::Table) -> &mut toml::Table {
    let entry = ruff
        .entry("format")
        .or_insert_with(|| toml::Value::Table(toml::Table::new()));
    if !entry.is_table() {
        *entry = toml::Value::Table(toml::Table::new());
    }
    entry.as_table_mut().expect("made a table above")
}

/// The string patterns of `value`, an exclusion list; other entries are kept as
/// they are for ruff to refuse.
fn patterns(value: &toml::Value) -> Vec<toml::Value> {
    value.as_array().cloned().unwrap_or_default()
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
            .filter(|dir| dir.is_absolute())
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

/// `path` as a glob matching only itself: each glob character in brackets.
fn literal_glob(path: &Path) -> String {
    path.to_string_lossy()
        .chars()
        .map(|c| match c {
            '*' | '?' | '[' | ']' | '{' | '}' => format!("[{c}]"),
            c => c.to_string(),
        })
        .collect()
}

/// Rewritten copies of configuration files; configurations they extend are
/// copied under `side`, which ruff never walks.
struct Copies {
    side: PathBuf,
    count: usize,
    /// Each side copy and the path the per-file call printed for its original.
    renames: Vec<(PathBuf, String)>,
}

impl Copies {
    /// The text staged for the configuration file `from` that governs a group
    /// whose staged working directory is `mirror`: rewritten, or `from`'s own
    /// bytes where it has no options to rewrite (ruff reads or refuses it).
    fn governing(&mut self, from: &Path, cwd: &Path, mirror: &Path) -> std::io::Result<Vec<u8>> {
        let pyproject = is_pyproject(from);
        let Some(mut doc) = read_table(from).filter(|doc| ruff_section(doc, pyproject).is_some())
        else {
            return std::fs::read(from);
        };
        let ruff = ruff_section_mut(&mut doc, pyproject).expect("checked above");
        self.rewrite(ruff, from, false, cwd, mirror)?;
        toml::to_string(&doc)
            .map(String::into_bytes)
            .map_err(std::io::Error::other)
    }

    /// The stand-in for ruff's fallback: the user's settings `user`, rewritten,
    /// without their target version where `requires-python` replaces it, or
    /// the defaults.
    fn fallback(
        &mut self,
        user: Option<&Path>,
        drop_target: bool,
        cwd: &Path,
        mirror: &Path,
    ) -> std::io::Result<Vec<u8>> {
        let Some(user) = user else {
            return toml::to_string(&neutral())
                .map(String::into_bytes)
                .map_err(std::io::Error::other);
        };
        let Some(doc) = read_table(user) else {
            return std::fs::read(user);
        };
        let mut ruff = if is_pyproject(user) {
            ruff_section(&doc, true).cloned().unwrap_or_default()
        } else {
            doc
        };
        if drop_target {
            ruff.remove("target-version");
        }
        self.rewrite(&mut ruff, user, true, cwd, mirror)?;
        toml::to_string(&ruff)
            .map(String::into_bytes)
            .map_err(std::io::Error::other)
    }

    /// Rewrite the options `ruff`, read from `origin`, for a group whose staged
    /// working directory is `mirror`. The user's settings (`user`) resolve their
    /// patterns from the working directory; any other configuration from the
    /// directory of each file of its `extend` chain.
    fn rewrite(
        &mut self,
        ruff: &mut toml::Table,
        origin: &Path,
        user: bool,
        cwd: &Path,
        mirror: &Path,
    ) -> std::io::Result<()> {
        // The `extend` chain, nearest first, as ruff merges it.
        let mut chain = vec![(ruff.clone(), origin.to_path_buf())];
        let mut next = extend_target(ruff, origin);
        while let Some(path) = next.filter(|path| chain.iter().all(|(_, seen)| seen != path)) {
            let Some(doc) = read_table(&path) else {
                break;
            };
            let options = ruff_section(&doc, is_pyproject(&path))
                .cloned()
                .unwrap_or_default();
            next = extend_target(&options, &path);
            chain.push((options, path));
        }
        let anchor = |path: &Path| {
            if user {
                cwd.to_path_buf()
            } else {
                path.parent().map_or_else(PathBuf::new, Path::to_path_buf)
            }
        };
        let force = chain
            .iter()
            .find_map(|(options, _)| options.get("force-exclude").and_then(toml::Value::as_bool))
            .unwrap_or(false);
        ruff.insert(
            "include".into(),
            toml::Value::Array(vec!["*.py".into(), "*.pyi".into()]),
        );
        if force {
            ruff.insert("force-exclude".into(), true.into());
            // `exclude` and `format.exclude` are the nearest set; `extend-exclude`
            // gathers every one along the chain.
            let exclude = chain.iter().find_map(|(options, path)| {
                options.get("exclude").map(|value| {
                    patterns(value)
                        .into_iter()
                        .map(|p| exclusion(p, &anchor(path), cwd, mirror))
                        .collect::<Vec<_>>()
                })
            });
            match exclude {
                Some(exclude) => ruff.insert("exclude".into(), exclude.into()),
                None => ruff.remove("exclude"),
            };
            let extend: Vec<toml::Value> = chain
                .iter()
                .flat_map(|(options, path)| {
                    options
                        .get("extend-exclude")
                        .map(patterns)
                        .unwrap_or_default()
                        .into_iter()
                        .map(|p| exclusion(p, &anchor(path), cwd, mirror))
                })
                .collect();
            ruff.insert("extend-exclude".into(), extend.into());
            let format = chain.iter().find_map(|(options, _)| {
                options
                    .get("format")
                    .and_then(|format| format.get("exclude"))
                    .map(|value| {
                        patterns(value)
                            .into_iter()
                            .flat_map(|p| format_exclusion(p, mirror))
                            .collect::<Vec<_>>()
                    })
            });
            match format {
                Some(format) => format_table(ruff).insert("exclude".into(), format.into()),
                None => format_table(ruff).remove("exclude"),
            };
        } else {
            neutralize(ruff);
        }
        if let Some(target) = extend_target(ruff, origin) {
            let extend = self
                .chain_copy(&target, &mut vec![origin.to_path_buf()])?
                .unwrap_or(target);
            ruff.insert(
                "extend".into(),
                extend.to_string_lossy().into_owned().into(),
            );
        }
        Ok(())
    }

    /// A copy of the extended configuration `from`, and of each it extends, with
    /// no exclusions of its own (the extending copy carries the chain's); `None`
    /// leaves ruff to read `from` itself (one it cannot parse, or a cycle, which
    /// ruff reports).
    fn chain_copy(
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
        ruff.remove("exclude");
        ruff.remove("extend-exclude");
        if let Some(format) = ruff.get_mut("format").and_then(toml::Value::as_table_mut) {
            format.remove("exclude");
        }
        if let Some(target) = extend_target(ruff, from) {
            let extend = self.chain_copy(&target, seen)?.unwrap_or(target);
            ruff.insert(
                "extend".into(),
                extend.to_string_lossy().into_owned().into(),
            );
        }
        self.count += 1;
        let dir = self.side.join(self.count.to_string());
        std::fs::create_dir_all(&dir)?;
        let to = dir.join(from.file_name().expect("a configuration file has a name"));
        write_toml(&to, &doc)?;
        self.renames.push((to.clone(), from.display().to_string()));
        Ok(Some(to))
    }
}

/// An `exclude` or `extend-exclude` pattern resolved from `anchor` as the
/// per-file call resolved it, for the group staged at `mirror`. One without a
/// directory in it is kept, since ruff matches it against each name as well.
/// One with a directory in it ruff anchors, so it is made absolute, at its
/// place in the staged tree where it falls in the working directory.
fn exclusion(pattern: toml::Value, anchor: &Path, cwd: &Path, mirror: &Path) -> toml::Value {
    let Some(text) = pattern.as_str() else {
        return pattern;
    };
    if !text.contains(['/', MAIN_SEPARATOR]) {
        return pattern;
    }
    let absolute = dedot(&anchor.join(expand(text).unwrap_or_else(|| text.to_string())));
    let staged = match absolute.strip_prefix(cwd) {
        Ok(rest) => mirror.join(rest),
        Err(_) => absolute,
    };
    staged.to_string_lossy().into_owned().into()
}

/// A `format.exclude` pattern as the per-file call matched it: against the file's
/// name relative to the working directory, and against its base name where the
/// pattern holds no platform separator. Anchored at the staged working
/// directory `mirror`, it matches the staged file the same way. One with a
/// platform separator ruff only anchored, and an absolute pattern never matches
/// a relative name, so neither is kept.
fn format_exclusion(pattern: toml::Value, mirror: &Path) -> Vec<toml::Value> {
    let Some(text) = pattern.as_str() else {
        return vec![pattern];
    };
    if text.contains(MAIN_SEPARATOR) {
        return Vec::new();
    }
    let anchored = format!("{}{MAIN_SEPARATOR}{text}", literal_glob(mirror)).into();
    if text.contains('/') {
        vec![anchored]
    } else {
        vec![pattern, anchored]
    }
}

/// Write `doc` to `path` as TOML.
fn write_toml(path: &Path, doc: &toml::Table) -> std::io::Result<()> {
    let text = toml::to_string(doc).map_err(std::io::Error::other)?;
    std::fs::write(path, text)
}

#[cfg(test)]
mod tests {
    use super::{dedot, expand};
    use std::path::{Path, PathBuf};

    #[test]
    fn an_extend_path_expands_variables_and_normalizes_as_ruff_does() {
        // ruff expands `extend` with `shellexpand::full`: `$NAME` and `${NAME}`
        // name variables, a lone `$` stays, and an unset variable is refused.
        let path = std::env::var("PATH").unwrap();
        assert_eq!(expand("$PATH/x"), Some(format!("{path}/x")));
        assert_eq!(expand("${PATH}x"), Some(format!("{path}x")));
        assert_eq!(expand("a$/b").as_deref(), Some("a$/b"));
        assert_eq!(expand("$CROZIER_NO_SUCH_VARIABLE/x"), None);
        // A `~` only at the start, followed by a separator or nothing.
        assert!(!expand("~/x").unwrap().starts_with('~'));
        assert_eq!(expand("~x").as_deref(), Some("~x"));
        // `..` resolves against the path, not the filesystem.
        assert_eq!(
            dedot(Path::new("/a/b/./../c/ruff.toml")),
            PathBuf::from("/a/c/ruff.toml")
        );
    }
}
