//! The worked values of registered goldens that the certified pair (Fern CLI
//! 5.216.0 / fern-python-sdk 5.42.0) writes and their own schema rejects, where
//! an object nested in the body demands more than its required properties:
//! APIs.guru 9031af6a's `identification` (`minProperties: 1`), craftgo's
//! `Contact` (an `anyOf` of required alternatives), and free5gc's
//! `GlobalRanNodeId`, whose declared example satisfies all three alternatives
//! of its `oneOf`. Each is driven through the compiled binary over a small
//! document reproducing the shape, and each asserts the value crozier writes,
//! which the schema accepts; the certified pair's (`Identification()`,
//! `Contact()`, every id) it rejects, so none is Fern's
//! (`unsatisfied-body-example-arguments`).

use std::path::{Path, PathBuf};

use super::crozier;

/// The nested shapes, one operation each, and an `anyOf` control.
const SPEC: &str = include_str!("gap_ledger_golden_values.yml");

fn generate(dir: &Path) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), SPEC).expect("write spec");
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

/// An object with `minProperties: 1` and only optional properties sends `{}`
/// as Fern constructs it (`DeleteAccountRequestIdentification()`); crozier's
/// passes its first property, so the body holds one.
#[test]
fn a_nested_min_properties_object_passes_its_first_property() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path());
    let client = read(&out, "src/fern/accounts/client.py");
    assert_has(
        &client,
        "        client.accounts.delete_account(\n            identification=DeleteAccountRequestIdentification(\n                account_id=\"accountId\",\n            ),\n        )\n",
    );
    assert_lacks(&client, "DeleteAccountRequestIdentification()");
    let reference = read(&out, "reference.md");
    assert_has(
        &reference,
        "identification=DeleteAccountRequestIdentification(\n        account_id=\"accountId\",\n    ),",
    );
}

/// An object an `anyOf` of required alternatives constrains (craftgo's
/// `Contact`: an email or a phone) passes the first alternative's property;
/// Fern's `Contact()` satisfies neither.
#[test]
fn a_nested_any_of_object_passes_its_first_alternative() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path());
    let client = read(&out, "src/fern/customers/client.py");
    assert_has(
        &client,
        "        client.customers.create_customer(\n            name=\"name\",\n            contact=Contact(\n                email=\"email\",\n            ),\n        )\n",
    );
    assert_lacks(&client, "Contact()");
}

/// A declared example setting every id of a `oneOf` of required-only
/// alternatives (free5gc's `GlobalRanNodeId`) satisfies all three, which the
/// `oneOf` rejects; crozier's keeps the first alternative's `n3iwf_id` alone,
/// with the example's own values, and imports no model only the left-out
/// `g_nb` constructed.
#[test]
fn a_declared_example_satisfying_several_one_of_alternatives_keeps_the_first() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path());
    let client = read(&out, "src/fern/subscriptions/client.py");
    assert_has(
        &client,
        "        client.subscriptions.subscribe(\n            nodes=[\n                RanNodeId(\n                    plmn=\"00101\",\n                    n3iwf_id=\"iwf-1\",\n                )\n            ],\n        )\n",
    );
    for left_out in ["g_nb=", "nge_nb_id=", "GNb"] {
        let examples = &client[client.find("Examples").expect("an example")..];
        assert_lacks(
            &examples[..examples.find("\"\"\"").expect("docstring end")],
            left_out,
        );
    }
}

/// The same object built from its schema alone, as a required field of the
/// body, passes the first alternative's property beside its required one.
#[test]
fn a_nested_one_of_object_passes_its_first_alternative() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path());
    let client = read(&out, "src/fern/nodes/client.py");
    assert_has(
        &client,
        "        client.nodes.register_node(\n            node=RanNodeId(\n                plmn=\"plmn\",\n                n3iwf_id=\"n3IwfId\",\n            ),\n        )\n",
    );
}

/// A `oneOf` of open objects requiring nothing (rd-alliance's `PatchRelation`
/// items) accepts no `{}`: both alternatives do, so Fern's
/// `PatchRelationItemZero()` is rejected. crozier's passes the first
/// alternative's `value` as a list, which the second's string `value` refuses,
/// built to its items' pattern; `{"value": ["msc:g0"]}` matches the first
/// alternative alone. The same shape under `anyOf` accepts `{}` and keeps
/// Fern's empty constructor.
#[test]
fn a_one_of_of_open_objects_passes_the_field_only_the_first_accepts() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path());
    let relations = read(&out, "src/fern/relations/client.py");
    assert_has(
        &relations,
        "        client.relations.patch_relations(\n            request=[\n                PatchRelationItemZero(\n                    value=[\"msc:g0\"],\n                )\n            ],\n        )\n",
    );
    assert_lacks(&relations, "PatchRelationItemZero()");
    let routes = read(&out, "src/fern/routes/client.py");
    assert_has(
        &routes,
        "        client.routes.patch_routes(\n            request=[RoutePatchItemZero()],\n        )\n",
    );
}

/// free5gc-pdu-session's `pgwS8cFteid` (`format: byte`) is declared as the
/// string `pgwS8cFteid`, which is no base64 (eleven characters); the
/// certified pair passes it as it stands. crozier's is `"c3RyaW5n"`, the
/// base64 of `string`, which a validator reading `format: byte` accepts
/// (`schema-rejected-name-example`).
#[test]
fn a_declared_byte_body_field_is_base64() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path());
    let client = read(&out, "src/fern/sessions/client.py");
    assert_has(&client, "            pgw_s8c_fteid=\"c3RyaW5n\",\n");
    assert_lacks(&client, "pgw_s8c_fteid=\"pgwS8cFteid\"");
}

sdk_env_full_schema!("gap_ledger_golden_values.rs";
    a_nested_min_properties_object_passes_its_first_property,
    a_nested_any_of_object_passes_its_first_alternative,
    a_declared_example_satisfying_several_one_of_alternatives_keeps_the_first,
    a_nested_one_of_object_passes_its_first_alternative,
    a_one_of_of_open_objects_passes_the_field_only_the_first_accepts,
    a_declared_byte_body_field_is_base64,
);
