//! The departure ledger's contract, driven through the entry points the gates
//! use — [`load_departure_ledger`], then the tree comparisons — over a ledger,
//! goldens and crozier outputs each test authors itself in a scratch
//! repository. The real ledger's own checks are every golden comparison, the
//! load below, and [`compared_goldens_inventory_is_current`].

use std::collections::BTreeSet;
use std::path::Path;

use super::departures_ledger::{self, GoldenLedger, Ledger, Row};
use super::{
    assert_generated_tree_matches, compared_goldens, corpus_golden_ledger, golden_differences,
    golden_tree_failures, load_departure_ledger, Corpus, CORPORA, OPENFIGI,
};

/// The directory, inside each case under the catalog's evidence directory, of
/// the Fern reference tree a departure's evidence holds.
pub const REFERENCE_TREE: &str = "fern-reference";

/// The authored golden most tests compare against, as a row names it.
const GOLDEN: &str = "docs/openapi-surface/authored-probes/demo/fern-expected";

/// The client wrapper both sides write.
const WRAPPER: &str = "core/client_wrapper.py";

/// Fern's client wrapper, comment-stripped as a golden is.
const FERN_WRAPPER: &str = "\nheaders = {\n    \"X-Fern-Language\": \"Python\",\n}\n";

/// crozier's client wrapper: its header comment, then its own header name.
const CROZIER_WRAPPER: &str =
    "# crozier\nheaders = {\n    \"X-Crozier-Language\": \"Python\",\n}\n";

/// A module both sides write identically.
const CLIENT: &str = "class Demo:\n    pass\n";

/// The row that records the comparison against `golden` observing crozier's
/// header departure in the wrapper `golden` owns.
fn wrapper_row(golden: &str) -> String {
    observed_row(golden, golden, WRAPPER, 3)
}

/// The row that records the comparison against `comparison` observing
/// crozier's header departure at `line` of `file`, which `golden` owns.
fn observed_row(comparison: &str, golden: &str, file: &str, line: usize) -> String {
    format!("{comparison}\t{golden}\t{file}\t{line}\tsdk-identity-header-prefix\n")
}

/// A ledger holding `rows`, after the header.
fn ledger_text(rows: &str) -> String {
    format!("{}\n{rows}", departures_ledger::HEADER)
}

/// The scratch repository's inventory: [`GOLDEN`] and the corpus and overlay
/// goldens the corpus-gate tests author, with no carve-out recorded.
const SCRATCH_INVENTORY: &str = r#"{
  "goldens": {
    "docs/openapi-surface/authored-probes/demo/fern-expected": {},
    "tests/fixtures/openfigi.com/expected": {},
    "tests/fixtures/openfigi.com/expected-literals": {
      "excluded": [".crozier-overlay.json"]
    },
    "tests/fixtures/webflow-v2/expected": {}
  }
}
"#;

/// A scratch repository holding `ledger`, the inventory, and [`GOLDEN`].
fn repository(ledger: &str) -> tempfile::TempDir {
    let root = tempfile::tempdir().expect("scratch repository");
    write(root.path(), departures_ledger::LEDGER, ledger);
    write(root.path(), departures_ledger::INVENTORY, SCRATCH_INVENTORY);
    golden(root.path(), GOLDEN);
    root
}

/// Fern's two files at `golden` under `root`.
fn golden(root: &Path, golden: &str) {
    write(root, &format!("{golden}/{WRAPPER}"), FERN_WRAPPER);
    write(root, &format!("{golden}/client.py"), CLIENT);
}

/// crozier's authored output tree, with its client wrapper `wrapper`.
fn output(wrapper: &str) -> tempfile::TempDir {
    let out = tempfile::tempdir().expect("authored crozier output");
    write(out.path(), WRAPPER, wrapper);
    write(out.path(), "client.py", CLIENT);
    out
}

fn write(root: &Path, rel: &str, text: &str) {
    let path = root.join(rel);
    std::fs::create_dir_all(path.parent().expect("a file has a parent")).expect("mkdir");
    std::fs::write(path, text).expect("write authored file");
}

/// Load `root`'s ledger as every gate does and compare `out` to [`GOLDEN`]
/// through the probe, authored-probe and hand-written gates' comparison.
fn compare(root: &Path, out: &Path) -> Vec<String> {
    let ledger = loaded(root)
        .golden(GOLDEN, &[])
        .unwrap_or_else(|failures| panic!("{failures:?}"));
    golden_tree_failures(
        "demo",
        "the authored document",
        &ledger,
        &root.join(GOLDEN),
        out,
    )
}

/// `root`'s ledger, which must load.
fn loaded(root: &Path) -> Ledger {
    load_departure_ledger(root).unwrap_or_else(|failures| panic!("{failures:#?}"))
}

/// The failures loading the scratch repository `root`'s ledger, which the load
/// must refuse.
fn load_failures(root: &Path) -> Vec<String> {
    load_departure_ledger(root).expect_err("the ledger must be refused")
}

/// Assert exactly one failure, quoting `row` and saying `says`.
fn assert_names(failures: &[String], row: &str, says: &str) {
    assert!(
        failures.len() == 1 && failures[0].contains(row) && failures[0].contains(says),
        "expected one failure quoting {row:?} and saying {says:?}: {failures:#?}"
    );
}

/// The repository's own ledger holds to its contract against every golden
/// this suite compares and the compiled catalog.
#[test]
fn departure_ledger_holds_to_its_contract() {
    if let Err(failures) = load_departure_ledger(crate::repo_root()) {
        panic!(
            "{} breaks its contract:\n{}",
            departures_ledger::LEDGER,
            failures.join("\n")
        );
    }
}

#[test]
fn a_recorded_departure_passes_and_any_other_difference_fails() {
    let root = repository(&ledger_text(&wrapper_row(GOLDEN)));
    let out = output(CROZIER_WRAPPER);
    assert_eq!(compare(root.path(), out.path()), Vec::<String>::new());
    // Another difference on the departure's own line: the rule no longer
    // recognises the line, so the file differs and the row is stale.
    let same_line = output(&CROZIER_WRAPPER.replace("\"Python\"", "\"Python3\""));
    let failures = compare(root.path(), same_line.path());
    assert!(
        failures.len() == 2
            && failures[0].contains("generated core/client_wrapper.py differs")
            && failures[0].contains("+     \"X-Crozier-Language\": \"Python3\",")
            && failures[1].contains("is stale"),
        "{failures:#?}"
    );
    // Another line of the same file: the departure applies, the line fails.
    let same_file = output(&format!("{CROZIER_WRAPPER}x = 1\n"));
    let failures = compare(root.path(), same_file.path());
    assert!(
        failures.len() == 1
            && failures[0].contains("generated core/client_wrapper.py differs")
            && failures[0].contains("+ x = 1")
            && !failures[0].contains("X-Crozier"),
        "{failures:#?}"
    );
}

#[test]
fn a_stale_row_fails_naming_it() {
    let row = wrapper_row(GOLDEN);
    let root = repository(&ledger_text(&row));
    // crozier now writes Fern's header: nothing departs, so the row is stale.
    let out = output(&FERN_WRAPPER.replacen('\n', "# crozier\n", 1));
    let failures = compare(root.path(), out.path());
    assert!(
        failures.len() == 1
            && failures[0].contains(row.trim_end())
            && failures[0].contains("is stale")
            && failures[0].contains(departures_ledger::REGENERATE),
        "{failures:#?}"
    );
    // So is a row whose file crozier no longer writes at all.
    let missing = output(CROZIER_WRAPPER);
    std::fs::remove_file(missing.path().join(WRAPPER)).unwrap();
    let error = golden_differences(
        &root.path().join(GOLDEN),
        missing.path(),
        None,
        true,
        loaded(root.path()).golden(GOLDEN, &[]),
        None,
    )
    .expect_err("the stale row fails");
    assert!(
        error.contains(row.trim_end()) && error.contains("is stale"),
        "{error}"
    );
}

#[test]
fn an_unrecorded_departure_fails_naming_it() {
    let root = repository(&ledger_text(""));
    let failures = compare(root.path(), output(CROZIER_WRAPPER).path());
    assert!(
        failures.len() == 1
            && failures[0].contains(wrapper_row(GOLDEN).trim_end())
            && failures[0].contains("is unrecorded")
            && failures[0].contains(departures_ledger::REGENERATE),
        "{failures:#?}"
    );
    // A row on another line does not record it either.
    let elsewhere = wrapper_row(GOLDEN).replace("\t3\t", "\t2\t");
    let root = repository(&ledger_text(&elsewhere));
    let failures = compare(root.path(), output(CROZIER_WRAPPER).path());
    assert!(
        failures
            .iter()
            .any(|failure| failure.contains("is unrecorded"))
            && failures.iter().any(|failure| failure.contains("is stale")),
        "{failures:#?}"
    );
}

// llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
#[test]
fn rows_naming_an_unknown_departure_golden_or_file_are_refused() {
    let unknown_id = format!("{GOLDEN}\t{GOLDEN}\t{WRAPPER}\t3\tno-such-departure");
    assert_names(
        &load_failures(repository(&ledger_text(&format!("{unknown_id}\n"))).path()),
        &unknown_id,
        "which is no entry of the departure catalog",
    );
    // Neither the observing comparison nor the file's owner may be a tree no
    // comparison reads.
    const NOWHERE: &str = "tests/fixtures/nowhere/expected";
    for (comparison, golden) in [(NOWHERE, NOWHERE), (NOWHERE, GOLDEN), (GOLDEN, NOWHERE)] {
        let unknown_golden = observed_row(comparison, golden, WRAPPER, 3);
        assert_names(
            &load_failures(repository(&ledger_text(&unknown_golden)).path()),
            unknown_golden.trim_end(),
            &format!("names golden `{NOWHERE}`, which no comparison reads"),
        );
    }
    let unknown_file = format!("{GOLDEN}\t{GOLDEN}\tcore/absent.py\t3\tsdk-identity-header-prefix");
    assert_names(
        &load_failures(repository(&ledger_text(&format!("{unknown_file}\n"))).path()),
        &unknown_file,
        "which no comparison of golden",
    );
    for escaping in [
        "../core/client_wrapper.py",
        "/etc/passwd",
        "core//x.py",
        "core\\x.py",
    ] {
        let row = format!("{GOLDEN}\t{GOLDEN}\t{escaping}\t3\tsdk-identity-header-prefix");
        assert_names(
            &load_failures(repository(&ledger_text(&format!("{row}\n"))).path()),
            &row,
            "is not a relative path inside its golden",
        );
    }
    // The provenance record and an overlay's manifest sit in their goldens,
    // but no comparison reads them.
    let root = repository(&ledger_text(&format!(
        "{GOLDEN}\t{GOLDEN}\t.crozier-fern-golden.json\t1\tsdk-identity-header-prefix\n"
    )));
    write(
        root.path(),
        &format!("{GOLDEN}/.crozier-fern-golden.json"),
        "{}",
    );
    assert_eq!(load_failures(root.path()).len(), 1);
    let overlay = format!("tests/fixtures/{}/expected-literals", OPENFIGI.api);
    let root = repository(&ledger_text(&format!(
        "{overlay}\t{overlay}\t.crozier-overlay.json\t1\tsdk-identity-header-prefix\n"
    )));
    write(
        root.path(),
        &format!("{overlay}/.crozier-overlay.json"),
        "{}",
    );
    assert!(load_failures(root.path())[0].contains("which no comparison of golden"));
}
// llmlint: ignore-end[tests_mirror_real_usage]

#[test]
fn duplicate_or_unsorted_rows_are_refused() {
    let row = wrapper_row(GOLDEN);
    let failures = load_failures(repository(&ledger_text(&format!("{row}{row}"))).path());
    assert_names(&failures, row.trim_end(), "appears twice");
    let later = row.replace("\t3\t", "\t4\t");
    let failures = load_failures(repository(&ledger_text(&format!("{later}{row}"))).path());
    assert_names(
        &failures,
        row.trim_end(),
        "rows are sorted by comparison, golden, file, line, departure",
    );
}

#[test]
fn a_malformed_ledger_is_refused() {
    let root = repository("golden\tfile\n");
    assert!(load_failures(root.path())[0].contains("the first line is the header"));
    // One field short of the header's columns, and the four-column row the
    // ledger held before each row named its observing comparison.
    for short in [
        format!("{GOLDEN}\t{GOLDEN}\t{WRAPPER}\t3"),
        format!("{GOLDEN}\t{WRAPPER}\t3\tsdk-identity-header-prefix"),
    ] {
        assert_names(
            &load_failures(repository(&ledger_text(&format!("{short}\n"))).path()),
            &short,
            "is not the tab-separated fields comparison, golden, file, line, departure",
        );
    }
    for line in ["0", "x", "-1"] {
        let row = format!("{GOLDEN}\t{GOLDEN}\t{WRAPPER}\t{line}\tsdk-identity-header-prefix");
        assert_names(
            &load_failures(repository(&ledger_text(&format!("{row}\n"))).path()),
            &row,
            "the line is not a positive number",
        );
    }
    // A file rule's departure records a whole file at line 0.
    // llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
    let whole = format!("{GOLDEN}\t{GOLDEN}\t{WRAPPER}\t0\tempty-namespace-package");
    loaded(repository(&ledger_text(&format!("{whole}\n"))).path());
    // llmlint: ignore-end[tests_mirror_real_usage]
    let missing = tempfile::tempdir().unwrap();
    write(
        missing.path(),
        departures_ledger::INVENTORY,
        SCRATCH_INVENTORY,
    );
    assert!(load_failures(missing.path())[0].contains("cannot be read"));
}

/// The golden comparisons open the ledger once per test process and validate
/// only the rows of the goldens they compare: a broken row of another golden
/// fails that golden's comparison, and the whole-ledger load, never this one.
#[test]
fn an_opened_ledger_validates_each_golden_s_rows_when_asked_for_them() {
    let other = format!("tests/fixtures/{}/expected", OPENFIGI.api);
    let broken = format!("{other}\t{other}\t{WRAPPER}\t3\tno-such-departure");
    let root = repository(&ledger_text(&format!("{}{broken}\n", wrapper_row(GOLDEN))));
    golden(root.path(), &other);
    let opened = Ledger::open(root.path()).unwrap_or_else(|failures| panic!("{failures:#?}"));
    let ledger = opened
        .golden(GOLDEN, &[])
        .unwrap_or_else(|failures| panic!("{failures:?}"));
    let out = output(CROZIER_WRAPPER);
    let failures = golden_tree_failures(
        "demo",
        "the authored document",
        &ledger,
        &root.path().join(GOLDEN),
        out.path(),
    );
    assert!(failures.is_empty(), "{failures:#?}");
    assert_names(
        &opened
            .golden(&other, &[])
            .expect_err("its row names no departure"),
        &broken,
        "which is no entry of the departure catalog",
    );
    assert_names(
        &load_failures(root.path()),
        &broken,
        "which is no entry of the departure catalog",
    );
    // The header is still read at open.
    let headless = repository("golden\tfile\n");
    let refused = Ledger::open(headless.path()).expect_err("the first line is no header");
    assert!(
        refused[0].contains("the first line is the header"),
        "{refused:#?}"
    );
}

/// A corpus golden in the scratch repository: `api`'s `expected/` holding the
/// two files and a row naming `file`.
fn corpus_repository(api: &str, file: &str) -> (tempfile::TempDir, String) {
    let golden_path = format!("tests/fixtures/{api}/expected");
    let root = repository(&ledger_text(&format!(
        "{golden_path}\t{golden_path}\t{file}\t3\tsdk-identity-header-prefix\n"
    )));
    golden(root.path(), &golden_path);
    write(root.path(), &format!("{golden_path}/{file}"), FERN_WRAPPER);
    (root, golden_path)
}

/// The failures the corpus gate's preflight reports for `c` over `ledger`.
fn carve_out_failures(ledger: &Ledger, golden: &str, c: &Corpus) -> Vec<String> {
    corpus_golden_ledger(ledger, golden, c).expect_err("the carve-out must be refused")
}

// llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
#[test]
fn a_file_also_carved_out_at_file_level_is_refused() {
    // An `unmatched` entry.
    static UNMATCHED: Corpus = Corpus {
        unmatched: &["README.md"],
        ..OPENFIGI
    };
    let (root, golden) = corpus_repository(OPENFIGI.api, "README.md");
    let ledger = loaded(root.path());
    let row = format!("{golden}\t{golden}\tREADME.md\t3\tsdk-identity-header-prefix");
    assert_names(
        &carve_out_failures(&ledger, &golden, &UNMATCHED),
        &row,
        "also an `unmatched` entry",
    );
    // The same row over a corpus that carves nothing out is admitted.
    assert!(corpus_golden_ledger(&ledger, &golden, &OPENFIGI).is_ok());
}
// llmlint: ignore-end[tests_mirror_real_usage]

// llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
#[test]
fn a_carve_out_the_inventory_records_is_refused_at_load() {
    let (root, golden) = corpus_repository(OPENFIGI.api, "README.md");
    write(
        root.path(),
        departures_ledger::INVENTORY,
        r#"{"goldens": {"tests/fixtures/openfigi.com/expected": {"carve_outs": {"unmatched": ["README.md"]}}}}"#,
    );
    assert_names(
        &load_failures(root.path()),
        &format!("{golden}\t{golden}\tREADME.md"),
        "also an `unmatched` entry",
    );
    write(
        root.path(),
        departures_ledger::INVENTORY,
        r#"{"goldens": {"tests/fixtures/openfigi.com/expected": {"carve_outs": {"vendored": []}}}}"#,
    );
    assert!(load_failures(root.path())[0].contains("unknown carve-out kind `vendored`"));
}
// llmlint: ignore-end[tests_mirror_real_usage]

// llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
#[test]
fn the_corpus_gate_holds_its_golden_to_the_ledger() {
    let (root, golden) = corpus_repository(OPENFIGI.api, WRAPPER);
    assert!(CORPORA.iter().any(|corpus| corpus.api == OPENFIGI.api));
    let expected = root.path().join(&golden);
    let ledger =
        corpus_golden_ledger(&loaded(root.path()), &golden, &OPENFIGI).expect("no carve-out");
    assert_generated_tree_matches(
        &OPENFIGI,
        &ledger,
        &expected,
        output(CROZIER_WRAPPER).path(),
    );
    let gate = |out: &Path, ledger: &GoldenLedger| {
        let panic = std::panic::catch_unwind(std::panic::AssertUnwindSafe(|| {
            assert_generated_tree_matches(&OPENFIGI, ledger, &expected, out);
        }))
        .expect_err("the corpus gate fails");
        panic.downcast_ref::<String>().cloned().unwrap_or_default()
    };
    // A line the departure does not account for still fails it.
    let drifted = output(&format!("{CROZIER_WRAPPER}x = 1\n"));
    let message = gate(drifted.path(), &ledger);
    assert!(
        message.contains("generated core/client_wrapper.py does not match")
            && message.contains("+ x = 1"),
        "{message}"
    );
    // A golden with no row: the departure is unrecorded.
    let bare = corpus_golden_ledger(
        &loaded(root.path()),
        "tests/fixtures/other/expected",
        &OPENFIGI,
    )
    .expect("no row");
    let message = gate(output(CROZIER_WRAPPER).path(), &bare);
    assert!(message.contains("is unrecorded"), "{message}");
}
// llmlint: ignore-end[tests_mirror_real_usage]

#[test]
fn the_flat_and_reporter_comparison_holds_the_ledger() {
    let root = repository(&ledger_text(&wrapper_row(GOLDEN)));
    let expected = root.path().join(GOLDEN);
    let ledger = || loaded(root.path()).golden(GOLDEN, &[]);
    let differences = golden_differences(
        &expected,
        output(CROZIER_WRAPPER).path(),
        None,
        true,
        ledger(),
        None,
    )
    .expect("the row records the departure");
    assert!(differences.is_empty(), "{differences:?}");
    // A filter that leaves the file out holds no row to it.
    let differences = golden_differences(
        &expected,
        output(&FERN_WRAPPER.replacen('\n', "# crozier\n", 1)).path(),
        Some("client.py"),
        true,
        ledger(),
        None,
    )
    .expect("the wrapper is outside the filter");
    assert!(differences.is_empty(), "{differences:?}");
    let drifted = output(&format!("{CROZIER_WRAPPER}x = 1\n"));
    let differences = golden_differences(&expected, drifted.path(), None, true, ledger(), None)
        .expect("recorded");
    assert!(
        matches!(&differences[..], [(rel, crozier::parity::Difference::Text(Some(diff)))]
            if rel == WRAPPER && diff.contains("+ x = 1")),
        "{differences:?}"
    );
    let refused = golden_differences(
        &expected,
        drifted.path(),
        None,
        true,
        Err(vec!["no ledger".to_string()]),
        None,
    );
    assert_eq!(refused, Err("no ledger".to_string()));
}

// llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
#[test]
fn an_overlay_is_held_to_its_own_rows_on_the_files_it_inherits() {
    let base = format!("tests/fixtures/{}/expected", OPENFIGI.api);
    let overlay = format!("tests/fixtures/{}/expected-literals", OPENFIGI.api);
    // The base comparison observes the wrapper's departure at line 3, the
    // overlay comparison at line 4 of the same inherited file, and the overlay
    // one more on the client it carries itself.
    let root = repository(&ledger_text(&format!(
        "{}{}{}",
        wrapper_row(&base),
        observed_row(&overlay, &base, WRAPPER, 4),
        observed_row(&overlay, &overlay, "client.py", 1),
    )));
    golden(root.path(), &base);
    write(root.path(), &format!("{overlay}/client.py"), CLIENT);
    let ledger = loaded(root.path());
    let own: BTreeSet<String> = ["client.py".to_string()].into_iter().collect();
    let tree = || {
        ledger.golden(&overlay, &[]).unwrap().inherit(
            ledger.golden(&base, &[]).unwrap(),
            own.clone(),
            &[],
        )
    };
    let at = |file: &str, line| {
        (
            file.to_string(),
            line,
            "sdk-identity-header-prefix".to_string(),
        )
    };
    // Each comparison passes on exactly what it observed; neither is held to
    // the other's row on the shared file.
    let failures = tree().check(&[at(WRAPPER, 4), at("client.py", 1)], &|_| true);
    assert!(failures.is_empty(), "{failures:#?}");
    let failures = ledger
        .golden(&base, &[])
        .unwrap()
        .check(&[at(WRAPPER, 3)], &|_| true);
    assert!(failures.is_empty(), "{failures:#?}");
    // The base's observation is not the overlay's: applied by the overlay, it
    // is unrecorded there, and the overlay's own row on that file is stale.
    let failures = tree().check(&[at(WRAPPER, 3), at("client.py", 1)], &|_| true);
    assert!(
        failures.len() == 2
            && failures[0].contains(observed_row(&overlay, &base, WRAPPER, 4).trim_end())
            && failures[0].contains("is stale")
            && failures[1].contains(observed_row(&overlay, &base, WRAPPER, 3).trim_end())
            && failures[1].contains("is unrecorded"),
        "{failures:#?}"
    );
    // A row on a file the overlay carries itself is stale the same way.
    let failures = tree().check(&[at(WRAPPER, 4)], &|_| true);
    assert_names(
        &failures,
        observed_row(&overlay, &overlay, "client.py", 1).trim_end(),
        "is stale",
    );
    // A row naming the base as owner of a file the overlay carries itself
    // records no observation this comparison can make.
    let misowned = repository(&ledger_text(&observed_row(&overlay, &base, "client.py", 1)));
    golden(misowned.path(), &base);
    write(misowned.path(), &format!("{overlay}/client.py"), CLIENT);
    let ledger = loaded(misowned.path());
    let failures = ledger
        .golden(&overlay, &[])
        .unwrap()
        .inherit(ledger.golden(&base, &[]).unwrap(), own.clone(), &[])
        .check(&[at("client.py", 1)], &|_| true);
    assert!(
        failures.len() == 2
            && failures[0].contains(observed_row(&overlay, &base, "client.py", 1).trim_end())
            && failures[0].contains("is stale")
            && failures[1].contains(observed_row(&overlay, &overlay, "client.py", 1).trim_end())
            && failures[1].contains("is unrecorded"),
        "{failures:#?}"
    );
}
// llmlint: ignore-end[tests_mirror_real_usage]

// llmlint: ignore-block[tests_mirror_real_usage] The departure-ledger gate is code of this e2e binary, not of crozier: `load_departure_ledger`, `corpus_golden_ledger` and the tree comparisons are the entry points the golden gates themselves call, and neither the CLI nor src/ exposes one, so this test drives them directly over a scratch repository it authors.
#[test]
fn recorded_departures_merge_into_the_ledger_comparison_by_comparison() {
    let base = format!("tests/fixtures/{}/expected", OPENFIGI.api);
    let root = repository(&ledger_text(&format!(
        "{}{}",
        wrapper_row(GOLDEN),
        wrapper_row(&base)
    )));
    golden(root.path(), &base);
    let ledger = loaded(root.path());
    let records = tempfile::tempdir().unwrap();
    // Two runs of the comparison against GOLDEN record one departure each;
    // nothing records the comparison against the base golden, so its row stays.
    let tree = ledger.golden(GOLDEN, &[]).unwrap();
    for observed in [
        (
            WRAPPER.to_string(),
            3,
            "sdk-identity-header-prefix".to_string(),
        ),
        (
            WRAPPER.to_string(),
            4,
            "sdk-identity-header-prefix".to_string(),
        ),
    ] {
        tree.record_to(records.path(), &[observed]).unwrap();
    }
    let merged = departures_ledger::merge_records(root.path(), records.path()).unwrap();
    let rows = departures_ledger::parse(&merged).unwrap();
    assert_eq!(
        rows.iter().map(Row::render).collect::<Vec<_>>(),
        [
            wrapper_row(GOLDEN).trim_end().to_string(),
            wrapper_row(GOLDEN).trim_end().replace("\t3\t", "\t4\t"),
            wrapper_row(&base).trim_end().to_string(),
        ]
    );
    // A comparison recorded with nothing loses its rows.
    let empty = tempfile::tempdir().unwrap();
    tree.record_to(empty.path(), &[]).unwrap();
    let merged = departures_ledger::merge_records(root.path(), empty.path()).unwrap();
    assert_eq!(merged, ledger_text(&wrapper_row(&base)));
    // A record that is not one is refused.
    let broken = tempfile::tempdir().unwrap();
    write(
        broken.path(),
        &format!("{}/x.tsv", GOLDEN.replace('/', "%")),
        "README.md\t3\tsdk-identity-header-prefix\n",
    );
    assert!(departures_ledger::merge_records(root.path(), broken.path())
        .unwrap_err()
        .contains("is not a record"));
}
// llmlint: ignore-end[tests_mirror_real_usage]

/// The scratch repository [`scratch_comparisons`] compares.
const SCRATCH_ENV: &str = "CROZIER_LEDGER_GATE_SCRATCH";

/// Where a scratch repository keeps crozier's authored output for each of its
/// two comparisons.
const BASE_OUTPUT: &str = "crozier-output/base";
const OVERLAY_OUTPUT: &str = "crozier-output/overlay";

/// The overlay's own client, which differs from the base's.
const OVERLAY_CLIENT: &str = "class Demo:\n    mode = \"literals\"\n";

fn scratch_goldens() -> (String, String) {
    (
        format!("tests/fixtures/{}/expected", OPENFIGI.api),
        format!("tests/fixtures/{}/expected-literals", OPENFIGI.api),
    )
}

/// The two contributing comparisons of the scratch repository [`SCRATCH_ENV`]
/// names, as a golden gate makes them: crozier's base output against the base
/// golden, and its overlay output against the overlay golden, which carries
/// its own client and inherits the base's wrapper. Under
/// [`departures_ledger::RECORD_ENV`] each records instead of checking.
#[test]
#[ignore = "the comparisons the regeneration-gate tests run as a subprocess"]
fn scratch_comparisons() {
    let root = std::path::PathBuf::from(
        std::env::var_os(SCRATCH_ENV).unwrap_or_else(|| panic!("set {SCRATCH_ENV}")),
    );
    assert!(
        root.is_absolute() && root.join(departures_ledger::LEDGER).is_file(),
        "{SCRATCH_ENV}: {} is no scratch repository holding a ledger",
        root.display()
    );
    let (base, overlay) = scratch_goldens();
    let ledger = loaded(&root);
    let mut failures = golden_tree_failures(
        "base",
        "the authored document",
        &ledger.golden(&base, &[]).expect("the base rows"),
        &root.join(&base),
        &root.join(BASE_OUTPUT),
    );
    // The overlay's reference tree: the base's files under its own.
    let reference = tempfile::tempdir().expect("the overlay's reference tree");
    for (rel, from) in [(WRAPPER, &base), ("client.py", &overlay)] {
        let text = std::fs::read_to_string(root.join(from).join(rel)).expect("a golden file");
        write(reference.path(), rel, &text);
    }
    let own = ["client.py".to_string()].into_iter().collect();
    failures.extend(golden_tree_failures(
        "overlay",
        "the authored document",
        &ledger
            .golden(&overlay, &[])
            .expect("the overlay rows")
            .inherit(ledger.golden(&base, &[]).expect("the base rows"), own, &[]),
        reference.path(),
        &root.join(OVERLAY_OUTPUT),
    ));
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

/// A scratch repository whose base comparison observes no departure and whose
/// overlay comparison observes one in the wrapper its base golden owns, with
/// `ledger` committed.
fn overlay_repository(ledger: &str) -> tempfile::TempDir {
    let (base, overlay) = scratch_goldens();
    let root = repository(ledger);
    golden(root.path(), &base);
    write(root.path(), &format!("{overlay}/client.py"), OVERLAY_CLIENT);
    let fern_wrapper = FERN_WRAPPER.replacen('\n', "# crozier\n", 1);
    for (output, wrapper, client) in [
        (BASE_OUTPUT, fern_wrapper.as_str(), CLIENT),
        (OVERLAY_OUTPUT, CROZIER_WRAPPER, OVERLAY_CLIENT),
    ] {
        write(root.path(), &format!("{output}/{WRAPPER}"), wrapper);
        write(root.path(), &format!("{output}/client.py"), client);
    }
    root
}

/// [`scratch_comparisons`] over `root`, recording under `records` when given.
fn run_scratch_comparisons(root: &Path, records: Option<&Path>) -> std::process::Output {
    let mut command = std::process::Command::new(std::env::current_exe().expect("this suite"));
    command
        .args([
            "departures_ledger_gate::scratch_comparisons",
            "--exact",
            "--ignored",
            "--nocapture",
        ])
        .env(SCRATCH_ENV, root)
        .env_remove(departures_ledger::CONTRIBUTOR_ENV)
        .env_remove(departures_ledger::EXAMPLE_INVENTORY_ENV)
        .env_remove(departures_ledger::RECORD_ENV);
    if let Some(records) = records {
        command.env(departures_ledger::RECORD_ENV, records);
    }
    command.output().expect("run the scratch comparisons")
}

/// The ledger gate over `root`, as `just departures-ledger` followed by the
/// golden gates is: regenerate the ledger from what the contributing
/// comparisons record, hold it to the committed file, then hold every
/// comparison to the committed rows. `Err` says which half failed.
fn regeneration_gate(root: &Path) -> Result<(), String> {
    let records = tempfile::tempdir().expect("records");
    let recording = run_scratch_comparisons(root, Some(records.path()));
    if !recording.status.success() {
        return Err(format!(
            "the recording run failed:\n{}{}",
            String::from_utf8_lossy(&recording.stdout),
            String::from_utf8_lossy(&recording.stderr)
        ));
    }
    let regenerated = departures_ledger::merge_records(root, records.path())?;
    let committed = std::fs::read_to_string(root.join(departures_ledger::LEDGER))
        .map_err(|error| error.to_string())?;
    if regenerated != committed {
        return Err(format!(
            "the regenerated ledger is not the committed one:\n{regenerated}"
        ));
    }
    let checking = run_scratch_comparisons(root, None);
    if checking.status.success() {
        Ok(())
    } else {
        Err(format!(
            "a comparison does not hold to the committed ledger:\n{}{}",
            String::from_utf8_lossy(&checking.stdout),
            String::from_utf8_lossy(&checking.stderr)
        ))
    }
}

/// The ledger's contract is five tab-separated columns, named in this order.
#[test]
fn the_ledger_has_exactly_its_five_columns() {
    let columns = ["comparison", "golden", "file", "line", "departure"];
    assert_eq!(
        departures_ledger::HEADER.split('\t').collect::<Vec<_>>(),
        columns
    );
    let text = std::fs::read_to_string(crate::repo_root().join(departures_ledger::LEDGER))
        .expect("the committed ledger");
    for (index, line) in text.lines().enumerate() {
        assert_eq!(
            line.split('\t').count(),
            columns.len(),
            "{}:{}: `{line}`",
            departures_ledger::LEDGER,
            index + 1
        );
    }
    assert_eq!(text.lines().next(), Some(departures_ledger::HEADER));
}

/// Issue #1060: the overlay comparison alone observes a departure in the
/// wrapper its base golden owns. The regenerated ledger records it as the
/// overlay's observation of the base's file, and passes its own gate: the base
/// comparison, which observes nothing there, is not held to that row.
#[test]
fn a_regenerated_ledger_passes_when_an_overlay_observes_a_departure_on_a_base_file() {
    let (base, overlay) = scratch_goldens();
    let regenerated = ledger_text(&observed_row(&overlay, &base, WRAPPER, 3));
    let root = overlay_repository(&regenerated);
    assert_eq!(regeneration_gate(root.path()), Ok(()));
    // Regenerating from an empty ledger writes that same row.
    let fresh = overlay_repository(&ledger_text(""));
    let said = regeneration_gate(fresh.path()).expect_err("the committed ledger lacks the row");
    assert!(
        said.contains("the regenerated ledger is not the committed one")
            && said.ends_with(&regenerated),
        "{said}"
    );
}

/// The overlay's output stops departing in the inherited wrapper: the row is
/// stale in the overlay comparison that observed it, and the gate fails.
#[test]
fn the_gate_fails_when_an_observation_is_removed_from_the_comparison_that_observed_it() {
    let (base, overlay) = scratch_goldens();
    let row = observed_row(&overlay, &base, WRAPPER, 3);
    let root = overlay_repository(&ledger_text(&row));
    write(
        root.path(),
        &format!("{OVERLAY_OUTPUT}/{WRAPPER}"),
        &FERN_WRAPPER.replacen('\n', "# crozier\n", 1),
    );
    let said = regeneration_gate(root.path()).expect_err("the observation is gone");
    assert_eq!(
        said,
        format!(
            "the regenerated ledger is not the committed one:\n{}",
            ledger_text("")
        )
    );
    let checking = run_scratch_comparisons(root.path(), None);
    let output = String::from_utf8_lossy(&checking.stderr);
    assert!(
        !checking.status.success()
            && output.contains(&format!("overlay: {}", departures_ledger::LEDGER))
            && output.contains(&format!("`{}` is stale", row.trim_end()))
            && !output.contains("base: "),
        "{output}"
    );
}

/// One committed row edited by hand — its observing comparison, its line or
/// its file's owner — is no longer what the comparisons record.
#[test]
fn the_gate_fails_when_a_committed_row_is_edited_by_hand() {
    let (base, overlay) = scratch_goldens();
    let recorded = observed_row(&overlay, &base, WRAPPER, 3);
    for edited in [
        observed_row(&base, &base, WRAPPER, 3),
        observed_row(&overlay, &base, WRAPPER, 4),
    ] {
        let root = overlay_repository(&ledger_text(&edited));
        let said = regeneration_gate(root.path()).expect_err("an edited row");
        assert!(
            said.starts_with("the regenerated ledger is not the committed one")
                && said.ends_with(&ledger_text(&recorded)),
            "{edited:?}: {said}"
        );
        let checking = run_scratch_comparisons(root.path(), None);
        let output = String::from_utf8_lossy(&checking.stderr);
        assert!(
            !checking.status.success()
                && output.contains(&format!("`{}` is stale", edited.trim_end()))
                && output.contains(&format!("`{}` is unrecorded", recorded.trim_end())),
            "{edited:?}: {output}"
        );
    }
    // An owner the file does not belong to is refused when the ledger loads,
    // before any comparison records.
    let misowned = observed_row(&overlay, &overlay, WRAPPER, 3);
    let root = overlay_repository(&ledger_text(&misowned));
    let said = regeneration_gate(root.path()).expect_err("a misowned row");
    assert!(
        said.starts_with("the recording run failed")
            && said.contains(&format!(
                "names file `{WRAPPER}`, which no comparison of golden `{overlay}` reads"
            )),
        "{said}"
    );
}

/// `just departures-ledger`'s second half: merge what its first half recorded
/// under [`departures_ledger::RECORD_ENV`] into the committed ledger, then
/// hold the result to the ledger's contract.
#[test]
#[ignore = "the ledger's regeneration step; run via `just departures-ledger`"]
fn write_departures_ledger() {
    let root = crate::repo_root();
    let records = std::env::var_os(departures_ledger::RECORD_ENV)
        .unwrap_or_else(|| panic!("set {} to the records", departures_ledger::RECORD_ENV));
    let merged = departures_ledger::merge_records(root, Path::new(&records))
        .unwrap_or_else(|error| panic!("{error}"));
    std::fs::write(root.join(departures_ledger::LEDGER), merged).expect("write the ledger");
    if let Err(failures) = load_departure_ledger(root) {
        panic!(
            "the regenerated ledger breaks its contract:\n{}",
            failures.join("\n")
        );
    }
}

/// The committed inventory of compared goldens is exactly the one the
/// comparisons' registrations derive, so the in-process comparison of
/// `tests/generation.rs`, which reads it, validates against the same list.
#[test]
fn compared_goldens_inventory_is_current() {
    let root = crate::repo_root();
    let derived = compared_goldens(root).render();
    let path = root.join(departures_ledger::INVENTORY);
    if std::env::var_os("CROZIER_UPDATE_COMPARED_GOLDENS").is_some() {
        std::fs::write(&path, &derived).expect("write the inventory");
        return;
    }
    let committed = std::fs::read_to_string(&path).unwrap_or_default();
    assert!(
        committed == derived,
        "{} is not the inventory the registered comparisons derive; regenerate it with \
         `{}` and commit it",
        departures_ledger::INVENTORY,
        departures_ledger::INVENTORY_REGENERATE
    );
}

/// The inventory's regeneration command runs from the repository root: it
/// selects the `crozier-e2e` package (the root package holds no such test), the
/// e2e binary, and exactly the test above, by the path nextest names it with;
/// `departures-ledger.sh` refuses a stale inventory with this same command.
#[test]
fn the_inventory_regeneration_command_selects_the_inventory_test() {
    let command = departures_ledger::INVENTORY_REGENERATE;
    let test = format!(
        "{}::compared_goldens_inventory_is_current",
        module_path!().rsplit("::").next().unwrap()
    );
    assert_eq!(departures_ledger::INVENTORY_TEST, test);
    let words: Vec<&str> = command.split_whitespace().collect();
    let package = words
        .iter()
        .position(|word| *word == "-p")
        .map(|at| words[at + 1]);
    assert_eq!(package, Some(env!("CARGO_PKG_NAME")), "{command}");
    assert!(
        command.ends_with(&format!("-E 'binary(e2e) & test(={test})'")),
        "{command}"
    );
    assert!(command.starts_with("CROZIER_UPDATE_COMPARED_GOLDENS=1 cargo nextest run --locked "));
    let script =
        std::fs::read_to_string(crate::repo_root().join("crates/crozier-e2e/departures-ledger.sh"))
            .unwrap();
    assert!(
        script.contains(&format!("inventory_test='{test}'")),
        "departures-ledger.sh does not preflight {test}"
    );
    assert!(
        script.contains(&format!(
            "inventory_regenerate=\"{}\"",
            command.replace(&test, "$inventory_test")
        )),
        "departures-ledger.sh does not print {command}"
    );
}

/// The ledger's documented format is the loader's: the header and the
/// regeneration command `docs/departures/README.md` states are the ones the
/// loader and the failures use, and the `justfile` holds that recipe.
#[test]
fn the_documented_ledger_format_is_the_loaders() {
    let root = crate::repo_root();
    let page = std::fs::read_to_string(root.join("docs/departures/README.md")).unwrap();
    for said in [
        departures_ledger::LEDGER,
        departures_ledger::REGENERATE,
        departures_ledger::RECORD_ENV,
        &departures_ledger::HEADER
            .split('\t')
            .map(|column| format!("`{column}`"))
            .collect::<Vec<_>>()
            .join(", "),
    ] {
        assert!(
            page.contains(said),
            "docs/departures/README.md does not say {said:?}"
        );
    }
    let justfile = std::fs::read_to_string(root.join("justfile")).unwrap();
    let recipe = departures_ledger::REGENERATE.trim_start_matches("just ");
    assert!(
        justfile.lines().any(|line| line
            .strip_prefix(recipe)
            .is_some_and(|rest| rest.starts_with(':') || rest.starts_with(" *args:"))),
        "the justfile has no `{recipe}` recipe"
    );
    // The recipe runs the crozier-e2e project's target, whose script records.
    let script =
        std::fs::read_to_string(root.join("crates/crozier-e2e/departures-ledger.sh")).unwrap();
    assert!(script.contains(departures_ledger::RECORD_ENV));
    assert!(script.contains("write_departures_ledger"));
}

sdk_env_full_schema!("departures_ledger_gate.rs";
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    departure_ledger_holds_to_its_contract,
    rows_naming_an_unknown_departure_golden_or_file_are_refused,
    duplicate_or_unsorted_rows_are_refused,
    a_malformed_ledger_is_refused,
    an_opened_ledger_validates_each_golden_s_rows_when_asked_for_them,
    a_file_also_carved_out_at_file_level_is_refused,
    a_carve_out_the_inventory_records_is_refused_at_load,
    the_corpus_gate_holds_its_golden_to_the_ledger,
    the_flat_and_reporter_comparison_holds_the_ledger,
    an_overlay_is_held_to_its_own_rows_on_the_files_it_inherits,
    recorded_departures_merge_into_the_ledger_comparison_by_comparison,
    the_ledger_has_exactly_its_five_columns,
    a_regenerated_ledger_passes_when_an_overlay_observes_a_departure_on_a_base_file,
    the_gate_fails_when_an_observation_is_removed_from_the_comparison_that_observed_it,
    the_gate_fails_when_a_committed_row_is_edited_by_hand,
    compared_goldens_inventory_is_current,
    the_inventory_regeneration_command_selects_the_inventory_test,
    the_documented_ledger_format_is_the_loaders,
    a_recorded_departure_passes_and_any_other_difference_fails,
    a_stale_row_fails_naming_it,
    an_unrecorded_departure_fails_naming_it,
);
