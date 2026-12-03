//! The worked-example keyword order and value gaps the certified-pair gap
//! ledger measured on unregistered documents (`spike-gap-ledger`, Fern CLI
//! 5.216.0 / fern-python-sdk 5.42.0), each driven through the compiled binary
//! over a small document written for its shape. Every expected call is the one
//! the certified pair writes for the witness shape the document reproduces, and
//! each call passes only keywords its method takes.

use std::path::{Path, PathBuf};

use super::crozier;

/// paypal's `capture_request` and epilot's `CreateFlowTemplate`, each
/// restating a parent's property, and epilot's optional `Trigger` union.
const BODIES: &str = include_str!("gap_ledger_example_order_bodies.yml");
/// echopoint's `FlowNode` variants extending `BaseFlowNode`, nginx's
/// single-member credential union, and uploadcare's reused multipart body.
const MEMBERS: &str = include_str!("gap_ledger_example_order_members.yml");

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

/// Every top-level keyword the docstring's worked `client.<group>.<method>(…)`
/// call passes is a parameter of that method's signature.
fn assert_call_binds(client: &str, method: &str) {
    let signature_start = client
        .find(&format!("    def {method}(\n"))
        .unwrap_or_else(|| panic!("no `{method}` in:\n{client}"));
    let signature_end = signature_start
        + client[signature_start..]
            .find(") ->")
            .expect("signature end");
    let signature = &client[signature_start..signature_end];
    let call_start = client
        .find(&format!(".{method}(\n"))
        .unwrap_or_else(|| panic!("no worked `{method}` call in:\n{client}"));
    let call = &client[call_start..];
    let call = &call[..call.find("\n        )\n").expect("call end")];
    for line in call.lines().skip(1) {
        let Some(keyword) = line
            .strip_prefix("            ")
            .filter(|rest| !rest.starts_with(' ') && !rest.starts_with(')'))
            .and_then(|rest| rest.split_once('='))
            .map(|(keyword, _)| keyword)
        else {
            continue;
        };
        assert!(
            signature.contains(&format!("        {keyword}: ")),
            "`{method}` passes `{keyword}`, which its signature lacks:\n{signature}"
        );
    }
}

/// A flattened body passes a property it restates from its parent where the
/// parent declares it: paypal's `capture` docstring passes `invoice_id` and
/// `note_to_payer` ahead of the body's own `amount`, and epilot's
/// `create_flow_template` passes `closing_reasons` after the parent's `edges`.
/// The signature keeps its own order.
#[test]
fn a_flattened_body_passes_a_restated_property_where_its_parent_declares_it() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), BODIES);
    let payments = read(&out, "src/fern/payments/client.py");
    assert_has(
        &payments,
        "        client.payments.capture(\n            invoice_id=\"INVOICE-123\",\n            note_to_payer=\"Thanks\",\n            amount=\"10.99\",\n            final_capture=True,\n        )\n",
    );
    assert_has(
        &payments,
        "        amount: typing.Optional[str] = OMIT,\n        invoice_id: typing.Optional[str] = OMIT,\n",
    );
    assert_call_binds(&payments, "capture");
    let flows = read(&out, "src/fern/flows/client.py");
    assert_has(
        &flows,
        "            edges=[\"e1\"],\n            closing_reasons=[\n                CreateFlowClosingReasonsItem(\n",
    );
    assert_call_binds(&flows, "create_flow");
}

/// An optional union field the example names keeps the member its tag selects
/// though it passes nothing: epilot's `trigger: {type: manual, entity_schema:
/// contact}` is the certified pair's `trigger=Trigger_Manual()`, in the
/// docstring and the reference alike.
#[test]
fn an_optional_union_field_keeps_the_member_its_example_names() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), BODIES);
    let flows = read(&out, "src/fern/flows/client.py");
    assert_has(
        &flows,
        "            name=\"Onboarding\",\n            trigger=Trigger_Manual(),\n",
    );
    assert_has(
        &flows,
        "        from fern import CreateFlowClosingReasonsItem, FernApi, Trigger_Manual\n",
    );
    assert_call_binds(&flows, "create_flow");
    assert_has(
        &read(&out, "reference.md"),
        "    trigger=Trigger_Manual(),\n",
    );
}

/// A union member flattened from a component extending a base passes the
/// base's fields first: echopoint's `FlowNode_Request(id=…, display_name=…,
/// data=…)`, though the member model declares `data` first.
#[test]
fn a_union_member_extending_a_base_passes_the_bases_fields_first() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MEMBERS);
    let member = "FlowNode_Request(\n{indent}    id=\"node-1\",\n{indent}    display_name=\"My Node\",\n{indent}    data=\"GET /users\",\n{indent})";
    assert_has(
        &read(&out, "src/fern/flows/client.py"),
        &member.replace("{indent}", "                "),
    );
    assert_has(
        &read(&out, "reference.md"),
        &member.replace("{indent}", "        "),
    );
    assert_has(
        &read(&out, "src/fern/types/flow_node.py"),
        "    type: typing.Literal[\"request\"] = \"request\"\n    data: str\n",
    );
}

/// nginx's optional `desiredState` holds a single-member credential union the
/// declared example names, and the certified pair keeps both, the member
/// passing nothing: `desired_state=…DesiredState(credential=…_ApiKey(),)`.
#[test]
fn a_single_member_union_the_example_names_keeps_its_optional_parent() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MEMBERS);
    let clients = read(&out, "src/fern/clients/client.py");
    assert_has(
        &clients,
        "            desired_state=IdentityClientDesiredState(\n                credential=IdentityClientCredential_ApiKey(),\n            ),\n",
    );
    assert_call_binds(&clients, "put_client");
}

/// A multipart body reused from `components.requestBodies` lends its example
/// no optional part: uploadcare's `multipartUploadStartParameters` example
/// gives `UPLOADCARE_STORE: auto`, and the certified pair's call passes no
/// store, nor imports its enum.
#[test]
fn a_reused_form_body_lends_its_example_no_optional_part() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), MEMBERS);
    let uploads = read(&out, "src/fern/uploads/client.py");
    assert_has(
        &uploads,
        "        client.uploads.start_upload(\n            filename=\"movie.mp4\",\n        )\n",
    );
    assert_lacks(&uploads, "store=StoreType");
    assert_has(
        &uploads,
        "        store: typing.Optional[StoreType] = OMIT,\n",
    );
    for doc in ["README.md", "reference.md"] {
        assert_lacks(&read(&out, doc), "store=StoreType");
    }
}

sdk_env_full_schema!("gap_ledger_example_order.rs";
    a_flattened_body_passes_a_restated_property_where_its_parent_declares_it,
    an_optional_union_field_keeps_the_member_its_example_names,
    a_union_member_extending_a_base_passes_the_bases_fields_first,
    a_single_member_union_the_example_names_keeps_its_optional_parent,
    a_reused_form_body_lends_its_example_no_optional_part,
);
