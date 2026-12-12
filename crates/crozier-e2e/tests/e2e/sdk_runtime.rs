//! The SDK runtime defects the certified pair (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) ships and crozier corrects as catalogued
//! departures: a model field shadowing a type its annotation reads (#1080), a
//! multipart date-time part (#1082), an object-valued `simple` path parameter
//! (#1083) and a wildcard binary body offered beside JSON (#1086).
//!
//! Each compare journey generates one small document, builds the pair's side
//! as crozier's own SDK carrying exactly the lines the pair writes there, and
//! runs `crozier compare` over the two as a migrating user does: it passes
//! only because the departure explains every such line, and an unrelated
//! difference in the same file still mismatches. Each `sdk_env_*` journey
//! drives the generated client under both Pydantic majors against a real
//! local HTTP server (`sdk_runtime_wire.py`) and checks what it sent. Unix
//! only: on Windows crozier runs no reference command
//! (`compare_on_windows_runs_no_reference_command`).

#![cfg(unix)]

use assert_cmd::Command;

use super::gap_ledger_departures_c2::{assert_unrelated_difference_reported, compare, edit, Edit};
use super::naming_acceptance::PYDANTIC_MAJORS;
use super::{full_schema, probe_command, repo_root};

const WIRE: &str = "crates/crozier-e2e/tests/e2e/sdk_runtime_wire.py";

const TYPE_SHADOWING: &str = include_str!("sdk_runtime_type_shadowing.yml");
const MULTIPART_DATETIME: &str = include_str!("sdk_runtime_multipart_datetime.yml");
const OBJECT_PATH: &str = include_str!("sdk_runtime_object_path.yml");
const WILDCARD_BINARY: &str = include_str!("sdk_runtime_wildcard_binary.yml");

/// `compare` passes, naming `id` at each of `places` (`file:line`).
fn assert_departure_at(spec: &str, edits: &[Edit], id: &str, places: &[&str]) {
    let (code, said) = compare(spec, edits);
    assert_eq!(code, Some(0), "{said}");
    for place in places {
        assert!(
            said.lines()
                .any(|line| line.contains(place) && line.contains(id)),
            "{id} not applied at {place}:\n{said}"
        );
    }
}

const GAUGE: &str = "src/fern/types/gauge.py";
const READING: &str = "src/fern/types/reading.py";

/// The pair's `gauge.py` and `reading.py`: each `str` field keeps its name, so
/// the class attribute shadows the `str` its own annotation reads.
fn type_shadowing_edits() -> Vec<Edit> {
    vec![
        edit(GAUGE, "import typing_extensions\n", ""),
        edit(GAUGE, "from ..core.serialization import FieldMetadata\n", ""),
        edit(
            GAUGE,
            "    str_: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias=\"str\"), pydantic.Field(alias=\"str\")] = (\n        None\n    )\n",
            "    str: typing.Optional[str] = None\n",
        ),
        edit(
            READING,
            "    str_: typing_extensions.Annotated[\n        typing.Optional[str],\n        FieldMetadata(alias=\"str\"),\n        pydantic.Field(alias=\"str\", description=\"The reading as the analyser prints it.\"),\n    ] = None\n",
            "    str: typing.Optional[str] = pydantic.Field(default=None)\n",
        ),
    ]
}

/// #1080: the pair names a field `str` beside an annotation reading `str`,
/// which neither Pydantic major can build; crozier escapes it to `str_` with
/// its wire alias, and that is the catalogued departure.
#[test]
fn a_field_shadowing_an_annotations_type_is_escaped_as_a_catalogued_departure() {
    assert_departure_at(
        TYPE_SHADOWING,
        &type_shadowing_edits(),
        "escaped-type-shadowing-field",
        &["gauge.py:6", "gauge.py:8", "gauge.py:12", "reading.py:13"],
    );
    assert_unrelated_difference_reported(
        TYPE_SHADOWING,
        &type_shadowing_edits(),
        edit(
            READING,
            "    label: str\n",
            "    label: typing.Optional[str] = None\n",
        ),
    );
}

const ASSETS: &str = "src/fern/assets/raw_client.py";
const THUMBNAILS: &str = "src/fern/thumbnails/raw_client.py";

/// The pair's multipart clients: each date-time part is JSON-encoded, and the
/// thumbnails client, which has no other JSON part, imports `json` for it.
fn multipart_datetime_edits() -> Vec<Edit> {
    vec![
        edit(
            ASSETS,
            "\"takenAt\": jsonable_encoder(taken_at),",
            "\"takenAt\": json.dumps(jsonable_encoder(taken_at)),",
        ),
        edit(
            ASSETS,
            "\"editedAt\": jsonable_encoder(edited_at) if edited_at",
            "\"editedAt\": json.dumps(jsonable_encoder(edited_at)) if edited_at",
        ),
        edit(
            THUMBNAILS,
            "import datetime as dt\nimport typing\n",
            "import datetime as dt\nimport json\nimport typing\n",
        ),
        edit(
            THUMBNAILS,
            "\"capturedAt\": jsonable_encoder(captured_at),",
            "\"capturedAt\": json.dumps(jsonable_encoder(captured_at)),",
        ),
    ]
}

/// #1082: the pair sends a multipart date-time part as a JSON string (quoted),
/// which the part's `format: date-time` rejects; crozier sends its text, and a
/// part whose encoding declares JSON stays JSON.
#[test]
fn a_multipart_datetime_part_is_its_text_as_a_catalogued_departure() {
    assert_departure_at(
        MULTIPART_DATETIME,
        &multipart_datetime_edits(),
        "multipart-datetime-part-text",
        &[
            "assets/raw_client.py:64",
            "assets/raw_client.py:65",
            "assets/raw_client.py:136",
            "assets/raw_client.py:137",
            "thumbnails/raw_client.py:4",
            "thumbnails/raw_client.py:46",
        ],
    );
    assert_unrelated_difference_reported(
        MULTIPART_DATETIME,
        &multipart_datetime_edits(),
        edit(
            ASSETS,
            "\"stampedAt\": (None, json.dumps(jsonable_encoder(stamped_at)), \"application/json\"),",
            "\"stampedAt\": (None, jsonable_encoder(stamped_at), \"application/json\"),",
        ),
    );
}

const ENCODER: &str = "src/fern/core/jsonable_encoder.py";
const PROBES: &str = "src/fern/probes/raw_client.py";

/// The pair's encoder and probes client: `encode_path_param` takes no
/// `explode` and writes an object as its Python `str()`.
fn object_path_edits() -> Vec<Edit> {
    let encoder = include_str!("../../../../assets/core/jsonable_encoder.py");
    let start = encoder
        .find("def _simple_style_pairs(")
        .expect("the encoder writes the simple-style pairs");
    let end = encoder
        .find("def encode_path_param(obj: Any, explode: bool = False) -> str:\n")
        .expect("encode_path_param takes explode");
    vec![
        edit(ENCODER, &encoder[start..end], ""),
        edit(
            ENCODER,
            "def encode_path_param(obj: Any, explode: bool = False) -> str:\n",
            "def encode_path_param(obj: Any) -> str:\n",
        ),
        edit(
            ENCODER,
            "    pairs = _simple_style_pairs(obj, explode)\n    if pairs is not None:\n        return pairs\n",
            "",
        ),
        edit(PROBES, ", explode=True)}", ")}"),
    ]
}

/// #1083: the pair sends an object-valued `simple` path parameter as its
/// Python `str()`, percent-encoded; crozier writes its property pairs, exploded
/// as `name=value` when the parameter says `explode: true`.
#[test]
fn an_object_path_parameter_takes_its_simple_style_as_a_catalogued_departure() {
    assert_departure_at(
        OBJECT_PATH,
        &object_path_edits(),
        "object-path-parameter-simple-style",
        &[
            "core/jsonable_encoder.py:",
            "probes/raw_client.py:80",
            "probes/raw_client.py:165",
        ],
    );
    assert_unrelated_difference_reported(
        OBJECT_PATH,
        &object_path_edits(),
        edit(
            PROBES,
            "f\"probes/{encode_path_param(",
            "f\"probe/{encode_path_param(",
        ),
    );
}

const WIDGETS: &str = "src/fern/widgets/raw_client.py";

/// The pair's widgets client: the request is sent as `json=` whatever its
/// type, so raw bytes for the `*/*` alternative go out base64-encoded as JSON.
fn wildcard_binary_edits() -> Vec<Edit> {
    vec![edit(
        WIDGETS,
        "            content=request,\n            headers={\n                \"content-type\": \"*/*\",\n            },\n",
        "            json=request,\n",
    )]
}

/// #1086: the pair sends bytes meant for a `*/*` binary alternative as a JSON
/// string; crozier sends them raw under that media type.
#[test]
fn a_wildcard_binary_body_is_sent_as_raw_content_as_a_catalogued_departure() {
    assert_departure_at(
        WILDCARD_BINARY,
        &wildcard_binary_edits(),
        "wildcard-binary-body-raw-content",
        &[
            "widgets/raw_client.py:40",
            "widgets/raw_client.py:43",
            "widgets/raw_client.py:82",
            "widgets/raw_client.py:85",
        ],
    );
    assert_unrelated_difference_reported(
        WILDCARD_BINARY,
        &wildcard_binary_edits(),
        edit(WIDGETS, "\"create\",", "\"create/\","),
    );
}

/// Generate `document`, then run `sdk_runtime_wire.py`'s `journey` over the
/// SDK under each Pydantic major.
fn wire_journey(document: &str, journey: &str) {
    let temp = tempfile::tempdir().expect("output tempdir");
    let spec = temp.path().join("openapi.yml");
    std::fs::write(&spec, document).expect("write the document");
    let out = temp.path().join("sdk");
    probe_command(&spec, &out).assert().success();
    for pydantic in PYDANTIC_MAJORS {
        let mut command = Command::new("uv");
        command.args(["run", "--no-project", "--python", "3.11"]);
        for dependency in [
            format!("pydantic=={pydantic}"),
            "httpx==0.28.1".to_string(),
            "typing_extensions==4.16.0".to_string(),
        ] {
            command.args(["--with", &dependency]);
        }
        command
            .arg(repo_root().join(WIRE))
            .arg(journey)
            .arg(out.join("src"))
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .assert()
            .success();
    }
}

/// #1080: under both Pydantic majors, a model with fields named `str` and
/// `int` builds, sends each under its wire key, and parses it back.
#[test]
#[ignore = "SDK Python-environment tier (builds Pydantic 1 and 2 environments from PyPI with uv); run via `just test-sdk-env`"]
fn sdk_env_type_shadowing_fields_build_and_keep_their_wire_keys() {
    wire_journey(TYPE_SHADOWING, "type-shadowing");
}

/// #1082: under both Pydantic majors, a multipart date-time part goes out as
/// its unquoted text, and a part declared `application/json` as JSON.
#[test]
#[ignore = "SDK Python-environment tier (builds Pydantic 1 and 2 environments from PyPI with uv); run via `just test-sdk-env`"]
fn sdk_env_multipart_datetime_parts_send_unquoted_text() {
    wire_journey(MULTIPART_DATETIME, "multipart-datetime");
}

/// #1083: under both Pydantic majors, an object path parameter goes out as
/// its `simple`-style pairs, exploded where the parameter says so.
#[test]
#[ignore = "SDK Python-environment tier (builds Pydantic 1 and 2 environments from PyPI with uv); run via `just test-sdk-env`"]
fn sdk_env_object_path_parameters_send_their_simple_style() {
    wire_journey(OBJECT_PATH, "object-path");
}

/// #1086: under both Pydantic majors, bytes for a `*/*` binary alternative go
/// out raw under that media type.
#[test]
#[ignore = "SDK Python-environment tier (builds Pydantic 1 and 2 environments from PyPI with uv); run via `just test-sdk-env`"]
fn sdk_env_wildcard_binary_bodies_send_raw_bytes() {
    wire_journey(WILDCARD_BINARY, "wildcard-binary");
}

/// #1083 (ruling a3): the worked-call validator decodes a `simple` object
/// path segment before checking it against the parameter's schema, so the
/// documented calls an SDK sends with a whole object are accepted, and one
/// whose object lacks a required property is rejected for it.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_the_validator_decodes_a_simple_object_path_segment() {
    let temp = tempfile::tempdir().expect("tempdir");
    let spec = temp.path().join("openapi.yml");
    std::fs::write(&spec, OBJECT_PATH).expect("write the document");
    let out = temp.path().join("sdk");
    probe_command(&spec, &out).assert().success();
    let output = full_schema::validate_listing_accepted(&spec, &out);
    let said = format!(
        "{}{}",
        String::from_utf8_lossy(&output.stdout),
        String::from_utf8_lossy(&output.stderr)
    );
    for accepted in ["GET /probes/{probeParam}", "GET /exploded/{probeParam}"] {
        assert!(
            said.lines()
                .any(|line| line.starts_with("accepted: ") && line.ends_with(accepted)),
            "{accepted} not accepted:\n{said}"
        );
    }

    // The SDK of a document where `role` is optional documents calls without
    // it; validated against the document that requires it, they are rejected.
    let loose = temp.path().join("loose.yml");
    std::fs::write(
        &loose,
        OBJECT_PATH.replace("required: [role]", "required: [level]"),
    )
    .expect("write the loose document");
    let loose_out = temp.path().join("loose-sdk");
    probe_command(&loose, &loose_out).assert().success();
    let output = full_schema::validate(&spec, &loose_out, &[]);
    let said = format!(
        "{}{}",
        String::from_utf8_lossy(&output.stdout),
        String::from_utf8_lossy(&output.stderr)
    );
    assert_eq!(output.status.code(), Some(1), "{said}");
    assert!(
        said.lines()
            .any(|line| line.contains("GET /probes/{probeParam}")
                && line.contains("'role' is a required property")),
        "{said}"
    );
}

sdk_env_full_schema!("sdk_runtime.rs";
    a_field_shadowing_an_annotations_type_is_escaped_as_a_catalogued_departure,
    a_multipart_datetime_part_is_its_text_as_a_catalogued_departure,
    // Known defect owned by #1093: a docstring call passes the placeholder string `'probeParam'` where the parameter is an object.
    an_object_path_parameter_takes_its_simple_style_as_a_catalogued_departure [
        "GET /probes/{probeParam}": "is not of type 'object'",
        "GET /exploded/{probeParam}": "is not of type 'object'",
    ],
    a_wildcard_binary_body_is_sent_as_raw_content_as_a_catalogued_departure,
);
