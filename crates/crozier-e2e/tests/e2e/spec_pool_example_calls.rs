//! The `example-calls` group of output differences the Fern screen of the
//! downloaded specs found (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): the worked
//! example calls of client docstrings and `reference.md`. Each cause is driven
//! through the compiled binary over a small document written for its shape, in both
//! enum modes, asserting the call the stored Fern tree of the downloaded spec shows.
//! Every test names the causes it holds; five of them also have a golden, named
//! beside its corpus row.

use std::path::Path;

use super::crozier;

/// Generate `calls.yml` in both enum modes and hand each output root to `check`.
fn in_both_modes(check: impl Fn(&Path)) {
    let spec = super::repo_root().join("tests/support/spec_pool_example_calls/calls.yml");
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = dir.path().join(format!("out-{mode}"));
        crozier()
            .current_dir(dir.path())
            .args(["generate", "python", "--spec"])
            .arg(&spec)
            .arg("--output")
            .arg(&out)
            .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
            .assert()
            .success();
        check(&out);
    }
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// Assert the synchronous docstring of `tag`'s client and `reference.md` hold their
/// worked calls: `docstring` is written at the docstring's indentation, `reference`
/// at the margin.
#[track_caller]
fn assert_calls(root: &Path, tag: &str, docstring: &str, reference: &str) {
    let client = read(root, &format!("src/fern/{tag}/client.py"));
    let indented: String = docstring
        .lines()
        .map(|line| format!("        {line}\n"))
        .collect();
    assert!(
        client.contains(&indented),
        "missing docstring call\n{indented}\nin\n{client}"
    );
    let markdown = read(root, "reference.md");
    assert!(
        markdown.contains(reference),
        "missing reference call\n{reference}\nin\n{markdown}"
    );
}

/// Causes `fallback-nested-required-nullable-none` and
/// `fallback-required-nullable-body-none`: where a required property without a type
/// leaves the importer no example, a required nullable property is `None`, in a nested
/// model, in a union's variant and at the top of the body.
#[test]
fn a_fallback_call_passes_none_for_a_required_nullable_property() {
    in_both_modes(|out| {
        assert_calls(
            out,
            "assertions",
            "    attestation=Attestation(\n        id=None,\n        raw_id={\"key\": \"value\"},\n        kind=None,\n    ),\n    proof=Proof_Code(\n        code=None,\n    ),",
            "    attestation=Attestation(\n        id=None,\n        raw_id={\"key\": \"value\"},\n        kind=None,\n    ),\n    proof=Proof_Code(\n        code=None,\n    ),\n",
        );
        assert_calls(
            out,
            "health",
            "client.health.set_health(\n    name=\"name\",\n    endpoint=None,\n",
            "client.health.set_health(\n    name=\"name\",\n    endpoint=None,\n",
        );
    });
}

/// Causes `fallback-header-name-without-body` and
/// `object-query-fallback-ignores-query-example`: beside a required object query
/// parameter, a header is worked by its camel-case name, a required query parameter by
/// its own name rather than its example, and an optional parameter or header is left out.
#[test]
fn a_required_object_query_leaves_its_siblings_their_names() {
    in_both_modes(|out| {
        assert_calls(
            out,
            "metrics",
            "    trace_id=\"traceId\",\n    window=GetMetricsRequestWindow(\n        start=\"start\",\n    ),\n    series=\"series\",\n)",
            "    series=\"series\",\n    trace_id=\"traceId\",\n)\n",
        );
    });
}

/// Causes `binary-response-file-upload-has-no-example` and
/// `octet-stream-part-text-response-no-example`: a multipart upload answering a file or
/// text has no worked call, whatever its parts; one answering JSON keeps its call.
#[test]
fn an_upload_answering_a_file_or_text_has_no_worked_call() {
    in_both_modes(|out| {
        let reference = read(out, "reference.md");
        let files = read(out, "src/fern/files/client.py");
        let audio = read(out, "src/fern/audio/client.py");
        for (client, call) in [
            (&files, "client.files.convert_file"),
            (&files, "client.files.convert_optional_file"),
            (&audio, "client.audio.send_octets"),
            (&audio, "client.audio.send_title"),
        ] {
            assert!(reference.contains(&format!("\n{call}(...)\n")), "{call}");
            assert!(!client.contains(&format!("{call}(")), "{client}");
        }
        for (client, call) in [
            (&files, "client.files.preview_file"),
            (&audio, "client.audio.describe_octets"),
        ] {
            assert!(reference.contains(&format!("\n{call}(\n")), "{call}");
            assert!(client.contains(&format!("{call}(\n")), "{client}");
        }
    });
}

/// Causes `reference-named-example-absent-required-field` and
/// `reference-named-example-absent-required-nullable`: `reference.md` fills a required
/// property the named request example leaves out from the property's own example, or
/// with `None` where it is nullable, as the docstring does.
#[test]
fn a_named_example_is_completed_from_the_schema_in_the_reference_too() {
    in_both_modes(|out| {
        let call = "client.sensors.update_sensor(\n    name=\"power\",\n    unit=\"EUR/kWh\",\n    resolution=14,\n    owner=None,\n)";
        assert_calls(out, "sensors", call, call);
    });
}

/// Cause `header-datetime-declared-example`: a date-time header passes the quoted
/// example it declares.
#[test]
fn a_date_time_header_passes_its_declared_example() {
    in_both_modes(|out| {
        assert_calls(
            out,
            "events",
            "    ce_time=datetime.datetime.fromisoformat(\n        \"2020-12-31 23:59:59+00:00\",\n    ),",
            "    ce_time=datetime.datetime.fromisoformat(\"2020-12-31T23:59:59+00:00\"),\n",
        );
    });
}

/// Cause `omitted-body-example-keeps-import`: a docstring call that leaves its optional
/// nullable body out does not import the body's class; `reference.md` passes the body and
/// imports it.
#[test]
fn a_body_left_out_of_the_call_is_not_imported() {
    in_both_modes(|out| {
        let client = read(out, "src/fern/exports/client.py");
        assert!(
            client.contains(
                "        client.exports.export_rows(\n            id=\"id\",\n        )\n"
            ),
            "{client}"
        );
        assert!(
            client.contains("        from fern import FernApi\n"),
            "{client}"
        );
        assert!(
            client.contains("        from fern import AsyncFernApi\n"),
            "{client}"
        );

        let reference = read(out, "reference.md");
        assert!(reference.contains("from fern import FernApi, ExportRequest\n"));
        assert!(reference
            .contains("    request=ExportRequest(\n        kuery=\"user.name: root\",\n    ),\n"));
    });
}

/// Cause `object-example-for-string-field`: an object given as a string property's
/// example is ignored: a required property is worked by its name, an optional one left
/// out, in the body and in a nested model.
#[test]
fn an_object_example_of_a_string_property_is_ignored() {
    in_both_modes(|out| {
        let call = "client.mappings.create_mapping(\n    source_template=\"sourceTemplate\",\n    inner=InnerMapping(\n        template=\"template\",\n    ),\n)";
        assert_calls(out, "mappings", call, call);
    });
}

/// Causes `required-nullable-enum-example-none` and `form-required-nullable-none`: a
/// required nullable enum is `None` though its property declares an example, and so is
/// a required nullable field of a form. In the docstring of the form call the `None` is
/// the `docstring-required-nullable-none` departure.
#[test]
fn a_required_nullable_enum_or_form_field_is_none() {
    in_both_modes(|out| {
        let incident = "client.incidents.create_incident(\n    title=\"title\",\n    severity=None,\n    urgency=None,\n)";
        assert_calls(out, "incidents", incident, incident);
        let feedback =
            "client.feedback.send_feedback(\n    name=None,\n    subject=\"subject\",\n)";
        assert_calls(out, "feedback", feedback, feedback);
    });
}

/// Cause `fallback-renamed-path-parameter-example`: a path parameter renamed for a body
/// property of its name is worked by the new name where the operation answers text, and
/// by the declared one where it answers JSON.
#[test]
fn a_renamed_path_parameter_is_worked_by_its_new_name_in_the_fallback() {
    in_both_modes(|out| {
        let update = "client.variables.update_variable(\n    path_path_param=\"pathPathParam\",\n    value=\"value\",\n)";
        assert_calls(out, "variables", update, update);
        let replace = "client.variables.replace_variable(\n    path_path_param=\"path\",\n    value=\"value\",\n)";
        assert_calls(out, "variables", replace, replace);
    });
}

/// Cause `number-example-for-untyped-const-string`: a number or boolean a body's
/// example gives a property typed as a string is not passed, whether the media type or
/// the schema declares the example.
#[test]
fn a_number_given_a_string_property_is_not_passed() {
    in_both_modes(|out| {
        let layout =
            "client.layouts.create_layout(\n    version=\"version\",\n    model=\"m2\",\n)";
        assert_calls(out, "layouts", layout, layout);
        let login = "client.layouts.login(\n    login=\"admin\",\n    password=\"password\",\n    remember=\"remember\",\n)";
        assert_calls(out, "layouts", login, login);
    });
}

/// Cause `timestamp-lookalike-string-example-dropped`: an unquoted example that only
/// starts like a YAML timestamp is a string and is passed; a whole timestamp is not.
#[test]
fn an_example_that_only_starts_like_a_timestamp_is_passed() {
    in_both_modes(|out| {
        let call =
            "client.labels.get_labels(\n    before=\"1970-01-01T00:00:00+00:00 or an integer\",\n)";
        assert_calls(out, "labels", call, call);
    });
}

/// Cause `empty-list-in-component-example`: `[]` in a component's own example gives a
/// nested model's list no value, so the list is worked by its placeholder.
#[test]
fn an_empty_list_in_a_components_example_gives_no_value() {
    in_both_modes(|out| {
        assert_calls(
            out,
            "routes",
            "            backends=[\"10.0.0.12:5432\"],\n            deny_cidrs=[\"deny_cidrs\"],\n",
            "            deny_cidrs=[\n                \"deny_cidrs\"\n            ],\n",
        );
    });
}

/// Causes `number-example-for-string-array-item` and
/// `array-example-for-scalar-array-item`: a number given a string item (`0xdd`, which
/// YAML reads as 221), and a list or a string given an integer item, are ignored: a
/// required list is worked by its name, an optional one left out.
#[test]
fn an_item_example_of_another_kind_is_ignored() {
    in_both_modes(|out| {
        assert_calls(
            out,
            "activities",
            "client.activities.list_activities(\n    user=[\"user\"],\n)",
            "client.activities.list_activities(\n    user=[\n        \"user\"\n    ],\n)\n",
        );
    });
}

/// Cause `parent-after-inline-member-leads-docstring-example`: where an `allOf` writes
/// its own member first and a flattened parent after it, the docstring passes the
/// parent's `name` before the model's own `id`; `reference.md` keeps the class's order.
#[test]
fn a_parent_written_after_the_inline_member_leads_the_docstring_call() {
    in_both_modes(|out| {
        assert_calls(
            out,
            "documents",
            "            name=\"Example Entry\",\n            id=\"id\",\n",
            "            id=\"id\",\n            name=\"Example Entry\",\n",
        );
    });
}

/// Cause `inherited-ref-read-only-example-argument`: a property an extended component
/// requires, whose `$ref` names a `readOnly` schema, is left out of the worked call; one
/// it requires beside it is passed.
#[test]
fn an_inherited_read_only_reference_is_left_out_of_the_call() {
    in_both_modes(|out| {
        let call = "        Credential(\n            label=\"label\",\n            data=\"data\",\n        )";
        assert_calls(out, "credentials", call, call);
    });
}

/// Cause `multipart-mixed-body-and-response`: a `multipart/mixed` batch whose answer is
/// one too has no worked call, and the reference calls it bare. The same batch answering
/// JSON or nothing keeps its call, though its example is the batch's own text, and so does
/// one whose operation declares code samples, in either spelling.
#[test]
fn a_batch_has_a_worked_call_unless_its_answer_streams() {
    in_both_modes(|out| {
        let client = read(out, "src/fern/batch/client.py");
        let reference = read(out, "reference.md");
        for (method, worked) in [
            ("send_batch", false),
            ("send_sampled_batch", true),
            ("send_dash_sampled_batch", true),
            ("send_receipted_batch", true),
            ("send_unanswered_batch", true),
        ] {
            let call = format!("client.batch.{method}()\n");
            assert_eq!(client.contains(&call), worked, "{method} in\n{client}");
            assert!(
                reference.contains(&format!("\n{call}")),
                "missing {call} in\n{reference}"
            );
        }
    });
}

/// Cause `inheritance-union-self-aliased-variant`: a variant whose component is only the
/// union itself is passed over, and the call builds the next one.
#[test]
fn a_variant_that_is_its_own_union_is_not_the_worked_one() {
    in_both_modes(|out| {
        let call = "    request=Fragment_FormFragment(),\n";
        assert_calls(out, "fragment", call, call);
    });
}

sdk_env_full_schema!("spec_pool_example_calls.rs";
    // The pair writes each rejected value too: it types the numeric `const` `str`, and
    // sends a date-time header as `str()` spells it, with a space. It works a batch whose
    // schema is a string with no argument and sends an empty form (the known Fern bug of
    // `multipart-mixed-body-and-response`), and the reference calls the one it does not work
    // with no client built, as `fbb9c3dc4e8a`'s stored tree does.
    a_fallback_call_passes_none_for_a_required_nullable_property [
        "POST /layouts": "1 was expected",
        "POST /events": "is not a 'date-time'",
        "POST /batch/sampled": "{} is not of type 'string'",
        "POST /batch/dash-sampled": "{} is not of type 'string'",
        "POST /batch/receipts": "{} is not of type 'string'",
        "POST /batch/unanswered": "{} is not of type 'string'",
        "client.batch.send_batch(": "NameError: name 'client' is not defined",
    ],
    ;
    "it generates the one document the twin above validates whole":
    a_required_object_query_leaves_its_siblings_their_names,
    an_upload_answering_a_file_or_text_has_no_worked_call,
    a_named_example_is_completed_from_the_schema_in_the_reference_too,
    a_date_time_header_passes_its_declared_example,
    a_body_left_out_of_the_call_is_not_imported,
    an_object_example_of_a_string_property_is_ignored,
    a_required_nullable_enum_or_form_field_is_none,
    a_renamed_path_parameter_is_worked_by_its_new_name_in_the_fallback,
    a_number_given_a_string_property_is_not_passed,
    an_example_that_only_starts_like_a_timestamp_is_passed,
    an_empty_list_in_a_components_example_gives_no_value,
    an_item_example_of_another_kind_is_ignored,
    a_parent_written_after_the_inline_member_leads_the_docstring_call,
    an_inherited_read_only_reference_is_left_out_of_the_call,
    a_batch_has_a_worked_call_unless_its_answer_streams,
    a_variant_that_is_its_own_union_is_not_the_worked_one;
);
