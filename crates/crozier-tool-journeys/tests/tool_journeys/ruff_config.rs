//! `crozier generate` formats a generation's Python with one `ruff format` process,
//! and that process follows the caller's Ruff configuration exactly as the per-file
//! `ruff format --line-length 120 --stdin-filename <name> -` call it replaced did.
//!
//! Each journey runs the built `crozier` from a working directory holding Ruff
//! configuration, and holds every generated `.py` file to what that per-file call,
//! run by the journey itself from the same directory, makes of the same unformatted
//! source. A name is relative (`src/acme/fleet/client.py`), and ruff searches a
//! relative `--stdin-filename` for configuration only from the file's directory up
//! to the working directory. What that meant on the base, observed by generating
//! this document with the base's own binary (crozier 0.0.177, ruff 0.11.5 and
//! 0.15.21), and held below:
//!
//! - **Working directory**: its `pyproject.toml`'s `quote-style = "single"` and
//!   `indent-width = 2` applied to every generated file.
//! - **Its `line-length`** never applied: crozier's own `--line-length 120` wins,
//!   wherever the configuration sits.
//! - **Output directory** (not the working directory): its `ruff.toml` was never
//!   read, since no name passes through it, so its `indent-width = 8` was ignored.
//! - **Output directory that is the working directory**: its `ruff.toml` applied,
//!   as the working directory's.
//! - **`force-exclude = true` with `extend-exclude = ["templates"]`** in the working
//!   directory: the generated `templates/` package was left exactly as emitted.
//! - **A configuration in a subpackage's directory under the working directory**
//!   applied to that subpackage alone; its `extend-exclude` left a file unformatted
//!   only where it also set `force-exclude`, and was ignored where it did not.

use std::collections::BTreeMap;
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};

use super::crozier_bin;

/// Tags become the subpackages `templates`, `fleet` and `harbor`; their clients
/// carry string literals and calls long enough to show quotes, indents and wrapping.
const SPEC: &str = r##"openapi: 3.0.3
info: { title: Acme, version: 1.0.0 }
servers: [{ url: "https://api.acme.test" }]
paths:
  /templates/{template_id}:
    get:
      tags: [templates]
      operationId: getTemplate
      parameters:
        - { name: template_id, in: path, required: true, schema: { type: string } }
        - { name: include_archived_revisions, in: query, schema: { type: boolean } }
      responses:
        "200":
          description: OK
          content: { application/json: { schema: { $ref: "#/components/schemas/Template" } } }
  /fleet/vessels:
    post:
      tags: [fleet]
      operationId: registerVessel
      requestBody:
        required: true
        content: { application/json: { schema: { $ref: "#/components/schemas/Vessel" } } }
      responses:
        "200":
          description: OK
          content: { application/json: { schema: { $ref: "#/components/schemas/Vessel" } } }
  /harbor/berths/{berth_id}:
    get:
      tags: [harbor]
      operationId: getBerth
      parameters:
        - { name: berth_id, in: path, required: true, schema: { type: string } }
      responses:
        "200":
          description: OK
          content: { application/json: { schema: { $ref: "#/components/schemas/Berth" } } }
components:
  schemas:
    Template:
      type: object
      required: [name]
      properties:
        name: { type: string }
        body_markdown: { type: string }
    Vessel:
      type: object
      required: [name, gross_tonnage]
      properties:
        name: { type: string }
        gross_tonnage: { type: integer }
        home_port_identifier: { type: string }
    Berth:
      type: object
      properties:
        berth_id: { type: string }
        maximum_vessel_length_meters: { type: number }
"##;

/// The files crozier hands to ruff: every `.py` file with code, apart from the
/// vendored `core/` runtime (all but the three clients crozier generates there) and
/// the vendored scaffolding (`src/acme/core`, `emit.rs`'s `format_python_files`).
fn crozier_formats(name: &str, raw: &str) -> bool {
    let vendored_core = name.starts_with("src/acme/core/")
        && !["client_wrapper.py", "client.py", "raw_client.py"]
            .iter()
            .any(|file| name.ends_with(&format!("/{file}")));
    name.ends_with(".py")
        && raw.chars().any(|c| !c.is_whitespace())
        && !vendored_core
        && ![
            "src/acme/_default_clients.py",
            "tests/test_aiohttp_autodetect.py",
            "tests/conftest.py",
        ]
        .contains(&name)
}

struct Scratch {
    root: tempfile::TempDir,
}

impl Scratch {
    fn new() -> Self {
        let root = tempfile::tempdir().unwrap();
        std::fs::write(root.path().join("acme.yml"), SPEC).unwrap();
        // ruff falls back to the user's own settings where it finds none; an empty
        // configuration home keeps the host's out of every run here.
        std::fs::create_dir_all(root.path().join("home")).unwrap();
        Self { root }
    }

    fn path(&self, relative: &str) -> PathBuf {
        let path = self.root.path().join(relative);
        std::fs::create_dir_all(&path).unwrap();
        path
    }

    /// Apply the user-settings isolation to a command.
    fn isolate(&self, command: &mut Command) {
        let home = self.root.path().join("home");
        command
            .env("XDG_CONFIG_HOME", &home)
            .env("APPDATA", &home)
            .env_remove("CROZIER_PROFILE");
    }

    /// `crozier generate` from `cwd` into `out` with a profile; the tree's `.py`
    /// files by their names, and how many times the profile says ruff started.
    fn generate(&self, cwd: &Path, out: &Path) -> (BTreeMap<String, String>, u64) {
        let profiles = tempfile::tempdir().unwrap();
        let mut command = Command::new(crozier_bin());
        command
            .current_dir(cwd)
            .args([
                "--no-config",
                "generate",
                "python",
                "--package-name",
                "acme",
            ])
            .arg("--spec")
            .arg(self.root.path().join("acme.yml"))
            .arg("--output")
            .arg(out);
        self.isolate(&mut command);
        let output = command
            .env("CROZIER_PROFILE", profiles.path())
            .output()
            .expect("crozier runs");
        assert!(
            output.status.success(),
            "{}",
            String::from_utf8_lossy(&output.stderr)
        );
        (python_files(out), ruff_spawns(profiles.path()))
    }

    /// The generation exactly as emitted: run from a directory whose configuration
    /// force-excludes every Python file, which both the per-file call and the batch
    /// leave untouched.
    fn unformatted(&self) -> BTreeMap<String, String> {
        let cwd = self.path("raw");
        std::fs::write(
            cwd.join("ruff.toml"),
            "force-exclude = true\nextend-exclude = [\"*.py\"]\n",
        )
        .unwrap();
        let raw = self.generate(&cwd, &cwd.join("out")).0;
        // Proof it is unformatted: ruff's defaults change it.
        let name = "src/acme/fleet/raw_client.py";
        assert_ne!(
            raw[name],
            self.per_file(&self.path("plain"), name, &raw[name])
        );
        raw
    }

    /// What the base's per-file call made of `source` named `name`, run from `cwd`.
    fn per_file(&self, cwd: &Path, name: &str, source: &str) -> String {
        let mut command = Command::new("ruff");
        command
            .current_dir(cwd)
            .args([
                "format",
                "--line-length",
                "120",
                "--stdin-filename",
                name,
                "-",
            ])
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::piped());
        self.isolate(&mut command);
        let mut child = command.spawn().expect("ruff is on PATH");
        std::io::Write::write_all(&mut child.stdin.take().unwrap(), source.as_bytes()).unwrap();
        let output = child.wait_with_output().unwrap();
        assert!(
            output.status.success(),
            "{name}: {}",
            String::from_utf8_lossy(&output.stderr)
        );
        String::from_utf8(output.stdout).unwrap()
    }

    /// Hold every generated file to the per-file call from `cwd` over the same
    /// unformatted source; one ruff process formatted the whole generation.
    fn assert_per_file_parity(
        &self,
        cwd: &Path,
        generated: &BTreeMap<String, String>,
        spawns: u64,
        raw: &BTreeMap<String, String>,
    ) {
        assert_eq!(spawns, 1, "one `ruff format` per generation");
        assert_eq!(
            generated.keys().collect::<Vec<_>>(),
            raw.keys().collect::<Vec<_>>()
        );
        for (name, source) in raw {
            let expected = if crozier_formats(name, source) {
                self.per_file(cwd, name, source)
            } else {
                source.clone()
            };
            assert!(
                generated[name] == expected,
                "{name} differs from the per-file call's output.\n--- per-file\n{expected}\n--- \
                 generated\n{}",
                generated[name]
            );
        }
    }
}

/// Every `.py` file under `root`, by its `/`-separated relative name.
fn python_files(root: &Path) -> BTreeMap<String, String> {
    fn walk(root: &Path, dir: &Path, into: &mut BTreeMap<String, String>) {
        for entry in std::fs::read_dir(dir).unwrap() {
            let path = entry.unwrap().path();
            if path.is_dir() {
                walk(root, &path, into);
            } else if path.extension().is_some_and(|e| e == "py") {
                let name = path.strip_prefix(root).unwrap().to_string_lossy();
                into.insert(
                    name.replace('\\', "/"),
                    std::fs::read_to_string(&path).unwrap(),
                );
            }
        }
    }
    let mut files = BTreeMap::new();
    walk(root, root, &mut files);
    files
}

/// The `ruff` spawns the one profile in `dir` records (`docs/configuration.md`).
fn ruff_spawns(dir: &Path) -> u64 {
    let entries: Vec<_> = std::fs::read_dir(dir).unwrap().collect();
    assert_eq!(entries.len(), 1, "one profile per process");
    let profile: serde_json::Value = serde_json::from_str(
        &std::fs::read_to_string(entries[0].as_ref().unwrap().path()).unwrap(),
    )
    .unwrap();
    profile["subprocesses"]
        .as_array()
        .unwrap()
        .iter()
        .filter(|entry| entry["program"] == "ruff")
        .map(|entry| entry["spawns"].as_u64().unwrap())
        .sum()
}

#[test]
fn working_directory_configuration_applies_and_the_output_directorys_does_not() {
    let scratch = Scratch::new();
    let raw = scratch.unformatted();
    let cwd = scratch.path("work");
    std::fs::write(
        cwd.join("pyproject.toml"),
        "[tool.ruff]\nline-length = 40\nindent-width = 2\n\n[tool.ruff.format]\nquote-style = \
         \"single\"\n",
    )
    .unwrap();
    let out = scratch.path("sdk");
    std::fs::write(out.join("ruff.toml"), "indent-width = 8\n").unwrap();
    let (generated, spawns) = scratch.generate(&cwd, &out);
    scratch.assert_per_file_parity(&cwd, &generated, spawns, &raw);

    let client = &generated["src/acme/fleet/client.py"];
    // The working directory's quote style and indent width applied...
    assert!(client.contains("from ..core.request_options import RequestOptions"));
    assert!(client.contains("\n  def register_vessel(\n"), "{client}");
    let raw_client = &generated["src/acme/fleet/raw_client.py"];
    assert!(raw_client.contains("method='POST'"), "{raw_client}");
    assert!(
        !client.contains("        def "),
        "no 8-space indent: {client}"
    );
    // ...and its line length did not: arguments a 40-column limit would split one
    // per line share one line under crozier's 120.
    assert!(
        client.contains("name=name, gross_tonnage=gross_tonnage, home_port_identifier="),
        "{client}"
    );
}

#[test]
fn an_output_directory_that_is_the_working_directory_applies_its_configuration() {
    let scratch = Scratch::new();
    let raw = scratch.unformatted();
    let cwd = scratch.path("sdk");
    std::fs::write(
        cwd.join("ruff.toml"),
        "line-length = 50\nindent-width = 3\n\n[format]\nquote-style = \"single\"\n",
    )
    .unwrap();
    let (generated, spawns) = scratch.generate(&cwd, &cwd);
    scratch.assert_per_file_parity(&cwd, &generated, spawns, &raw);
    let client = &generated["src/acme/fleet/client.py"];
    assert!(client.contains("\n   def register_vessel(\n"), "{client}");
}

#[test]
fn a_force_excluded_templates_package_is_left_as_the_per_file_call_left_it() {
    let scratch = Scratch::new();
    let raw = scratch.unformatted();
    let cwd = scratch.path("repo");
    // The shape of this repository's own `pyproject.toml`.
    std::fs::write(
        cwd.join("pyproject.toml"),
        "[tool.ruff]\nforce-exclude = true\nextend-exclude = [\"templates\"]\n",
    )
    .unwrap();
    let (generated, spawns) = scratch.generate(&cwd, &scratch.path("out"));
    scratch.assert_per_file_parity(&cwd, &generated, spawns, &raw);
    let templates = "src/acme/templates/client.py";
    assert_eq!(generated[templates], raw[templates], "left as emitted");
    let fleet = "src/acme/fleet/client.py";
    assert_ne!(generated[fleet], raw[fleet], "formatted");
}

#[test]
fn each_file_follows_the_configuration_its_own_per_file_call_found() {
    let scratch = Scratch::new();
    let raw = scratch.unformatted();
    let cwd = scratch.path("work");
    // The working directory's, for every file without a nearer one.
    std::fs::write(
        cwd.join("ruff.toml"),
        "[format]\nquote-style = \"single\"\n",
    )
    .unwrap();
    // Inside the `fleet` subpackage: its own quote style, a forced exclusion.
    let fleet = scratch.path("work/src/acme/fleet");
    std::fs::write(
        fleet.join("ruff.toml"),
        "force-exclude = true\nextend-exclude = [\"raw_client.py\"]\nindent-width = 2\n\n\
         [format]\nquote-style = \"double\"\n",
    )
    .unwrap();
    // Inside `harbor`: an exclusion without `force-exclude`, which the per-file call
    // never applied, and a different quote style.
    let harbor = scratch.path("work/src/acme/harbor");
    std::fs::write(
        harbor.join("pyproject.toml"),
        "[tool.ruff]\nextend-exclude = [\"raw_client.py\"]\n\n[tool.ruff.format]\nquote-style \
         = \"preserve\"\nindent-style = \"tab\"\n",
    )
    .unwrap();
    // The output directory's, which no per-file call read.
    let out = scratch.path("work/sdk");
    std::fs::write(out.join(".ruff.toml"), "indent-width = 8\n").unwrap();

    let (generated, spawns) = scratch.generate(&cwd, &out);
    scratch.assert_per_file_parity(&cwd, &generated, spawns, &raw);

    // The forced exclusion left `fleet/raw_client.py` as emitted; `harbor`'s
    // unforced one did not, and its tabs and `fleet`'s two spaces differ from
    // the single-quoted four-space files around them.
    assert_eq!(
        generated["src/acme/fleet/raw_client.py"],
        raw["src/acme/fleet/raw_client.py"]
    );
    assert_ne!(
        generated["src/acme/harbor/raw_client.py"],
        raw["src/acme/harbor/raw_client.py"]
    );
    assert!(generated["src/acme/harbor/raw_client.py"].contains("\n\tdef "));
    assert!(generated["src/acme/fleet/client.py"].contains("\n  def "));
    assert!(generated["src/acme/templates/client.py"].contains("\n    def "));
}

#[test]
fn extended_and_user_configurations_resolve_as_the_per_file_call_resolved_them() {
    let scratch = Scratch::new();
    let raw = scratch.unformatted();

    // A relative `extend` to a configuration above the working directory, whose
    // `extend-exclude` the per-file call ignored: no `force-exclude` on the chain.
    let unforced = scratch.path("unforced/work");
    let shared = scratch.path("unforced/shared");
    std::fs::write(
        shared.join("base.toml"),
        "extend-exclude = [\"templates\", \"client.py\"]\n\n[format]\nquote-style = \"single\"\n",
    )
    .unwrap();
    std::fs::write(
        unforced.join(".ruff.toml"),
        "extend = \"../shared/base.toml\"\nindent-width = 3\n",
    )
    .unwrap();
    let (generated, spawns) = scratch.generate(&unforced, &scratch.path("unforced/out"));
    scratch.assert_per_file_parity(&unforced, &generated, spawns, &raw);
    let templates = "src/acme/templates/client.py";
    assert_ne!(generated[templates], raw[templates], "formatted, as before");
    assert!(
        generated[templates].contains("\n   def "),
        "the extended chain applied"
    );

    // The same chain forcing its exclusions, which then held, and the working
    // directory's `format.exclude` naming a file, which held too.
    let forced = scratch.path("forced/work");
    let shared = scratch.path("forced/shared");
    std::fs::write(
        shared.join("base.toml"),
        "force-exclude = true\nextend-exclude = [\"templates\"]\n\n[format]\nquote-style = \
         \"single\"\n",
    )
    .unwrap();
    std::fs::write(
        forced.join(".ruff.toml"),
        "extend = \"../shared/base.toml\"\n\n[format]\nexclude = [\"raw_client.py\"]\n",
    )
    .unwrap();
    let (generated, spawns) = scratch.generate(&forced, &scratch.path("forced/out"));
    scratch.assert_per_file_parity(&forced, &generated, spawns, &raw);
    assert_eq!(generated[templates], raw[templates], "excluded, as before");
    let harbor = "src/acme/harbor/raw_client.py";
    assert_eq!(
        generated[harbor], raw[harbor],
        "excluded by name, as before"
    );

    // No configuration in the working directory: the user's own settings.
    let user = scratch.path("home/ruff");
    std::fs::write(
        user.join("ruff.toml"),
        "[format]\nquote-style = \"single\"\n",
    )
    .unwrap();
    let bare = scratch.path("bare");
    let (generated, spawns) = scratch.generate(&bare, &scratch.path("bare-out"));
    scratch.assert_per_file_parity(&bare, &generated, spawns, &raw);
    assert!(generated["src/acme/fleet/raw_client.py"].contains("method='POST'"));
}

#[test]
fn a_configuration_ruff_refuses_fails_the_generation_as_the_per_file_call_did() {
    let scratch = Scratch::new();
    let cwd = scratch.path("work");
    std::fs::write(
        cwd.join("pyproject.toml"),
        "[tool.ruff]\nnot-an-option = 1\n",
    )
    .unwrap();
    let out = scratch.path("out");
    let mut command = Command::new(crozier_bin());
    command
        .current_dir(&cwd)
        .args([
            "--no-config",
            "generate",
            "python",
            "--package-name",
            "acme",
        ])
        .arg("--spec")
        .arg(scratch.root.path().join("acme.yml"))
        .arg("--output")
        .arg(&out);
    scratch.isolate(&mut command);
    let output = command.output().unwrap();
    let stderr = String::from_utf8_lossy(&output.stderr);
    // The base's message, file and configuration named as the per-file call named
    // them; nothing of the staged copy shows.
    assert_eq!(output.status.code(), Some(1), "{stderr}");
    assert!(
        stderr.starts_with(
            "crozier: formatting src/acme/version.py with ruff failed: ruff exited with "
        ),
        "{stderr}"
    );
    assert!(
        stderr.contains("Failed to parse pyproject.toml"),
        "{stderr}"
    );
    assert!(stderr.contains("not-an-option"), "{stderr}");
    assert!(!stderr.contains("crozier-ruff-"), "{stderr}");
    assert!(!out.join("src").exists(), "nothing written");
}
