//! The shapes the certified-pair screen's sibling-file comparisons found, each
//! settled against a from-scratch document under [`DIR`] and the certified
//! pair's complete tree for it (Fern CLI 5.216.0, fern-python-sdk 5.42.0):
//!
//! - `sibling-container-schemas`: a relative `$ref` into one container of a
//!   sibling file (`./shared_definitions.yaml#/schemas/GUID`, and that file's
//!   own `#/schemas/ErrorResponse`) imports the schema under its last segment,
//!   as cloudfoundry/app-autoscaler's custom-metrics document (`3a8dc3a8efd7`)
//!   needs.
//! - `resources-tag-root-import`: a tag package named `resources` re-exports
//!   its hoisted types in the root `__init__.py` slot between `.errors` and
//!   `from . import` (KORTxyz/ogcapi-gpkg, `7aa3e80e307f`).
//! - `annotated-union-and-copied-refs`: an annotation over a one-member union
//!   documents nothing, and one beside a `$ref` naming `properties` (copied in
//!   place) documents its field and its copy as an annotated `$ref` does
//!   (ogcapi-gpkg).
//! - `nullable-object-variant-example`: the `nullable-object-variant-example`
//!   departure's worked examples (ogcapi-gpkg).
//!
//! Every case runs the real binary and compares its SDK with the certified tree
//! file for file. A repaired rule is shown to fail the comparison once the
//! bytes crozier wrote before the repair are written back.
//!
//! These cases run in their own cache target, `crozier-e2e:test-sibling-comparisons`,
//! keyed on the crate, the e2e sources, ruff and `siblingComparisonReads` (this
//! directory, the departures ledger and its inventory): a file they start
//! reading is added there, or a change to it never reruns them.

use std::path::{Path, PathBuf};

use super::{departure_ledger, golden_tree_failures, probe_command, repo_root};

/// Where the measurements live; each case's `fern-expected/` is a compared golden.
pub(crate) const DIR: &str = "docs/fern-measurements/sibling-comparisons";

/// Every case, each compared whole in python-enums.
const CASES: &[&str] = &[
    "sibling-container-schemas",
    "resources-tag-root-import",
    "annotated-union-and-copied-refs",
    "nullable-object-variant-example",
];

/// Each repaired rule's case and its characteristic bytes in the certified
/// pair's tree: `(case, file, certified bytes, what crozier wrote before)`.
const REPAIRS: &[(&str, &str, &str, &str)] = &[
    (
        "sibling-container-schemas",
        "src/fern/readings/client.py",
        "def latest_reading(self, meter_id: Guid,",
        "def latest_reading(self, meter_id: str,",
    ),
    (
        "resources-tag-root-import",
        "src/fern/__init__.py",
        "    from .resources import GetResourcesRequestF\n    from . import resources, styles\n",
        "    from . import resources, styles\n    from .resources import GetResourcesRequestF\n",
    ),
    (
        "annotated-union-and-copied-refs",
        "src/fern/types/layer.py",
        "FieldMetadata(alias=\"dataType\"), pydantic.Field(alias=\"dataType\")\n",
        "FieldMetadata(alias=\"dataType\"), pydantic.Field(alias=\"dataType\", description=\"Type of data represented in the layer.\")\n",
    ),
    (
        "annotated-union-and-copied-refs",
        "src/fern/types/layer.py",
        "    kind: typing.Optional[LayerKind] = None\n",
        "    kind: typing.Optional[LayerKind] = pydantic.Field(default=None)\n    \"\"\"\n    The kind's own description.\n    \"\"\"\n\n",
    ),
    (
        "annotated-union-and-copied-refs",
        "src/fern/types/layer_properties_schema.py",
        "    \"\"\"\n    The properties the layer's features carry.\n    \"\"\"\n\n",
        "",
    ),
];

fn spec(case: &str) -> PathBuf {
    repo_root().join(DIR).join(case).join("openapi.yml")
}

fn golden(case: &str) -> String {
    format!("{DIR}/{case}/fern-expected")
}

fn generate(case: &str, out: &Path) {
    probe_command(&spec(case), out)
        .args(["--enum-type", "python-enums"])
        .assert()
        .success();
}

/// crozier's python-enums SDK for `case` against its certified-pair tree.
fn failures(case: &str, out: &Path) -> Vec<String> {
    let golden = golden(case);
    let ledger = departure_ledger()
        .golden(&golden, &[])
        .unwrap_or_else(|failures| panic!("{}", failures.join("\n")));
    golden_tree_failures(
        &format!("{case} (python-enums)"),
        &spec(case).display().to_string(),
        &ledger,
        &repo_root().join(&golden),
        out,
    )
}

/// [`failures`] over a tree a test tampered with on purpose, recording nothing
/// under `just departures-ledger`.
fn tampered_failures(case: &str, out: &Path) -> Vec<String> {
    super::departures_ledger::perturbed(|| failures(case, out))
}

fn read(path: &Path) -> String {
    std::fs::read_to_string(path).unwrap_or_else(|error| panic!("{}: {error}", path.display()))
}

/// Each case is the certified pair's tree file for file, the departure's
/// worked examples apart.
#[test]
fn sibling_comparison_documents_match_the_certified_pair() {
    let mut all = Vec::new();
    for case in CASES {
        let temp = tempfile::tempdir().expect("output tempdir");
        let out = temp.path().join("sdk");
        generate(case, &out);
        all.extend(failures(case, &out));
    }
    assert!(all.is_empty(), "{}", all.join("\n\n"));
}

/// Each repaired rule's certified bytes are crozier's, and writing back what
/// crozier wrote before the repair fails the comparison.
#[test]
fn sibling_comparison_repairs_fail_once_the_old_bytes_are_written_back() {
    for (case, file, certified, before) in REPAIRS {
        let temp = tempfile::tempdir().expect("output tempdir");
        let out = temp.path().join("sdk");
        generate(case, &out);
        let path = out.join(file);
        let written = read(&path);
        assert!(
            written.contains(certified),
            "{case}: {file} lacks the certified bytes {certified:?}"
        );
        std::fs::write(&path, written.replacen(certified, before, 1)).expect("tamper");
        let tampered = tampered_failures(case, &out);
        assert!(
            tampered.iter().any(|failure| failure.contains(file)),
            "{case}: writing {before:?} back into {file} must fail the comparison: {tampered:?}"
        );
    }
}

/// A document whose sibling file is absent fails with an actionable message
/// naming the file it could not read, and generates the named types once the
/// sibling is restored beside it.
#[test]
fn a_missing_sibling_container_file_fails_actionably_and_recovers() {
    let temp = tempfile::tempdir().expect("tempdir");
    let case = repo_root().join(DIR).join("sibling-container-schemas");
    std::fs::copy(case.join("openapi.yml"), temp.path().join("openapi.yml")).expect("copy");
    let out = temp.path().join("sdk");
    let run = probe_command(&temp.path().join("openapi.yml"), &out)
        .assert()
        .failure();
    let stderr = String::from_utf8_lossy(&run.get_output().stderr).into_owned();
    // crozier's own wording, not the OS's: the not-found text differs per
    // platform ("No such file or directory" against Windows' "The system
    // cannot find the file specified.").
    assert!(
        stderr
            .contains("could not resolve remote $ref `./shared_definitions.yaml#/responses/Error`")
            && stderr.contains("could not read ")
            && stderr.contains("shared_definitions.yaml: "),
        "{stderr}"
    );
    assert!(!out.join("src/fern/types/guid.py").exists());
    std::fs::copy(
        case.join("shared_definitions.yaml"),
        temp.path().join("shared_definitions.yaml"),
    )
    .expect("copy the sibling");
    probe_command(&temp.path().join("openapi.yml"), &out)
        .assert()
        .success();
    assert!(read(&out.join("src/fern/types/guid.py")).contains("Guid = str"));
}

sdk_env_full_schema!("sibling_comparisons.rs";
    // Known defect, from the example generator crozier shares with the certified
    // pair: the `nullable-object-variant-example` departure's member example writes
    // a number array as one item (`coordinates=[1.1]`) under `Point`'s `minItems: 2`,
    // so the body is no variant of `Geometry` (the pair's own docstring omits the
    // required coordinates, and is rejected too).
    sibling_comparison_documents_match_the_certified_pair [
        "PUT /features/{featureId}": "1.1 is not of type 'array'",
    ],
    sibling_comparison_repairs_fail_once_the_old_bytes_are_written_back,
    a_missing_sibling_container_file_fails_actionably_and_recovers,
);
