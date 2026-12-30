//! Unions and enums in query parameters, error bodies, response items and event
//! streams, over one small document written for the causes the downloaded-spec
//! screen measured at the certified pair (Fern CLI 5.216.0 / fern-python-sdk
//! 5.42.0), most on specifications no golden registers. Each cause is named
//! where it is asserted, and where the document writes its shape; the causes'
//! measurements are in `docs/byte-match-ledger-measurements/causes.tsv`.

use std::path::{Path, PathBuf};

use super::crozier;

const ORCHARD: &str = include_str!("parameter_and_error_unions.yml");

/// An `X-Key` client whose operation takes an `Authorization` header parameter;
/// a second security scheme takes the place of `SECOND_SCHEME`. Its other
/// operation takes neither header, so neither becomes a client setting.
const KEYED: &str = r#"openapi: 3.0.3
info: { title: Orchard Keys, version: 1.0.0 }
paths:
  /keys:
    get:
      operationId: listKeys
      tags: [keys]
      parameters:
        - { name: Authorization, in: header, required: false, schema: { type: string } }
        - { name: X-Trace, in: header, required: false, schema: { type: string } }
      responses:
        '200': { description: OK, content: { application/json: { schema: { type: string } } } }
    delete:
      operationId: clearKeys
      tags: [keys]
      responses:
        '204': { description: Cleared }
components:
  securitySchemes:
    Key: { type: apiKey, in: header, name: X-Key }
SECOND_SCHEME
"#;

fn generate(dir: &Path, spec: &str, mode: &str) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec).expect("write spec");
    let out = dir.join(format!("out-{mode}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
    out.join("src/fern")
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

// llmlint: ignore-block[expensive_tests_stay_behind_their_own_edge] Each of these journeys generates one small SDK per enum mode through the binary, on the crozier-e2e edge every other golden comparison shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
#[test]
fn query_parameters_copy_the_components_they_annotate() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let sdk = generate(dir.path(), ORCHARD, mode);
        let raw = read(&sdk, "labels/raw_client.py");
        // query-array-item-annotated-ref: an object is copied under the
        // parameter's name, with the annotation's XML name, and converted; a
        // string component is `str`, sent as it is.
        assert_has(
            &raw,
            "typing.Union[ListLabelsRequestTagsItem, typing.Sequence[ListLabelsRequestTagsItem]]",
        );
        assert_has(&raw, "\"Tags\": convert_and_respect_annotation_metadata(");
        assert_has(
            &raw,
            "tag_keys: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,",
        );
        assert_has(&raw, "\"TagKeys\": tag_keys,");
        let item = read(&sdk, "labels/types/list_labels_request_tags_item.py");
        assert_has(
            &item,
            "class ListLabelsRequestTagsItem(UniversalBaseModel):",
        );
        assert_has(&item, "typing.Optional[ListLabelsRequestTagsItemShade]");
        assert_has(&item, "\"Tag\"");
        // parameter-annotated-ref-enum-copy
        assert_has(
            &raw,
            "direction: typing.Optional[ListLabelsRequestDirection] = None,",
        );
        assert_has(
            &read(&sdk, "labels/types/list_labels_request_direction.py"),
            "Descending",
        );
        assert_has(
            &read(&sdk, "__init__.py"),
            "\"ListLabelsRequestDirection\": \".labels\",",
        );
    }
}

#[test]
fn error_bodies_take_the_types_their_schemas_write() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let sdk = generate(dir.path(), ORCHARD, mode);
        // inline-string-enum-error-body
        assert_has(
            &read(&sdk, "errors/service_unavailable_error.py"),
            "body: ServiceUnavailableErrorBody, headers:",
        );
        assert_has(
            &read(&sdk, "types/service_unavailable_error_body.py"),
            "Dormant",
        );
        // binary-error-body-is-text
        assert_has(
            &read(&sdk, "errors/bad_gateway_error.py"),
            "body: str, headers:",
        );
        assert_lacks(&read(&sdk, "labels/raw_client.py"), "bytes");
        // error-body-copied-parent-enum-declared-twice: once in each of the
        // package's three listings.
        for init in ["__init__.py", "types/__init__.py"] {
            let init = read(&sdk, init);
            assert_eq!(init.matches("FaultFaultType").count(), 3, "{init}");
        }
        // superseded-error-nested-enums: the first `422`'s own enum stays, and
        // the last body decides the one both spell.
        let nested = "types/unprocessable_entity_error_body_fields";
        assert_has(&read(&sdk, &format!("{nested}_title.py")), "missing");
        let kind = read(&sdk, &format!("{nested}_kind.py"));
        assert_has(&kind, "late");
        assert_lacks(&kind, "early");
        assert_lacks(&read(&sdk, &format!("{nested}.py")), "title");
    }
}

#[test]
fn response_items_and_inline_event_unions_name_their_members() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let sdk = generate(dir.path(), ORCHARD, mode);
        // nested-response-array-union-item-alias
        assert_has(
            &read(&sdk, "harvests/types/list_skipped_response_item_item.py"),
            "ListSkippedResponseItemItem = typing.Union[str, int]",
        );
        let raw = read(&sdk, "harvests/raw_client.py");
        assert_has(
            &raw,
            "HttpResponse[typing.List[typing.List[ListSkippedResponseItemItem]]]",
        );
        // A nullable inner array is optional where docu-goapiserver's golden
        // puts it: on the outer list's element.
        assert_has(
            &raw,
            "HttpResponse[typing.List[typing.Optional[typing.List[ListHeldResponseItemItem]]]]",
        );
        // inline-event-union-stream-dispatch: each event name selects its
        // member's model, in the sync and the async client.
        for (event, model) in [
            ("picked", "WatchHarvestsResponsePicked"),
            ("spoiled", "WatchHarvestsResponseSpoiled"),
        ] {
            assert_eq!(
                raw.matches(&format!("if _sse.event == \"{event}\":"))
                    .count(),
                2,
                "{raw}"
            );
            assert_eq!(raw.matches(&format!("type_={model},")).count(), 2, "{raw}");
        }
        assert_has(&raw, "object_={\"data\": json.loads(_sse.data)},");
        // A member with a third property leaves its stream the ordinary parse.
        assert_lacks(&raw, "_sse.event == \"opened\"");
        assert_eq!(raw.matches("parse_sse_obj(").count(), 2, "{raw}");
        assert_has(&raw, "type_=WatchLogResponse,");
    }
}

#[test]
fn enums_and_nulls_beside_other_shapes_lower_to_the_shape_fern_reads() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let sdk = generate(dir.path(), ORCHARD, mode);
        // array-item-with-null-property-is-unknown
        assert_has(
            &read(&sdk, "types/patch.py"),
            "Patch = typing.List[typing.Any]",
        );
        assert!(!sdk.join("types/patch_item.py").exists());
        assert_has(&read(&sdk, "labels/raw_client.py"), "json=request,");
        // multi-type-list-drops-enum
        assert_has(
            &read(&sdk, "types/rule_kind.py"),
            "RuleKind = typing.Union[str, typing.Dict[str, typing.Any]]",
        );
        // untyped-numeric-enum-beside-alternatives-is-string
        assert_has(
            &read(&sdk, "types/rule.py"),
            "level: typing.Optional[str] = None",
        );
        assert!(!sdk.join("types/rule_level.py").exists());
    }
}

/// oauth2-scheme-owns-authorization-header, beside the scheme that leaves it.
#[test]
fn a_later_oauth2_scheme_takes_the_authorization_header_parameter() {
    let dir = tempfile::tempdir().expect("tempdir");
    let oauth2 =
        "    Login: { type: oauth2, flows: { password: { tokenUrl: /token, scopes: {} } } }";
    for (scheme, kept) in [(oauth2, false), ("", true)] {
        let sdk = generate(
            dir.path(),
            &KEYED.replace("SECOND_SCHEME", scheme),
            "python-enums",
        );
        let client = read(&sdk, "keys/client.py");
        assert_has(&client, "trace: typing.Optional[str] = None");
        assert_eq!(
            client.contains("authorization: typing.Optional[str] = None"),
            kept,
            "{client}"
        );
    }
}

sdk_env_full_schema!("parameter_and_error_unions.rs";
    query_parameters_copy_the_components_they_annotate,
    error_bodies_take_the_types_their_schemas_write,
    response_items_and_inline_event_unions_name_their_members,
    enums_and_nulls_beside_other_shapes_lower_to_the_shape_fern_reads,
    a_later_oauth2_scheme_takes_the_authorization_header_parameter,
);
// llmlint: ignore-end[expensive_tests_stay_behind_their_own_edge]
