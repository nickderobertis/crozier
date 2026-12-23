//! The golden replays are their own cache target, `crozier-e2e:test-goldens`,
//! keyed only on what they read: the crate, the e2e sources, the goldens and
//! their departures (`goldenReads`), and ruff (`generator`) (#817). An edit to
//! the installers or the delivery tooling leaves its key, so the lanes replay
//! its last result rather than rerun every golden; the rest of the suite,
//! `test-journeys`, keeps the e2e tooling in its key. The sibling-file
//! comparisons are a third, `test-sibling-comparisons`, keyed on their own
//! measurements rather than on every e2e document and tool. `test` runs all
//! three, and their filters split the suite between them, so no comparison is
//! dropped.
//!
//! Each target's inputs are read from the real `project.json` and `nx.json`
//! and expanded as Nx expands them; each file below is matched against them.

use serde_json::Value;

const NX_JSON: &str = include_str!("../../../nx.json");
const E2E_PROJECT: &str = include_str!("../../../crates/crozier-e2e/project.json");
const PROJECT_ROOT: &str = "crates/crozier-e2e";

/// Every file pattern `inputs` names, named inputs expanded, relative to the
/// repository root. Runtime inputs and dependency (`^`) inputs name no file.
fn file_patterns(inputs: &Value, named: &Value, out: &mut Vec<String>) {
    for input in inputs.as_array().expect("inputs are a list") {
        let Some(input) = input.as_str() else {
            continue;
        };
        if input.starts_with('^') {
            continue;
        }
        if let Some(group) = named.get(input) {
            file_patterns(group, named, out);
        } else if let Some(path) = input.strip_prefix("{workspaceRoot}/") {
            out.push(path.to_owned());
        } else if let Some(path) = input.strip_prefix("{projectRoot}/") {
            out.push(format!("{PROJECT_ROOT}/{path}"));
        } else {
            panic!("an input this check does not read: {input}");
        }
    }
}

/// Whether `path` matches the glob `pattern` (`**` any directories, `*` and `?`
/// within one segment), as Nx matches an input.
fn glob(pattern: &str, path: &str) -> bool {
    fn segment(pattern: &[u8], name: &[u8]) -> bool {
        match (pattern.first(), name.first()) {
            (None, None) => true,
            (Some(b'*'), _) => {
                segment(&pattern[1..], name) || (!name.is_empty() && segment(pattern, &name[1..]))
            }
            (Some(b'?'), Some(_)) => segment(&pattern[1..], &name[1..]),
            (Some(p), Some(n)) if p == n => segment(&pattern[1..], &name[1..]),
            _ => false,
        }
    }
    fn walk(pattern: &[&str], path: &[&str]) -> bool {
        match (pattern.first(), path.first()) {
            (None, None) => true,
            (Some(&"**"), _) => {
                walk(&pattern[1..], path) || (!path.is_empty() && walk(pattern, &path[1..]))
            }
            (Some(p), Some(n)) => {
                segment(p.as_bytes(), n.as_bytes()) && walk(&pattern[1..], &path[1..])
            }
            _ => false,
        }
    }
    let pattern: Vec<&str> = pattern.split('/').collect();
    let path: Vec<&str> = path.split('/').collect();
    walk(&pattern, &path)
}

fn target<'a>(project: &'a Value, name: &str) -> &'a Value {
    project["targets"]
        .get(name)
        .unwrap_or_else(|| panic!("crozier-e2e has no `{name}` target"))
}

fn reads(project: &Value, named: &Value, name: &str) -> Vec<String> {
    let mut patterns = Vec::new();
    file_patterns(&target(project, name)["inputs"], named, &mut patterns);
    patterns
}

fn keys(patterns: &[String], path: &str) -> bool {
    patterns.iter().any(|pattern| glob(pattern, path))
}

#[test]
fn installer_and_delivery_tooling_edits_leave_the_golden_replays_key_and_generator_edits_move_it() {
    let nx: Value = serde_json::from_str(NX_JSON).expect("nx.json is JSON");
    let project: Value = serde_json::from_str(E2E_PROJECT).expect("project.json is JSON");
    let named = &nx["namedInputs"];
    let goldens = reads(&project, named, "test-goldens");
    let journeys = reads(&project, named, "test-journeys");

    for tooling in [
        "scripts/install.sh",
        "scripts/install-ruff.sh",
        "scripts/lib.sh",
        "justfile",
        ".github/workflows/ci.yml",
        "tools/ci/gate.mjs",
        "tools/corpus/fetch-corpus.sh",
        "tools/corpus/corpus-lib.sh",
        "tools/fern-goldens/fern-goldens",
        "tools/fern-goldens/fixture-new.sh",
        "tests/sdk_env/project.json",
        "tests/corpus_match/match.sh",
        "pyproject.toml",
    ] {
        assert!(
            !keys(&goldens, tooling),
            "{tooling} is delivery tooling, not a golden input, yet keys test-goldens"
        );
    }
    // The delivery-tool journeys stay on their own tooling inputs.
    for tooling in [
        "justfile",
        "scripts/lib.sh",
        "tools/corpus/fetch-corpus.sh",
        "tests/sdk_env/project.json",
        "tests/corpus_match/match.sh",
    ] {
        assert!(
            keys(&journeys, tooling),
            "{tooling} must still key test-journeys"
        );
    }
    for input in [
        "src/lib.rs",
        "src/departures.rs",
        "templates/client.py.jinja",
        "assets/departures.yml",
        "Cargo.lock",
        "rust-toolchain.toml",
        ".ruff-version",
        "crates/crozier-e2e/tests/e2e.rs",
        "tests/support/departures_ledger.rs",
        "tests/fixtures/CORPUS.md",
        "tests/fixtures/departures-ledger.tsv",
        "tests/fixtures/discord.com/expected/README.md",
        "tests/fixtures/corpus-sources/swagger-petstore/openapi.yaml",
        "docs/departures/README.md",
        "docs/departures/evidence/documentation-audit/documentation-audit.py",
        "tools/corpus/corpus_sources.py",
        "tools/corpus/corpus_remote_ref_pins.py",
    ] {
        assert!(
            keys(&goldens, input),
            "{input} is a golden input and must key test-goldens"
        );
        assert!(keys(&journeys, input), "{input} must key test-journeys too");
    }
    // ruff's own version, beside the pin.
    assert!(
        target(&project, "test-goldens")["inputs"]
            .as_array()
            .unwrap()
            .iter()
            .any(|input| input == "generator"),
        "the replays are keyed on the installed ruff"
    );
}

#[test]
fn test_runs_every_case_split_between_the_golden_replays_and_the_journeys() {
    let project: Value = serde_json::from_str(E2E_PROJECT).expect("project.json is JSON");
    let test = target(&project, "test");
    assert_eq!(test["executor"], "nx:noop");
    let mut parts: Vec<&str> = test["dependsOn"]
        .as_array()
        .expect("test depends on its parts")
        .iter()
        .map(|part| part.as_str().expect("a target"))
        .collect();
    parts.sort_unstable();
    assert_eq!(
        parts,
        ["test-goldens", "test-journeys", "test-sibling-comparisons"]
    );

    let filter = |name: &str| -> String {
        let options = &target(&project, name)["options"];
        let command = options["command"]
            .as_str()
            .map(str::to_owned)
            .unwrap_or_else(|| {
                options["commands"]
                    .as_array()
                    .expect("a command")
                    .iter()
                    .map(|c| c.as_str().unwrap().to_owned())
                    .find(|c| c.starts_with("cargo nextest run"))
                    .expect("a nextest run")
            });
        let (run, expression) = command.split_once(" -E ").expect("a filter expression");
        assert_eq!(
            run, "cargo nextest run --locked --cargo-profile e2e -p crozier-e2e",
            "{name} runs the suite as test did"
        );
        expression.trim_matches('"').to_owned()
    };
    let goldens = filter("test-goldens");
    assert!(
        goldens.contains("test(/_matches_fern_output$/)"),
        "{goldens}"
    );
    let siblings = filter("test-sibling-comparisons");
    assert_eq!(siblings, "test(/^sibling_comparisons::/)");
    assert_eq!(
        filter("test-journeys"),
        format!("not ({goldens} | {siblings})"),
        "the journeys run exactly what the replays and the sibling comparisons do not"
    );
}

#[test]
fn the_sibling_comparisons_are_keyed_on_what_they_read_and_nothing_wider() {
    let nx: Value = serde_json::from_str(NX_JSON).expect("nx.json is JSON");
    let project: Value = serde_json::from_str(E2E_PROJECT).expect("project.json is JSON");
    let siblings = reads(&project, &nx["namedInputs"], "test-sibling-comparisons");

    for unrelated in [
        "justfile",
        "scripts/lib.sh",
        "pyproject.toml",
        "tools/corpus/fetch-corpus.sh",
        "tools/surface-census/openapi-surface-census.py",
        "tests/sdk_env/project.json",
        "tests/corpus_match/match.sh",
        "tests/fixtures/CORPUS.md",
        "tests/fixtures/discord.com/expected/README.md",
        "docs/fern-measurements/type-lowering/anyof-discriminators/openapi.yml",
        "docs/openapi-surface-coverage.md",
        "docs/departures/README.md",
    ] {
        assert!(
            !keys(&siblings, unrelated),
            "the sibling comparisons never read {unrelated}, yet it keys test-sibling-comparisons"
        );
    }
    for input in [
        "src/lib.rs",
        "src/parity.rs",
        "templates/client.py.jinja",
        "assets/departures.yml",
        "Cargo.lock",
        ".ruff-version",
        "crates/crozier-e2e/tests/e2e.rs",
        "crates/crozier-e2e/tests/e2e/sibling_comparisons.rs",
        "tests/support/departures_ledger.rs",
        "tests/fixtures/departures-ledger.tsv",
        "tests/fixtures/compared-goldens.json",
        "docs/fern-measurements/sibling-comparisons/sibling-container-schemas/openapi.yml",
        "docs/fern-measurements/sibling-comparisons/sibling-container-schemas/shared_definitions.yaml",
        "docs/fern-measurements/sibling-comparisons/resources-tag-root-import/fern-expected/src/fern/__init__.py",
    ] {
        assert!(
            keys(&siblings, input),
            "the sibling comparisons read {input}, so it must key test-sibling-comparisons"
        );
    }
    assert!(
        target(&project, "test-sibling-comparisons")["inputs"]
            .as_array()
            .unwrap()
            .iter()
            .any(|input| input == "generator"),
        "the sibling comparisons are keyed on the installed ruff"
    );
}

#[test]
fn the_glob_matches_as_nx_does() {
    assert!(glob("tests/fixtures/**/*", "tests/fixtures/a/b/c.txt"));
    assert!(glob("tests/fixtures/**/*", "tests/fixtures/CORPUS.md"));
    assert!(glob("src/**/*.rs", "src/lib.rs"));
    assert!(!glob("src/**/*.rs", "src/lib.py"));
    assert!(glob(
        "{a}/*.sh".replace("{a}", "scripts").as_str(),
        "scripts/lib.sh"
    ));
    assert!(!glob("scripts/*.sh", "scripts/x/lib.sh"));
    assert!(!glob(
        "tools/corpus/corpus_sources.py",
        "tools/corpus/fetch-corpus.sh"
    ));
}
