//! The `request-call-details` group of output differences the Fern screen of the
//! downloaded specs found (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): what
//! surrounds a request body — its content type, its form parts, the names its
//! fields and the path share, and the values its worked call passes. Each cause is
//! driven through the compiled binary over one document written for these shapes,
//! in both enum modes, asserting the rule Fern's stored trees show. Every test
//! names the causes it holds; the group's other causes are held by the goldens its
//! nine specs register (`e2e.rs`), whose tests name them.

use std::path::Path;

use super::{crozier, repo_root};

/// Generate the document in both enum modes and hand each package root to `check`.
fn in_both_modes(check: impl Fn(&Path)) {
    of_in_both_modes("spec_pool_request_details.yml", check);
}

/// The same for `document`, a file beside this one.
fn of_in_both_modes(document: &str, check: impl Fn(&Path)) {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = dir.path().join(mode);
        crozier()
            .args(["generate", "python", "--spec"])
            .arg(
                repo_root()
                    .join("crates/crozier-e2e/tests/e2e")
                    .join(document),
            )
            .arg("--output")
            .arg(&out)
            .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
            .assert()
            .success();
        check(&out.join("src/fern"));
    }
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// The sync and async `method` of a module, its whitespace collapsed and the
/// spaces and trailing comma inside its brackets dropped, so a wrapped call reads
/// as one line.
#[track_caller]
fn methods(root: &Path, rel: &str, method: &str) -> [String; 2] {
    let module = read(root, rel);
    let mut found = module
        .split("\n    def ")
        .flat_map(|part| part.split("\n    async def "))
        .filter(|part| part.starts_with(&format!("{method}(")))
        .map(|part| {
            let line = part.split_whitespace().collect::<Vec<_>>().join(" ");
            ["(", "[", "{"]
                .iter()
                .fold(line, |line, open| line.replace(&format!("{open} "), open))
                .replace(", )", ")")
                .replace(", }", "}")
                .replace(", ]", "]")
                .replace(" )", ")")
        });
    let pair = [found.next(), found.next()];
    pair.map(|part| part.unwrap_or_else(|| panic!("{rel}: `{method}` is not there twice")))
}

/// Assert that the raw sync and async `method` each hold `fragment`.
#[track_caller]
fn sends(root: &Path, method: &str, fragment: &str) {
    for body in methods(root, "raw_client.py", method) {
        assert!(body.contains(fragment), "no `{fragment}` in:\n{body}");
    }
}

/// Assert that neither raw `method` sends a content type of its own.
#[track_caller]
fn sends_no_content_type(root: &Path, method: &str) {
    for body in methods(root, "raw_client.py", method) {
        assert!(!body.contains("content-type"), "a header in:\n{body}");
    }
}

const JSON_HEADER: &str = "\"content-type\": \"application/json\"";

/// Assert that the worked call of the sync and async `method` is
/// `client.{method}({arguments})`.
#[track_caller]
fn works(root: &Path, method: &str, arguments: &str) {
    let call = format!("client.{method}({arguments})");
    for body in methods(root, "client.py", method) {
        assert!(body.contains(&call), "no `{call}` in:\n{body}");
    }
}

/// Cause `optional-array-query-item-example`: an optional array whose inline item
/// is exampled is shown, with the array's own example; one exampled only as a
/// whole stays out.
#[test]
fn an_optional_array_query_with_an_exampled_item_shows_its_own_array() {
    in_both_modes(|root| works(root, "list_groups", "group_ids=[\"admins\", \"editors\"]"));
}

/// Causes `constant-header-keeps-content-type` (an inline union body) and
/// `constant-header-counts-for-reference-body` (a `$ref` to a union): a header sent
/// as a constant is still a parameter, so the body states its content type.
#[test]
fn a_constant_header_counts_as_a_parameter_beside_a_body() {
    in_both_modes(|root| {
        for (method, constant) in [
            ("create_user", "\"Accept-Language\": \"en-GB\""),
            ("create_label", "\"X-Label-Format\": \"pdf\""),
        ] {
            sends(
                root,
                method,
                &format!("headers={{{JSON_HEADER}, {constant}}}"),
            );
        }
    });
}

/// Cause `multipart-list-of-unknown-part-json-dumps`: a part whose encoding is no
/// JSON type carries a list of unknown items as JSON text, and a list of typed ones
/// as it is.
#[test]
fn an_encoded_list_of_unknown_items_is_json_text() {
    in_both_modes(|root| {
        for part in [
            "\"uploads\": (None, json.dumps(jsonable_encoder(uploads)), \"application/octet-stream\")",
            "\"offsets\": (None, jsonable_encoder(offsets), \"application/octet-stream\")",
        ] {
            sends(root, "upload_sensor_data", part);
        }
        assert!(read(root, "raw_client.py").contains("\nimport json\n"));
    });
}

/// Cause `followed-bare-required-member-in-body`, a known Fern bug crozier matches
/// (`docs/matching.md`): a member that is only `required`, ahead of the member
/// declaring the property, requires nothing of the body's arguments.
#[test]
fn a_followed_bare_required_member_requires_nothing_in_a_body() {
    in_both_modes(|root| {
        sends(
            root,
            "put_exchange",
            "comment: typing.Optional[str] = OMIT, approved: typing.Optional[bool] = OMIT",
        );
    });
}

/// Causes `union-body-with-allof-ref-is-no-alias` and
/// `single-member-union-body-is-alias`: a titled `allOf` of one reference beside a
/// `oneOf` is a type of its own, whose body states its content type; a titled
/// `oneOf` of one reference is that reference, whose body does not.
#[test]
fn a_union_body_is_an_alias_only_as_one_reference() {
    in_both_modes(|root| {
        sends(root, "calculate_rates", JSON_HEADER);
        sends(root, "find_points", "radius: typing.Optional[int] = OMIT");
        sends_no_content_type(root, "find_points");
    });
}

/// Cause `body-schema-nested-in-another-body-is-shared`: a component another
/// operation's body lists is not inlined, so its `node` leaves the path argument to
/// take the underscore; `reference.md` keeps the parameter's own name.
#[test]
fn a_component_inside_another_body_does_not_claim_a_path_name() {
    in_both_modes(|root| {
        sends(
            root,
            "create_resource",
            "node_: str, *, node: typing.Optional[str] = OMIT",
        );
        sends(
            root,
            "create_resource",
            "resources/{encode_path_param(node_)}",
        );
        works(root, "create_resource", "node_=\"node\"");
        assert!(read(root, "../../reference.md").contains("**node:** `str`"));
    });
}

/// Cause `response-union-of-one-inline-object`: the object is the response itself,
/// and its property's enum is named after it.
#[test]
fn a_response_union_of_one_inline_object_is_that_object() {
    in_both_modes(|root| {
        sends(root, "get_promotion", "HttpResponse[GetPromotionResponse]");
        let response = read(root, "types/get_promotion_response.py");
        assert!(response.contains("class GetPromotionResponse(UniversalBaseModel):"));
        assert!(response.contains("event: typing.Optional[GetPromotionResponseEvent] = None"));
    });
}

/// Cause `null-in-object-example`: a `null` member of the example a field's component
/// declares is left out, and the others still work the call.
#[test]
fn a_null_member_leaves_the_rest_of_an_example() {
    in_both_modes(|root| {
        works(
            root,
            "create_person",
            "emails=Emails(primary=\"ada@example.com\")",
        );
    });
}

/// Cause `fallback-path-schema-example-ignored`: a call Fern works from no declared
/// example passes the path parameter's name, not its schema's example, which the
/// sibling call passes.
#[test]
fn a_fallback_call_reads_no_schema_level_path_example() {
    in_both_modes(|root| {
        works(
            root,
            "put_value",
            "workspace_id=\"workspace_id\", value={\"key\": \"value\"}",
        );
        works(root, "get_value", "workspace_id=\"64a687e2\"");
    });
}

/// Cause `multipart-list-of-binary-component`, a known Fern bug crozier matches
/// (`docs/matching.md`): a list component of a binary component goes into the form
/// data, one entry per item, and not into the files.
#[test]
fn a_multipart_list_of_a_binary_component_is_repeated() {
    in_both_modes(|root| {
        sends(
            root,
            "save_files",
            "data={\"files\": jsonable_encoder(files) if files is not OMIT else OMIT}, files={}",
        );
    });
}

/// Cause `vendor-json-composed-body-example-order`: a composed body lists its
/// parents' fields first in its worked call under a vendor JSON type too.
#[test]
fn a_vendor_json_composed_body_lists_its_parents_first() {
    in_both_modes(|root| {
        sends(root, "create_outcome", "\"application/fhir+json\"");
        works(
            root,
            "create_outcome",
            "resource_type=\"resource_type\", issue=\"issue\"",
        );
    });
}

/// Cause `urlencoded-binary-field-bytes`: only a multipart body has file parts.
#[test]
fn a_binary_urlencoded_field_is_bytes() {
    in_both_modes(|root| {
        sends(root, "upload_logo", "logo: bytes,");
        sends(root, "upload_logo", "data={\"logo\": logo}");
    });
}

/// Cause `tagged-webhook-payload-package`: a webhook's payload and the types under
/// it stand in its tag's package, and an untagged one's in the root's.
#[test]
fn a_tagged_webhook_places_its_payload_with_its_tag() {
    in_both_modes(|root| {
        for module in [
            "post_theme_changed_payload",
            "post_theme_changed_payload_state",
        ] {
            assert!(root.join(format!("themes/types/{module}.py")).exists());
            assert!(!root.join(format!("types/{module}.py")).exists());
        }
        assert!(root.join("types/post_theme_untagged_payload.py").exists());
    });
}

/// Cause `form-field-query-name-collision`: the form's argument takes the request's
/// name and keeps its own on the wire.
#[test]
fn a_form_field_named_as_a_query_parameter_takes_the_request_prefix() {
    in_both_modes(|root| {
        sends(
            root,
            "report_error",
            "email: typing.Optional[str] = None, report_error_request_email: typing.Optional[str] = OMIT",
        );
        sends(
            root,
            "report_error",
            "params={\"email\": email}, data={\"email\": report_error_request_email, \"comments\": comments}",
        );
    });
}

/// Cause `array-body-example-item-not-array`: an example item that is no array,
/// where its component is one, is worked from the component's own example; one that
/// is an array stays.
#[test]
fn an_array_item_that_is_no_array_takes_its_components_example() {
    in_both_modes(|root| {
        works(
            root,
            "subscribe_to_box",
            "request=[[48.5, 9.25], [1.5, 2.5]]",
        );
    });
}

/// Cause `allof-wrapped-body-content-type`: a body wrapping one reference inline
/// states its content type; the same component by reference does not.
#[test]
fn an_inline_wrapper_of_one_reference_sends_the_content_type() {
    in_both_modes(|root| {
        sends(
            root,
            "create_database",
            "json={\"title\": title}, headers={",
        );
        sends(root, "create_database", JSON_HEADER);
        sends_no_content_type(root, "put_database");
    });
}

/// Cause `octet-stream-array-of-files`: a media type on the array does not make its
/// files one `bytes`.
#[test]
fn an_octet_stream_array_of_files_is_a_list_of_files() {
    in_both_modes(|root| {
        sends(root, "upload_certificates", "file: typing.List[core.File]");
        sends(root, "upload_certificates", "files={\"file\": file}");
    });
}

/// Cause `body-shape-read-from-non-json-media`: a body offering text ahead of its
/// JSON reference is that reference, sent as the operation offering it alone sends
/// it.
#[test]
fn a_body_shape_is_read_from_its_json_media() {
    in_both_modes(|root| {
        for method in ["delete_subscribers", "block_subscribers"] {
            sends(root, method, "json={\"query\": query}");
            sends_no_content_type(root, method);
        }
    });
}

const ECHOED_STREAMS: &str = "spec_pool_echoed_streams.yml";

/// Cause `stream-condition-echo-content-type`: a body its own response echoes is
/// sent with the condition beside it, so both halves of a `stream-condition`
/// operation name its content type whatever secures them.
#[test]
fn a_stream_condition_echo_sends_its_content_type_under_every_security() {
    of_in_both_modes(ECHOED_STREAMS, |root| {
        for security in ["open", "bearer", "oauth", "either"] {
            for (method, streams) in [
                (format!("conditional_{security}"), "False"),
                (format!("conditional_{security}_stream"), "True"),
            ] {
                sends(root, &method, &format!("\"stream\": {streams}"));
                sends(root, &method, JSON_HEADER);
            }
        }
    });
}

/// Cause `streamed-echo-model-dropped`: what a stream yields is a use of its
/// component, which stays a public type, and so its body leaves the content type
/// to httpx whatever secures it.
#[test]
fn a_streamed_echo_keeps_its_model() {
    of_in_both_modes(ECHOED_STREAMS, |root| {
        for security in ["open", "bearer", "oauth", "either"] {
            let module = read(root, &format!("types/streamed_{security}.py"));
            assert!(module.contains("(UniversalBaseModel):"), "{module}");
            sends_no_content_type(root, &format!("watch_{security}"));
        }
    });
}

sdk_env_full_schema!("spec_pool_request_details.rs";
    a_stream_condition_echo_sends_its_content_type_under_every_security,
    // A typed list under a non-JSON encoding is passed to httpx as it is, which
    // cannot send it. Certified pair: Fern matches.
    a_constant_header_counts_as_a_parameter_beside_a_body [
        "upload_sensor_data": "'list' object has no attribute 'read'",
    ],
    ;
    "it generates the one document the twin above validates whole":
    an_optional_array_query_with_an_exampled_item_shows_its_own_array,
    an_encoded_list_of_unknown_items_is_json_text,
    a_followed_bare_required_member_requires_nothing_in_a_body,
    a_union_body_is_an_alias_only_as_one_reference,
    a_component_inside_another_body_does_not_claim_a_path_name,
    a_response_union_of_one_inline_object_is_that_object,
    a_null_member_leaves_the_rest_of_an_example,
    a_fallback_call_reads_no_schema_level_path_example,
    a_multipart_list_of_a_binary_component_is_repeated,
    a_vendor_json_composed_body_lists_its_parents_first,
    a_binary_urlencoded_field_is_bytes,
    a_tagged_webhook_places_its_payload_with_its_tag,
    a_form_field_named_as_a_query_parameter_takes_the_request_prefix,
    an_array_item_that_is_no_array_takes_its_components_example,
    an_inline_wrapper_of_one_reference_sends_the_content_type,
    an_octet_stream_array_of_files_is_a_list_of_files,
    a_body_shape_is_read_from_its_json_media,
    a_streamed_echo_keeps_its_model,
);
