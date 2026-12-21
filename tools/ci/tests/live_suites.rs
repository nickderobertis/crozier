//! The live lane's unittest suites print every case they run and its seconds
//! (Python 3.12's `--durations 0`), so `tools/ci-profile` can attribute a live
//! target's time to its cases (#1022). Every live target's command is read from
//! its `project.json`; a script it runs is run with stand-in tools that record
//! each suite it starts, so a suite nested in a stage is held to it too.

use std::path::{Path, PathBuf};

use serde_json::Value;

/// The arguments that make unittest print each case and every case's seconds.
const DURATIONS: [&str; 3] = ["--verbose", "--durations", "0"];

/// A suite's own modes that run no unittest: `corpus_offline_test.py`'s cold
/// registry build and its socket-denying exec of another command.
const NOT_A_SUITE_RUN: [&str; 2] = ["--cold-registry-build", "--deny-network"];

fn root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../..")
}

/// Whether `path`, under the root, is a unittest suite: a module that runs
/// `unittest.main()` when executed.
fn is_unittest_suite(path: &str) -> bool {
    path.ends_with(".py")
        && std::fs::read_to_string(root().join(path))
            .is_ok_and(|text| text.contains("unittest.main("))
}

/// Each `project:target` tagged `lane:live`, with every command it runs.
fn live_commands() -> Vec<(String, String)> {
    let listed = std::process::Command::new("git")
        .args(["ls-files", "-z", "--", "*project.json"])
        .current_dir(root())
        .output()
        .expect("git lists the project manifests");
    assert!(listed.status.success(), "git ls-files failed");
    let mut found = Vec::new();
    for manifest in String::from_utf8(listed.stdout)
        .expect("paths are UTF-8")
        .split('\0')
        .filter(|path| !path.is_empty() && !path.starts_with("node_modules/"))
    {
        let text = std::fs::read_to_string(root().join(manifest)).expect("a manifest");
        // Whole-line `//` comments, as Nx and lane-inventory.mjs read them.
        let text: String = text
            .lines()
            .filter(|line| !line.trim_start().starts_with("//"))
            .collect::<Vec<_>>()
            .join("\n");
        let project: Value =
            serde_json::from_str(&text).unwrap_or_else(|error| panic!("{manifest}: {error}"));
        let live = project["tags"]
            .as_array()
            .is_some_and(|tags| tags.iter().any(|tag| tag == "lane:live"));
        if !live {
            continue;
        }
        let name = project["name"].as_str().expect("a project name");
        for (target, config) in project["targets"].as_object().into_iter().flatten() {
            let options = &config["options"];
            let commands = options["commands"]
                .as_array()
                .cloned()
                .unwrap_or_else(|| options.get("command").cloned().into_iter().collect());
            for command in commands {
                let command = command
                    .as_str()
                    .or_else(|| command["command"].as_str())
                    .expect("a command is a string or holds one")
                    .to_string();
                found.push((format!("{name}:{target}"), command));
            }
        }
    }
    found
}

/// Whether `args` (what follows a suite's path) run it printing every case's
/// seconds, or are one of its modes that runs no suite.
fn reports_durations(args: &[&str]) -> bool {
    args.first()
        .is_some_and(|first| NOT_A_SUITE_RUN.contains(first))
        || args.windows(3).any(|window| window == DURATIONS)
}

/// Whether `word` starts a Python script: `python3`, or the census tooling's
/// interpreter selector (`sh scripts/census-python.sh SCRIPT ARGS...`).
fn runs_python(word: &str) -> bool {
    word == "python3" || word == "python" || word == "scripts/census-python.sh"
}

/// Every suite run `line` starts directly: `python3 <suite>`, with what follows it.
fn suite_runs(line: &str) -> Vec<(String, Vec<String>)> {
    let words: Vec<&str> = line.split_whitespace().collect();
    words
        .windows(2)
        .enumerate()
        .filter(|(_, pair)| runs_python(pair[0]) && is_unittest_suite(pair[1]))
        .map(|(at, pair)| {
            let rest = words[at + 2..].iter().map(|w| w.to_string()).collect();
            (pair[1].to_string(), rest)
        })
        .collect()
}

#[test]
fn every_live_unittest_target_reports_each_case_s_seconds() {
    let commands = live_commands();
    let mut suites = 0;
    for (target, command) in &commands {
        for (suite, args) in suite_runs(command) {
            suites += 1;
            let args: Vec<&str> = args.iter().map(String::as_str).collect();
            assert!(
                reports_durations(&args),
                "{target} runs {suite} without `{}`, so its cases' seconds go unreported: {command}",
                DURATIONS.join(" ")
            );
        }
    }
    // The census fallback's runner and install suites, the corpus match's handoff and three
    // offline suites, the offline tools' suite and the selection suite.
    assert!(
        suites >= 8,
        "only {suites} live unittest runs found: {commands:#?}"
    );
}

/// Every live stage script (a `bash <script>` target), each line of it that starts a unittest
/// suite, read as the shell reads it: a line continued with `\\` joined to the next.
fn stage_suite_lines() -> Vec<(String, String, String)> {
    let mut found = Vec::new();
    for (target, command) in live_commands() {
        let words: Vec<&str> = command.split_whitespace().collect();
        let ["bash", script, ..] = words.as_slice() else {
            continue;
        };
        let text = std::fs::read_to_string(root().join(script)).expect("the stage script");
        let joined = text.replace("\\\n", " ");
        for line in joined.lines() {
            if !line.trim_start().starts_with('#') && !suite_runs(line).is_empty() {
                found.push((target.clone(), script.to_string(), line.trim().to_string()));
            }
        }
    }
    found
}

#[test]
fn every_suite_a_live_stage_script_starts_reports_each_case_s_seconds() {
    let lines = stage_suite_lines();
    for (target, script, line) in &lines {
        for (suite, args) in suite_runs(line) {
            let args: Vec<&str> = args.iter().map(String::as_str).collect();
            assert!(
                reports_durations(&args),
                "{target}'s {script} runs {suite} without `{}`: {line}",
                DURATIONS.join(" ")
            );
        }
    }
    // census-fallback's samples suite and its two parser suites, and the corpus match's census.
    let suites: std::collections::BTreeSet<String> = lines
        .iter()
        .flat_map(|(_, _, line)| suite_runs(line).into_iter().map(|(suite, _)| suite))
        .collect();
    assert!(
        suites.len() >= 4,
        "only {suites:?} found in the live stage scripts"
    );
}

/// census-fallback's stages run as its targets run them, with a stand-in `uv` and `python3`
/// that record each command and do nothing else: the suites the stages really start carry the
/// durations, not only the lines the scan above reads.
#[cfg(unix)]
#[test]
fn the_census_fallback_stages_start_their_suites_reporting_each_case_s_seconds() {
    use std::os::unix::fs::PermissionsExt;

    let mut started = Vec::new();
    for stage in ["samples", "parsers"] {
        let scratch = tempfile::tempdir().expect("a scratch directory");
        let record = scratch.path().join("record");
        for tool in ["uv", "python3"] {
            let path = scratch.path().join(tool);
            std::fs::write(
                &path,
                format!("#!/bin/sh\nprintf '%s\\n' \"{tool} $*\" >> \"$RECORD\"\n"),
            )
            .expect("a stand-in tool");
            std::fs::set_permissions(&path, std::fs::Permissions::from_mode(0o755))
                .expect("an executable stand-in");
        }
        let path = format!(
            "{}:{}",
            scratch.path().display(),
            std::env::var("PATH").unwrap_or_default()
        );
        let run = std::process::Command::new("bash")
            .args(["tests/census_fallback/run.sh", stage])
            .current_dir(root())
            .env("PATH", path)
            .env("RECORD", &record)
            .output()
            .expect("bash runs the stage");
        assert!(
            run.status.success(),
            "run.sh {stage} failed under the stand-ins: {}",
            String::from_utf8_lossy(&run.stderr)
        );
        let recorded = std::fs::read_to_string(&record).expect("the stage ran something");
        for (suite, args) in recorded.lines().flat_map(suite_runs) {
            let args: Vec<&str> = args.iter().map(String::as_str).collect();
            assert!(
                reports_durations(&args),
                "run.sh {stage} starts {suite} without `{}`: {recorded}",
                DURATIONS.join(" ")
            );
            started.push(suite);
        }
    }
    assert_eq!(
        started,
        [
            "tests/census_fallback/golden_reach_census_fallback_test.py",
            "tools/golden-reach/tests/golden_reach_test.py",
            "tools/witness-search/tests/witness_search_recensus_test.py",
        ]
    );
}

#[test]
fn a_suite_run_without_its_durations_is_found() {
    let suite = "tests/census_fallback/run_test.py";
    assert!(is_unittest_suite(suite));
    let bare = suite_runs(&format!("python3 {suite}"));
    assert_eq!(bare.len(), 1);
    assert!(!reports_durations(&[]));
    assert!(!reports_durations(&["--verbose"]));
    assert!(!reports_durations(&["--durations", "5", "--verbose"]));
    let timed = suite_runs(&format!(
        "uv run --with x python3 {suite} --verbose --durations 0"
    ));
    let args: Vec<&str> = timed[0].1.iter().map(String::as_str).collect();
    assert!(reports_durations(&args));
    assert!(reports_durations(&["--cold-registry-build"]));
    let census = suite_runs(
        "sh scripts/census-python.sh tests/corpus_match/corpus_surface_census_test.py --verbose",
    );
    assert_eq!(census.len(), 1);
    // A script that is no suite is not held to it.
    assert!(suite_runs("python3 tools/corpus/corpus_sources.py check").is_empty());
}
