//! `crates/crozier-e2e/budgets.yaml` holds the slowest registered golden's
//! generate-and-compare seconds, as the golden replays record them, under one
//! threshold: a breach fails `crozier-e2e:budgets`. The committed budget and
//! reporter are run by the real onebudgetspec over records written here.

use std::path::{Path, PathBuf};
use std::process::{Command, Output};

fn repo_root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("../..")
}

/// The committed budget's threshold, in seconds.
fn threshold() -> f64 {
    let budgets = std::fs::read_to_string(repo_root().join("crates/crozier-e2e/budgets.yaml"))
        .expect("budgets.yaml is readable");
    budgets
        .lines()
        .find_map(|line| line.trim().strip_prefix("threshold: "))
        .expect("the budget states its threshold")
        .parse()
        .expect("the threshold is a number")
}

/// A scratch copy of the budget and its reporter, recording `records` as
/// `(spec, seconds)`, checked by onebudgetspec.
fn check(records: &[(&str, f64)], extra: Option<&str>) -> Output {
    let scratch = tempfile::tempdir().expect("a scratch directory");
    for file in ["budgets.yaml", "golden-seconds-budget.mjs"] {
        std::fs::copy(
            repo_root().join("crates/crozier-e2e").join(file),
            scratch.path().join(file),
        )
        .expect("the committed budget copies");
    }
    let dir = scratch.path().join(".telemetry/golden-seconds");
    std::fs::create_dir_all(&dir).unwrap();
    for (index, (spec, seconds)) in records.iter().enumerate() {
        let record = serde_json::json!({ "schema": 1, "spec": spec, "seconds": seconds });
        std::fs::write(dir.join(format!("{index}.json")), record.to_string()).unwrap();
    }
    if let Some(text) = extra {
        std::fs::write(dir.join("extra.json"), text).unwrap();
    }
    let bin = ["onebudgetspec", "onebudgetspec.cmd", "onebudgetspec.exe"]
        .iter()
        .map(|name| repo_root().join("node_modules/.bin").join(name))
        .find(|path| path.exists())
        .expect("onebudgetspec is installed: run 'just bootstrap'");
    // The reporter's own line names the spec that set the figure; onebudgetspec prints a
    // measuring command's output only when asked to stream it.
    Command::new(bin)
        .arg("check")
        .arg(scratch.path().join("budgets.yaml"))
        .arg("--stream-output")
        .output()
        .expect("onebudgetspec runs")
}

fn text(output: &Output) -> String {
    format!(
        "{}{}",
        String::from_utf8_lossy(&output.stdout),
        String::from_utf8_lossy(&output.stderr)
    )
}

#[test]
fn the_slowest_golden_within_the_threshold_passes_and_is_named() {
    let limit = threshold();
    let within = check(
        &[
            ("netbox", 13.7),
            ("braintrust.dev", limit - 1.0),
            ("tianji", 18.0),
        ],
        None,
    );
    let report = text(&within);
    assert!(within.status.success(), "{report}");
    assert!(
        report.contains("(braintrust.dev, the slowest of 3)"),
        "the figure names the spec that set it: {report}"
    );
    assert!(report.contains("within"), "{report}");
}

#[test]
fn a_golden_over_the_threshold_fails_the_check() {
    let limit = threshold();
    let over = check(&[("netbox", 13.7), ("braintrust.dev", limit + 0.5)], None);
    let report = text(&over);
    assert_eq!(over.status.code(), Some(1), "{report}");
    assert!(
        report.contains("golden-generate-compare-seconds") && report.contains("over"),
        "{report}"
    );
    assert!(report.contains("braintrust.dev"), "{report}");
}

#[test]
fn missing_or_malformed_records_fail_rather_than_read_as_within() {
    let none = check(&[], None);
    assert!(!none.status.success(), "{}", text(&none));
    assert!(
        text(&none).contains("holds no golden's seconds"),
        "{}",
        text(&none)
    );

    for bad in [
        "not json",
        r#"{"schema": 2, "spec": "netbox", "seconds": 1}"#,
        r#"{"schema": 1, "spec": "", "seconds": 1}"#,
        r#"{"schema": 1, "spec": "netbox", "seconds": -1}"#,
    ] {
        let malformed = check(&[("tianji", 18.0)], Some(bad));
        assert!(!malformed.status.success(), "{bad}: {}", text(&malformed));
        assert!(
            text(&malformed).contains("run `just nx run crozier-e2e:test-goldens`"),
            "{bad}: {}",
            text(&malformed)
        );
    }
}
