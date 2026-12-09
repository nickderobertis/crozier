//! The wire-serialization defects of the certified pair's request building
//! (the gap-ledger spike's `wire-serialization` rows of the golden request
//! validation): a boolean header sent as `True`, an object query parameter
//! always sent deepObject-style, a list path parameter sent as `[4, 8, 15]`, a
//! model with a `root` field unwrapped to that field, a JSON-encoded or object
//! urlencoded field sent as Python text, a `multipart/related` body sent as
//! `multipart/form-data`, and a required `type: null` body not sent; and, on the
//! way back, a JSON response of an XML-serialized model rejected by the model's
//! own `__init__`. Each is a catalogued departure; all are settled against one
//! crozier-authored document, [`SPEC`], whose generated client's requests and
//! response [`RUNTIME`] asserts over real HTTP.

use std::path::Path;

use assert_cmd::Command;
use predicates::prelude::predicate;

use super::naming_acceptance::PYDANTIC_MAJORS;
use super::{probe_command, repo_root};

/// The document: one operation per departure, beside a `deepObject` control.
const SPEC: &str = "crates/crozier-e2e/tests/e2e/wire_serialization.yml";

/// The journey asserting each request's bytes on the wire.
const RUNTIME: &str = "crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py";

/// `uv run` of [`RUNTIME`] under `pydantic` with the SDK's other pins.
fn runtime(pydantic: &str) -> Command {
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
        .arg(repo_root().join(RUNTIME))
        .env("PYTHONDONTWRITEBYTECODE", "1");
    command
}

/// The text of a file the SDK holds.
fn read(path: &Path) -> String {
    std::fs::read_to_string(path).unwrap_or_else(|error| panic!("{}: {error}", path.display()))
}

/// crozier's SDK for [`SPEC`], written under `out`.
fn generate(out: &Path) {
    probe_command(&repo_root().join(SPEC), out)
        .assert()
        .success();
}

/// The request calls crozier writes for the document carry each departure's
/// call-site construct, and the `deepObject` parameter keeps the certified
/// pair's entry alone.
#[test]
fn request_calls_carry_their_declared_serialization() {
    let temp = tempfile::tempdir().expect("output tempdir");
    let out = temp.path().join("sdk");
    generate(&out);
    let raw = read(&out.join("src/fern/raw_client.py"));
    for construct in [
        "**form_object_query(\"near\", near),",
        "**form_object_query(\"window\", window),",
        "**form_object_query(\"range\", range, explode=False),",
        "\"X-Dry-Run\": str(dry_run).lower() if dry_run is not None else None,",
        "\"messages\": json.dumps(jsonable_encoder(messages)),",
        "\"content-type\": \"multipart/related\",",
        "content=b\"null\",",
    ] {
        assert!(raw.contains(construct), "raw_client.py lacks {construct:?}");
    }
    assert!(!raw.contains("form_object_query(\"within\""), "{raw}");
    let wrapper = read(&out.join("src/fern/core/client_wrapper.py"));
    assert!(
        wrapper.contains("headers[\"X-Harbour-Request\"] = str(self._harbour_request).lower()"),
        "{wrapper}"
    );
}

/// Under both Pydantic majors the generated SDK's request for each operation
/// reaches a real local server as the document's schemas and declared
/// serialization require, and the server's JSON cargo parses to its XML model;
/// on the certified pair's tree, and on crozier's before these departures,
/// every check fails. A missing SDK is a usage error
/// naming the directory.
#[test]
#[ignore = "SDK Python-environment tier (builds Pydantic 1 and 2 environments from PyPI with uv); run via `just test-sdk-env`"]
fn sdk_env_requests_reach_the_wire_as_their_schemas_declare() {
    let temp = tempfile::tempdir().expect("output tempdir");
    let out = temp.path().join("sdk");
    generate(&out);
    for pydantic in PYDANTIC_MAJORS {
        runtime(pydantic)
            .arg(out.join("src"))
            .assert()
            .success()
            .stdout(predicate::str::contains("wire-serialization: ok"));
    }
    runtime(PYDANTIC_MAJORS[1])
        .arg(temp.path().join("missing"))
        .assert()
        .code(2)
        .stderr(predicate::str::contains("no generated `fern` package here"));
}

sdk_env_full_schema!("wire_serialization.rs";
    // Known defects pinned under ruling a3, exposed by validating this journey's committed or compared documents. Certified pair: pair not measured.
    request_calls_carry_their_declared_serialization [
        "POST /campaigns": "'crew' is a required property",
        "client.create_context(": "AttributeError: 'ellipsis' object has no attribute 'read'",
        "POST /contexts": "is not of type 'object'",
    ],
);
