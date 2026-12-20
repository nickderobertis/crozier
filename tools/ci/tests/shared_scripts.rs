//! `scripts/` is one project, `shared-scripts`, whose `lint` runs ShellCheck
//! over every shell script there (#1020). Before it, no project owned the
//! directory, so a change to a shared script selected no lint and no finding
//! in one could fail a check. The selection is asked of Nx itself, over this
//! checkout's graph; the lint's own command is run over a script with a
//! finding.

use std::path::{Path, PathBuf};
use std::process::{Command, Output};

use serde_json::Value;

fn root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../..")
}

/// `nx <args>` over this checkout, without the daemon (as the gate runs it).
fn nx(args: &[&str]) -> Output {
    let bin = ["nx", "nx.cmd", "nx.exe"]
        .iter()
        .map(|name| root().join("node_modules/.bin").join(name))
        .find(|path| path.exists())
        .expect("Nx is installed: run 'just bootstrap'");
    let output = Command::new(bin)
        .args(args)
        .current_dir(root())
        .env("NX_DAEMON", "false")
        .output()
        .expect("Nx runs");
    assert!(
        output.status.success(),
        "nx {args:?} failed: {}",
        String::from_utf8_lossy(&output.stderr)
    );
    output
}

fn json(output: &Output) -> Value {
    let text = String::from_utf8_lossy(&output.stdout);
    let start = text.find(['[', '{']).expect("Nx printed JSON");
    serde_json::from_str(&text[start..]).expect("Nx printed JSON")
}

/// The commands `shared-scripts:lint` runs.
fn lint_commands() -> Vec<String> {
    let project = json(&nx(&["show", "project", "shared-scripts", "--json"]));
    assert_eq!(project["root"], "scripts", "the project owns scripts/");
    project["targets"]["lint"]["options"]["commands"]
        .as_array()
        .expect("lint runs commands")
        .iter()
        .map(|command| command.as_str().expect("a command").to_owned())
        .collect()
}

#[test]
fn a_shared_script_change_selects_the_shared_scripts_lint() {
    let scripts: Vec<String> = std::fs::read_dir(root().join("scripts"))
        .expect("scripts/ is readable")
        .map(|entry| entry.expect("an entry").file_name().into_string().unwrap())
        .filter(|name| name.ends_with(".sh"))
        .collect();
    assert!(scripts.len() > 1, "scripts/ holds its shell scripts");
    for script in ["setup-fern.sh", "install.sh"] {
        assert!(scripts.iter().any(|name| name == script), "{script}");
        let file = format!("--files=scripts/{script}");
        let affected = json(&nx(&[
            "show",
            "projects",
            "--affected",
            &file,
            "--withTarget=lint",
            "--json",
        ]));
        assert!(
            affected
                .as_array()
                .expect("a list of projects")
                .iter()
                .any(|name| name == "shared-scripts"),
            "a change to scripts/{script} must select shared-scripts:lint, got {affected}"
        );
    }
    // Every shell script there is linted: the command names the whole directory.
    assert!(
        lint_commands()
            .iter()
            .any(|command| command == "shellcheck scripts/*.sh"),
        "{:?}",
        lint_commands()
    );
}

/// ShellCheck is on the Linux runners, where the lint lane runs this lint.
#[cfg(target_os = "linux")]
#[test]
fn the_shared_scripts_lint_fails_on_a_shellcheck_finding() {
    let shellcheck = lint_commands()
        .into_iter()
        .find(|command| command.starts_with("shellcheck "))
        .expect("the lint runs ShellCheck");
    let run = |dir: &Path| {
        Command::new("sh")
            .args(["-c", &shellcheck])
            .current_dir(dir)
            .output()
            .expect("sh runs the lint's command")
    };
    assert!(
        run(&root()).status.success(),
        "the committed scripts are clean"
    );

    let scratch = tempfile::tempdir().expect("a scratch tree");
    std::fs::create_dir(scratch.path().join("scripts")).unwrap();
    std::fs::write(
        scratch.path().join("scripts/clean.sh"),
        "#!/usr/bin/env bash\nprintf '%s\\n' \"$1\"\n",
    )
    .unwrap();
    assert!(
        run(scratch.path()).status.success(),
        "a clean script passes"
    );
    // An unquoted expansion: ShellCheck's SC2086.
    std::fs::write(
        scratch.path().join("scripts/finding.sh"),
        "#!/usr/bin/env bash\nrm -rf $1\n",
    )
    .unwrap();
    let failed = run(scratch.path());
    assert!(!failed.status.success(), "a finding fails the lint");
    let report = String::from_utf8_lossy(&failed.stdout);
    assert!(
        report.contains("finding.sh") && report.contains("SC2086"),
        "{report}"
    );
}
