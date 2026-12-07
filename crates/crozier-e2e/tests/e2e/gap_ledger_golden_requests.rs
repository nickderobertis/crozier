//! Worked calls of registered goldens that the certified pair (Fern CLI
//! 5.216.0 / fern-python-sdk 5.42.0) writes and a full-schema request
//! validation rejects, where a valid value exists: tamoss's video essence
//! parameters, whose `if` of nothing but `properties` holds when `vfr` is
//! left out, so its `then` requires `frame_rate`; tamoss's segment body, a
//! `oneOf` of one segment or a list of them whose list's `timerange` is the
//! name placeholder its pattern rejects; and short.io's list of
//! `prefixItems` tuples, whose declared example (`["title", "My title"]`, of
//! another shape) Fern reads as `[[], []]` beneath `minItems: 2`. Each is
//! driven through the compiled binary over a small document reproducing the
//! shape, and asserts the value crozier writes, which the schema accepts
//! (`unsatisfied-body-example-arguments`, `schema-rejected-name-example`,
//! `schema-rejected-array-length-example`).

use std::path::{Path, PathBuf};

use super::crozier;

/// The OpenAPI 3.1 shapes: the conditional object and the segment union.
const SPEC: &str = include_str!("gap_ledger_golden_requests.yml");

/// The OpenAPI 3.0 tuple list, as short.io declares it.
const TUPLES: &str = include_str!("gap_ledger_golden_requests_tuples.yml");

fn generate(dir: &Path, spec: &str) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec).expect("write spec");
    let out = dir.join("out");
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--no-config"])
        .assert()
        .success();
    crate::full_schema::check(&dir.join("openapi.yml"), &out);
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

fn assert_has(text: &str, needle: &str) {
    assert!(text.contains(needle), "missing {needle:?} in:\n{text}");
}

fn assert_lacks(text: &str, needle: &str) {
    assert!(!text.contains(needle), "unexpected {needle:?} in:\n{text}");
}

/// An object whose `if` names only `properties` (`vfr`) holds for a value
/// leaving them all out, so its `then`'s `frame_rate` is required of the
/// minimal call; Fern's `VideoFlowEssenceParameters(frame_width=1)` lacks it,
/// crozier's passes it, with the import of the model it constructs.
#[test]
fn a_properties_only_if_holds_its_then_required_names() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), SPEC);
    let client = read(&out, "src/fern/flows/client.py");
    assert_has(
        &client,
        "            essence_parameters=VideoFlowEssenceParameters(\n                frame_width=1,\n                frame_rate=VideoFlowEssenceParametersFrameRate(\n                    numerator=1,\n                ),\n            ),\n",
    );
    assert_has(&client, "    VideoFlowEssenceParametersFrameRate,\n");
    let reference = read(&out, "reference.md");
    assert_has(
        &reference,
        "frame_rate=VideoFlowEssenceParametersFrameRate(",
    );
}

/// A list documenting a union's list member (one segment or a list of them)
/// is repaired as a list of that member: its segment's `timerange`, Fern's
/// `"timerange"` placeholder its pattern rejects, is a value the pattern
/// accepts.
#[test]
fn a_union_list_member_repairs_its_items() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), SPEC);
    let client = read(&out, "src/fern/segments/client.py");
    assert_has(
        &client,
        "            request=[\n                Segment(\n                    object_id=\"object_id\",\n                    timerange=\"\",\n                )\n            ],\n",
    );
    assert_lacks(&client, "timerange=\"timerange\"");
}

/// A declared example of another shape than its list of tuples
/// (`["title", "My title"]`) reads as empty tuples, `[[], []]`, which
/// `minItems: 2` rejects; crozier's are the tuples the `prefixItems` build.
#[test]
fn an_empty_declared_tuple_is_built_from_its_prefix_items() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), TUPLES);
    let client = read(&out, "src/fern/links/client.py");
    assert_has(
        &client,
        "            request=[[\"title\", \"string\"], [\"title\", \"string\"]],\n",
    );
    assert_lacks(&client, "request=[[], []]");
}

sdk_env_full_schema!("gap_ledger_golden_requests.rs";
    a_properties_only_if_holds_its_then_required_names,
    a_union_list_member_repairs_its_items,
    an_empty_declared_tuple_is_built_from_its_prefix_items,
);
