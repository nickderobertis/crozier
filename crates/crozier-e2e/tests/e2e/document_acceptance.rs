//! The document-acceptance handed-off area: documents the certified pair reads
//! where crozier refused, failed to parse or wrote invalid Python, each
//! measured from scratch under
//! `docs/fern-measurements/handed-off/document-acceptance/<root cause>/` and
//! triaged in `docs/fern-measurements/handed-off/document-acceptance.tsv`.
//!
//! - A cause recorded `parity-gap-repaired` generates its measurement's
//!   certified-pair tree, in both enum modes where the mode changes it, by
//!   default and under `--fern-strict`.
//! - A cause recorded `refusal-kept` is refused in both modes with the class
//!   `docs/fern-refusals/README.md` records, as the certified pair refuses it.
//! - Each refusal class narrowed for a cause still fires on a control of the
//!   shape the certified pair refuses.

use std::path::{Path, PathBuf};

use super::departures_ledger::GoldenLedger;
use super::{
    crozier, departure_ledger, golden_path, golden_tree_failures, probe_artifact_digest,
    probe_command, repo_root, walk_files,
};

pub(crate) const DOCUMENT_ACCEPTANCE_DIR: &str =
    "docs/fern-measurements/handed-off/document-acceptance";
/// The area's triage record: one row per root cause, its verdict among them.
const TRIAGE: &str = "docs/fern-measurements/handed-off/document-acceptance.tsv";
/// A measurement's literals overlay over its `fern-expected/`.
const OVERLAY_DIR: &str = "expected-literals";
const MANIFEST: &str = ".crozier-overlay.json";

/// The refusal line crozier prints for each cause the triage records
/// `refusal-kept`; `the_refusals_are_the_triage_s_refusal_kept_rows` holds the
/// two lists to one set.
const REFUSED: [(&str, &str); 4] = [
    (
        "crozier-refuses-dangling-component-ref",
        "unresolved-reference: paths//payments/post/responses/403: #/components/schemas/payment_error",
    ),
    (
        "crozier-refuses-unreferenced-path-parameter",
        "path-parameter-unreferenced: GET /trees/{treeId} parameter growerId",
    ),
    (
        "never-compared-request-property-camelcase-collision",
        "request-property-camelcase-collision: GET /loans parameters \"shelf\" and \"shelf[]\" normalize to the same identifier",
    ),
    ("null-info-paths-components", "missing-info-object: info"),
];

/// Rows whose measurements this module holds, including reconciled causes.
fn triage_rows() -> Vec<Vec<String>> {
    [TRIAGE, "docs/fern-measurements/handed-off/remeasure.tsv"]
        .into_iter()
        .flat_map(|path| {
            let text = std::fs::read_to_string(repo_root().join(path))
                .unwrap_or_else(|error| panic!("{path}: {error}"));
            text.lines()
                .skip(1)
                .map(|row| row.split('\t').map(str::to_string).collect::<Vec<_>>())
                .filter(|cells| {
                    cells.get(3).is_some_and(|measurement| {
                        measurement.starts_with(&format!("{DOCUMENT_ACCEPTANCE_DIR}/"))
                    })
                })
                .collect::<Vec<_>>()
        })
        .collect()
}

/// The triage's root causes recorded with `verdict`, in row order.
fn causes(verdict: &str) -> Vec<String> {
    triage_rows()
        .into_iter()
        .filter_map(|cells| (cells[2] == verdict).then(|| cells[1].clone()))
        .collect()
}

/// The causes whose measurement crozier byte-matches.
fn repaired() -> Vec<String> {
    causes("parity-gap-repaired")
}

/// The repaired causes whose document declares an enum, so the literals mode
/// changes the certified pair's tree and an overlay holds it.
fn with_literals() -> Vec<String> {
    repaired()
        .into_iter()
        .filter(|case| case_dir(case).join(OVERLAY_DIR).is_dir())
        .collect()
}

/// Every tree this module compares: each repaired cause's `fern-expected/`
/// and each literals overlay, the overlay's manifest excluded.
pub(super) fn compared() -> Vec<(String, Vec<String>)> {
    repaired()
        .iter()
        .map(|case| {
            (
                format!("{DOCUMENT_ACCEPTANCE_DIR}/{case}/fern-expected"),
                Vec::new(),
            )
        })
        .chain(with_literals().iter().map(|case| {
            (
                format!("{DOCUMENT_ACCEPTANCE_DIR}/{case}/{OVERLAY_DIR}"),
                vec![MANIFEST.to_string()],
            )
        }))
        .collect()
}

fn case_dir(case: &str) -> PathBuf {
    repo_root().join(DOCUMENT_ACCEPTANCE_DIR).join(case)
}

fn spec(case: &str) -> PathBuf {
    case_dir(case).join("openapi.yml")
}

/// crozier's SDK for `spec`, in `enum_type`, by default or under
/// `--fern-strict`, against `expected` held to `ledger`.
fn tree_failures(
    name: &str,
    spec: &Path,
    expected: &Path,
    ledger: &GoldenLedger,
    enum_type: &str,
    strict: bool,
) -> Vec<String> {
    let out = tempfile::tempdir().expect("tempdir");
    let mut command = probe_command(spec, out.path());
    command.args(["--enum-type", enum_type]);
    if strict {
        command.arg("--fern-strict");
    }
    let result = command.output().expect("crozier runs");
    let label = format!("{name} (enum-type {enum_type}, fern-strict {strict})");
    if !result.status.success() {
        return vec![format!(
            "{label}: crozier refused a document the certified pair generates: {}",
            String::from_utf8_lossy(&result.stderr)
        )];
    }
    golden_tree_failures(
        &label,
        &spec.display().to_string(),
        ledger,
        expected,
        out.path(),
    )
}

/// `case`'s literals tree: `fern-expected/` less the files the manifest
/// removes, the overlay laid over it, held to the manifest's digest of the
/// complete tree the certified pair generated; and the ledger that tree is
/// held to.
fn literals_tree(case: &str) -> Result<(tempfile::TempDir, GoldenLedger), String> {
    let overlay = case_dir(case).join(OVERLAY_DIR);
    let text = std::fs::read_to_string(overlay.join(MANIFEST))
        .map_err(|error| format!("{case}: cannot read its literals manifest: {error}"))?;
    let manifest: serde_json::Value = serde_json::from_str(&text)
        .map_err(|error| format!("{case}: invalid literals manifest: {error}"))?;
    let pair = crozier::emit::certified_fern_pair();
    for (key, value) in [
        ("enum_type", "literals"),
        ("base", "fern-expected"),
        ("fern_cli_version", pair.cli),
        ("fern_python_sdk_version", pair.python_sdk),
    ] {
        if manifest[key] != value {
            return Err(format!(
                "{case}: its literals manifest must record {key} `{value}`"
            ));
        }
    }
    let removed: Vec<String> = manifest["removed"]
        .as_array()
        .ok_or_else(|| format!("{case}: its literals manifest has no `removed` list"))?
        .iter()
        .map(|entry| {
            entry
                .as_str()
                .map(str::to_string)
                .ok_or_else(|| format!("{case}: `removed` lists a non-path: {entry}"))
        })
        .collect::<Result<_, _>>()?;
    let tree = tempfile::tempdir().map_err(|error| format!("tempdir: {error}"))?;
    let copy = |from: &Path, rel: &str| -> Result<(), String> {
        let to = tree.path().join(rel);
        std::fs::create_dir_all(to.parent().expect("a file has a parent"))
            .and_then(|()| std::fs::copy(from.join(rel), &to).map(drop))
            .map_err(|error| format!("{case}: cannot copy {rel}: {error}"))
    };
    let base = case_dir(case).join("fern-expected");
    for rel in walk_files(&base) {
        if !removed.contains(&rel) {
            copy(&base, &rel)?;
        }
    }
    let own: std::collections::BTreeSet<String> = walk_files(&overlay)
        .into_iter()
        .filter(|rel| rel != MANIFEST)
        .collect();
    for rel in &own {
        copy(&overlay, rel)?;
    }
    let digest = probe_artifact_digest(tree.path())?;
    if manifest["digest"] != digest.as_str() {
        return Err(format!(
            "{case}: the rebuilt literals tree hashes to {digest}, not the {} its manifest \
             records — a committed Fern file changed; restore it",
            manifest["digest"]
        ));
    }
    let ledger = departure_ledger()
        .golden(
            &format!("{DOCUMENT_ACCEPTANCE_DIR}/{case}/{OVERLAY_DIR}"),
            &[],
        )
        .and_then(|own_rows| {
            Ok(own_rows.inherit(
                departure_ledger().golden(&golden_path(&base), &[])?,
                own,
                &removed,
            ))
        })
        .map_err(|failures| failures.join("\n"))?;
    Ok((tree, ledger))
}

// llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] Each journey generates one small SDK per mode through the binary, on the crozier-e2e edge every other golden comparison shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
/// Every repaired cause's measurement generates the certified pair's tree,
/// by default and under `--fern-strict`.
#[test]
fn each_repaired_cause_generates_its_certified_pair_tree() {
    let mut failures = Vec::new();
    let repaired = repaired();
    assert!(!repaired.is_empty(), "{TRIAGE} records no repaired cause");
    for case in &repaired {
        let golden = format!("{DOCUMENT_ACCEPTANCE_DIR}/{case}/fern-expected");
        let ledger = departure_ledger()
            .golden(&golden, &[])
            .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
        for strict in [false, true] {
            failures.extend(tree_failures(
                case,
                &spec(case),
                &repo_root().join(&golden),
                &ledger,
                "python-enums",
                strict,
            ));
        }
    }
    assert!(failures.is_empty(), "{}", failures.join("\n\n"));
}

/// The repaired causes whose document declares an enum generate the certified
/// pair's literals tree too.
#[test]
fn enum_bearing_repairs_generate_the_literals_tree_too() {
    let mut failures = Vec::new();
    for case in &with_literals() {
        let (tree, ledger) = literals_tree(case).unwrap_or_else(|error| panic!("{error}"));
        for strict in [false, true] {
            failures.extend(tree_failures(
                case,
                &spec(case),
                tree.path(),
                &ledger,
                "literals",
                strict,
            ));
        }
    }
    assert!(failures.is_empty(), "{}", failures.join("\n\n"));
}

/// Each cause the certified pair refuses is refused by crozier in both modes,
/// writing nothing, with the class the registry records; the certified pair's
/// committed run shows its refusal (a non-zero exit, or exit 0 over a document
/// its log says it failed to parse).
#[test]
fn each_refused_cause_is_refused_in_both_modes() {
    for (case, diagnostic) in REFUSED {
        let dir = case_dir(case);
        let exit: i32 = std::fs::read_to_string(dir.join("exit-code"))
            .unwrap()
            .trim()
            .parse()
            .unwrap_or_else(|error| panic!("{case}: exit-code is no exit status: {error}"));
        let log = std::fs::read_to_string(dir.join("fern.log")).unwrap();
        assert!(
            exit != 0 || log.contains("Failed to parse openapi document"),
            "{case}: the committed certified-pair run records no refusal"
        );
        let class = diagnostic.split(':').next().unwrap();
        let classes =
            std::fs::read_to_string(repo_root().join("docs/fern-refusals/classes.tsv")).unwrap();
        assert!(
            classes
                .lines()
                .any(|row| row.split('\t').next() == Some(class) && row.contains("\trefuse\t")),
            "{case}: docs/fern-refusals/classes.tsv records no `refuse` class {class}"
        );
        for strict in [false, true] {
            let out = tempfile::tempdir().unwrap();
            let target = out.path().join("sdk");
            let mut command = probe_command(&spec(case), &target);
            if strict {
                command.arg("--fern-strict");
            }
            let result = command.output().unwrap();
            let stderr = String::from_utf8_lossy(&result.stderr);
            assert_eq!(
                result.status.code(),
                Some(1),
                "{case} (strict {strict}): {stderr}"
            );
            assert!(
                stderr.contains(diagnostic),
                "{case} (strict {strict}): {stderr}"
            );
            assert_eq!(stderr.trim().lines().count(), 1, "{case}: {stderr}");
            assert!(
                !target.exists(),
                "{case} (strict {strict}): a refusal writes nothing"
            );
        }
    }
}

fn run(dir: &Path, name: &str, text: &str, strict: bool) -> std::process::Output {
    let spec = dir.join(name);
    std::fs::write(&spec, text).unwrap();
    let mut command = probe_command(&spec, &dir.join(format!("{name}.sdk")));
    if strict {
        command.arg("--fern-strict");
    }
    command.output().unwrap()
}

/// `case`'s document with every `(from, to)` substitution applied, each of
/// which must change it.
fn edited(case: &str, edits: &[(&str, &str)]) -> String {
    let mut text = std::fs::read_to_string(spec(case)).unwrap();
    for (from, to) in edits {
        assert!(text.contains(from), "{case} no longer contains {from:?}");
        text = text.replace(from, to);
    }
    text
}

/// The refusal lines this module holds are exactly the triage's
/// `refusal-kept` rows, and every row carries a verdict this module holds, so
/// a newly triaged cause cannot go unchecked.
#[test]
fn the_refusals_are_the_triage_s_refusal_kept_rows() {
    let mut held: Vec<&str> = REFUSED.iter().map(|(case, _)| *case).collect();
    held.sort_unstable();
    let mut kept = causes("refusal-kept");
    kept.sort();
    assert_eq!(
        held, kept,
        "{TRIAGE}'s refusal-kept rows and REFUSED differ"
    );
    for cells in triage_rows() {
        let row = cells.join("\t");
        assert_eq!(cells.len(), 6, "{TRIAGE}: {row}");
        assert!(
            ["parity-gap-repaired", "refusal-kept"].contains(&cells[2].as_str()),
            "{TRIAGE}: {} is recorded `{}`, a verdict no test here holds",
            cells[1],
            cells[2]
        );
        assert!(case_dir(&cells[1]).join("openapi.yml").is_file(), "{row}");
    }
}

/// An `info` that is absent, as well as one written null, is refused in both
/// modes; giving the same document an Info Object recovers it.
#[test]
fn a_missing_info_refuses_and_an_info_object_recovers() {
    let temp = tempfile::tempdir().unwrap();
    for (name, info, refused) in [
        ("absent.yml", "", true),
        (
            "object.yml",
            "info:\n  title: Moorings\n  version: 1.0.0\n",
            false,
        ),
        ("sparse.yml", "info: {}\n", false),
    ] {
        let text = edited("null-info-paths-components", &[("info:\n", info)]);
        for strict in [false, true] {
            let result = run(temp.path(), name, &text, strict);
            let stderr = String::from_utf8_lossy(&result.stderr);
            if refused {
                assert_eq!(result.status.code(), Some(1), "{name}: {stderr}");
                assert!(
                    stderr.contains("missing-info-object: info"),
                    "{name}: {stderr}"
                );
            } else {
                assert!(
                    result.status.success(),
                    "{name} (strict {strict}): {stderr}"
                );
            }
        }
    }
}

/// Two components whose names differ only in their first letter's case are one
/// type, the later declaration: a document no operation of which answers the
/// earlier one generates in both modes, writing the certified pair's one
/// model. Where an operation answers it, the certified pair's example check
/// fails against the merged type and Fern refuses; crozier gives the earlier
/// component its own class, so the document is valid and the refusal only
/// Fern's limitation (#991): it generates in both modes, with and without
/// `--fern-strict`, each operation typed with its own component's class.
#[test]
fn first_letter_case_twins_merge_unless_an_operation_answers_the_earlier() {
    let dir = case_dir("crozier-refuses-type-name-collision");
    let probe = "first-letter-operationless-probe";
    assert_eq!(
        std::fs::read_to_string(dir.join(format!("{probe}.exit-code")))
            .unwrap()
            .trim(),
        "0"
    );
    let fern_print =
        std::fs::read_to_string(dir.join(format!("{probe}.fern-print.py.txt"))).unwrap();
    for strict in [false, true] {
        let out = tempfile::tempdir().unwrap();
        let mut command = probe_command(&dir.join(format!("{probe}.openapi.yml")), out.path());
        if strict {
            command.arg("--fern-strict");
        }
        command.assert().success();
        let types: Vec<String> = std::fs::read_dir(out.path().join("src/fern/types"))
            .unwrap()
            .map(|entry| entry.unwrap().file_name().to_string_lossy().into_owned())
            .filter(|name| name != "__init__.py")
            .collect();
        assert_eq!(types, ["print.py"], "strict {strict}");
        let stripped = crozier()
            .arg("internal-strip")
            .arg(out.path().join("src/fern/types/print.py"))
            .output()
            .unwrap();
        assert_eq!(
            String::from_utf8(stripped.stdout).unwrap(),
            fern_print,
            "strict {strict}"
        );
    }
    for (control, fern_says, file, own_class) in [
        (
            "first-letter-referenced-object-control",
            "Unexpected property \"id\"",
            "src/fern/client.py",
            "-> Print2:",
        ),
        (
            "first-letter-referenced-enum-control",
            "\"WALK\" is not a valid example for this enum",
            "src/fern/types/leg.py",
            "    mode: Mode2\n",
        ),
    ] {
        let log = std::fs::read_to_string(dir.join(format!("{control}.fern.log"))).unwrap();
        assert!(
            log.contains(fern_says),
            "{control}: the committed Fern log no longer refuses"
        );
        assert_eq!(
            std::fs::read_to_string(dir.join(format!("{control}.exit-code")))
                .unwrap()
                .trim(),
            "1"
        );
        for strict in [false, true] {
            let out = tempfile::tempdir().unwrap();
            let target = out.path().join("sdk");
            let mut command = probe_command(&dir.join(format!("{control}.openapi.yml")), &target);
            if strict {
                command.arg("--fern-strict");
            }
            let result = command.output().unwrap();
            let stderr = String::from_utf8_lossy(&result.stderr);
            assert_eq!(
                result.status.code(),
                Some(0),
                "{control} (strict {strict}): {stderr}"
            );
            let written = std::fs::read_to_string(target.join(file)).unwrap();
            assert!(
                written.contains(own_class),
                "{control} (strict {strict}): {file} lacks {own_class:?}:\n{written}"
            );
        }
    }
}

/// The narrowed refusals still fire on the shapes the certified pair refuses:
/// a response written as a `$ref` to a schema (`unresolved-reference`, the
/// dangling-ref measurement), a path key without a slash that is not empty,
/// a nullable extension reached through closed objects only, and a body whose
/// grandparent declares the path parameter's name.
#[test]
fn narrowed_refusals_still_fire_on_their_controls() {
    let temp = tempfile::tempdir().unwrap();
    let nullable_closed: String =
        std::fs::read_to_string(spec("crozier-refuses-nullable-error-extension"))
            .unwrap()
            .lines()
            .filter(|line| line.trim() != "additionalProperties: true")
            .map(|line| format!("{line}\n"))
            .collect();
    for (name, text, diagnostic) in [
        (
            "slashless.yml",
            edited("crozier-refuses-path-without-slash", &[("  '':\n", "  status:\n")]),
            "path-without-leading-slash: paths/status".to_string(),
        ),
        (
            "closed.yml",
            nullable_closed,
            "example-missing-required-property: POST /exports/get response extends nullable #/components/schemas/LedgerError".to_string(),
        ),
        (
            "grandparent.yml",
            std::fs::read_to_string(
                repo_root().join("docs/fern-refusals/request-property-name-collision/probe.yml"),
            )
            .unwrap(),
            "request-property-name-collision: PATCH /requests/{id} body property \"id\"".to_string(),
        ),
        (
            "case-collision.yml",
            std::fs::read_to_string(repo_root().join("docs/fern-refusals/type-name-collision/probe.yml"))
                .unwrap(),
            "type-name-collision".to_string(),
        ),
    ] {
        for strict in [false, true] {
            let result = run(temp.path(), name, &text, strict);
            let stderr = String::from_utf8_lossy(&result.stderr);
            assert_eq!(result.status.code(), Some(1), "{name} (strict {strict}): {stderr}");
            assert!(stderr.contains(&diagnostic), "{name} (strict {strict}): {stderr}");
        }
    }
    // Two query parameters whose names differ past their brackets still
    // generate, as the certified pair generates them.
    let distinct = edited(
        "never-compared-request-property-camelcase-collision",
        &[("name: shelf[]", "name: shelves[]")],
    );
    for strict in [false, true] {
        let result = run(temp.path(), "distinct.yml", &distinct, strict);
        assert!(
            result.status.success(),
            "{}",
            String::from_utf8_lossy(&result.stderr)
        );
    }
}

/// The repaired documents generate the method the certified pair writes for
/// each shape, and the doorbell body's calls pass each keyword once.
#[test]
fn repaired_documents_write_the_certified_pair_s_methods() {
    let temp = tempfile::tempdir().unwrap();
    for (case, module, needles) in [
        (
            "crozier-invalid-duplicate-parameter",
            "client.py",
            &["def send_alert(", "headline: typing.Optional[str] = OMIT,"][..],
        ),
        (
            "never-compared-request-property-name-collision",
            "client.py",
            &["def update_member(", "id_path_param: int,"][..],
        ),
        (
            "crozier-refuses-path-without-slash",
            "raw_client.py",
            &["def get_status("][..],
        ),
    ] {
        let out = temp.path().join(case);
        probe_command(&spec(case), &out).assert().success();
        let text = std::fs::read_to_string(out.join("src/fern").join(module)).unwrap();
        for needle in needles {
            assert!(text.contains(needle), "{case}: no {needle:?} in {module}");
        }
    }
    let client = std::fs::read_to_string(
        temp.path()
            .join("crozier-invalid-duplicate-parameter/src/fern/client.py"),
    )
    .unwrap();
    let forwarding: Vec<&str> = client
        .split("def ")
        .filter(|method| method.contains("headline=headline"))
        .collect();
    assert!(!forwarding.is_empty(), "no call forwards headline");
    for method in forwarding {
        assert_eq!(
            method.matches("headline=headline").count(),
            1,
            "a call passes headline twice:\n{method}"
        );
    }
}
// llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]

sdk_env_full_schema!("document_acceptance.rs";
    narrowed_refusals_still_fire_on_their_controls,
    ;
    "it replays committed golden sources, whose worked calls the registered goldens' request validation measures":
    each_repaired_cause_generates_its_certified_pair_tree,
    enum_bearing_repairs_generate_the_literals_tree_too,
    first_letter_case_twins_merge_unless_an_operation_answers_the_earlier,
    repaired_documents_write_the_certified_pair_s_methods,
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    each_refused_cause_is_refused_in_both_modes,
    the_refusals_are_the_triage_s_refusal_kept_rows,
    ;
    "the SDK it generates documents no call that sends a request":
    a_missing_info_refuses_and_an_info_object_recovers,
);
