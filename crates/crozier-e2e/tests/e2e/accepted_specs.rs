//! The refusal shapes behind the downloaded specs crozier answered otherwise
//! than the certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): each is
//! refused by its registered class in default and `--fern-strict` generation,
//! writing nothing, beside a near miss both tools generate from. The documents
//! crozier refused and the pair generates from are held by
//! `naming_acceptance.rs`'s `tolerated-document-faults` and by corpus rows
//! 7430 to 7432.

use std::path::{Path, PathBuf};

use super::{crozier, refusal_run, refused_failures, repo_root, sdk_python_env, FERN_REFUSALS_DIR};

/// `(class, probe, the element crozier's refusal names, near-miss controls)`.
/// Every shape is measured at the pair in `shapes.tsv`, a class's own
/// `probe.yml` in its `fern-refusal.txt`.
const REFUSED: &[(&str, &str, &str, &[&str])] = &[
    // `request-body-without-content`: assetpanda's `requestBody: {}`.
    (
        "request-body-without-content",
        "probe.yml",
        "paths//kilns/{kiln_id}/vent/put/requestBody has no content",
        &["get-control.yml", "empty-content-control.yml"],
    ),
    (
        "request-body-without-content",
        "component-request-body-probe.yml",
        "paths//kilns/{kiln_id}/vent/put/requestBody has no content",
        &[],
    ),
    (
        "request-body-without-content",
        "null-content-probe.yml",
        "paths//kilns/{kiln_id}/vent/post/requestBody has no content",
        &[],
    ),
    (
        "request-body-without-content",
        "delete-probe.yml",
        "paths//kilns/{kiln_id}/vent/delete/requestBody has no content",
        &[],
    ),
    // `grouped-component-schema-reference`.
    (
        "unresolved-schema-reference",
        "grouped-schema-required-probe.yml",
        "#/components/schemas/Payments/Payment",
        &["grouped-schema-optional-control.yml"],
    ),
    // `string-discriminator`: tewhatuora's FHIR searches, whose `source` and
    // `_source` parameters are one name once the discriminator is read.
    (
        "request-property-camelcase-collision",
        "string-discriminator-probe.yml",
        "GET /Linkage parameters \"source\" and \"_source\"",
        &["string-discriminator-control.yml"],
    ),
    // The specs that stopped on crozier's own invalid Python.
    (
        "request-property-camelcase-collision",
        "referenced-body-probe.yml",
        "POST /guests body properties \"groupId\" and \"group_id\" are both the argument group_id",
        &["referenced-body-control.yml"],
    ),
    (
        "request-property-camelcase-collision",
        "json-ld-identifier-probe.yml",
        "POST /guests body properties \"@id\" and \"id\" are both the argument id",
        &[],
    ),
    (
        "generator-lint-failure",
        "body-property-empty-name-probe.yml",
        "POST /guests body property \"\" names no Python argument",
        &[],
    ),
    (
        "generator-lint-failure",
        "query-parameter-empty-name-probe.yml",
        "GET /items query parameter \"\\\"\\\"\" names no Python argument",
        &["query-parameter-punctuated-name-control.yml"],
    ),
    (
        "generator-lint-failure",
        "query-parameter-quoted-name-probe.yml",
        "GET /items query parameter \"\\\"filter\\\"\" is no Python string as Fern writes it",
        &[],
    ),
    (
        "request-property-name-collision",
        "header-x-prefix-probe.yml",
        "POST /rpc/login parameters \"x-authorization\" and \"authorization\" in the headers",
        &["header-x-prefix-control.yml"],
    ),
    // `untyped: non-string key`: chatwoot's integer mapping keys read as text,
    // and its `bad_request_error` beside a 400 is what Fern refuses.
    (
        "type-name-collision",
        "cased-error-component-probe.yml",
        "component schema \"bad_request_error\" and the error an operation answers are both BadRequestError",
        &["exact-error-component-control.yml"],
    ),
    // The documents neither tool can read, which crozier refused by no class.
    (
        "null-component-schema",
        "probe.yml",
        "components/schemas/Settings is null",
        &["empty-schema-control.yml"],
    ),
    (
        "security-scopes-not-list",
        "probe.yml",
        "GET /hours security/bearer is true, not a list of scopes",
        &["null-scopes-control.yml", "document-scopes-control.yml"],
    ),
    (
        "security-scopes-not-list",
        "object-scopes-probe.yml",
        "GET /hours security/bearer is {}, not a list of scopes",
        &[],
    ),
    (
        "length-bound-not-number",
        "probe.yml",
        "components/schemas/Invoice/properties/reference/minLength is the string \"1\"",
        &["number-bound-control.yml"],
    ),
    (
        "unparseable-document",
        "probe.yml",
        "mapping values are not allowed",
        &["quoted-colon-control.yml"],
    ),
    (
        "unparseable-document",
        "duplicate-key-probe.yml",
        "duplicate mapping key: /glazes",
        &[],
    ),
    (
        "unresolved-reference",
        "missing-sibling-parameter-probe.yml",
        "components/parameters/UuidReference",
        &[],
    ),
    // The downloaded specs Fern refuses and crozier generated. Those a shape only
    // Fern cannot take stops, in a document that also breaks OpenAPI: the same
    // shape in a sound document generates (`SOUND_TWINS`).
    (
        "type-name-collision",
        "restated-parent-duplicate-operation-id-probe.yml",
        "GET /kilns response restates components/schemas/Page, so Fern declares PageLinks twice; and GET /health and GET /healthz share operationId \"getHealth\"",
        &["extended-parent-duplicate-operation-id-control.yml", "required-parent-duplicate-operation-id-control.yml"],
    ),
    (
        "type-name-collision",
        "restated-parent-foreign-path-parameter-probe.yml",
        "GET /kilns response restates components/schemas/Page, so Fern declares PageLinks twice; and path /kiln names no path parameter \"kiln\"",
        &[],
    ),
    (
        "type-name-collision",
        "restated-parent-pathless-key-probe.yml",
        "GET /kilns response restates components/schemas/Page, so Fern declares PageLinks twice; and paths/TODO is no path",
        &[],
    ),
    (
        "enum-value-read-as-generic",
        "probe.yml",
        "components/schemas/Param/properties/kind enum value \"VEC<STRING>\" reads as a generic type to Fern; and GET /health and GET /healthz share operationId \"getHealth\"",
        &["unclosed-bracket-control.yml"],
    ),
    (
        "example-unexpected-property",
        "colliding-component-key-probe.yml",
        "GET /identities answers components/schemas/Identity, whose property \"id\" _Identity of the same class name lacks; and components/securitySchemes key \"Sync Key\" is no name",
        &["colliding-component-key-superset-control.yml"],
    ),
    (
        "example-unexpected-property",
        "error-example-unknown-type-probe.yml",
        "POST /kilns response 406 example detail is a property its schema does not declare; and components/schemas/Result/properties/engine has the unknown type \"Engine\"",
        &["error-example-open-control.yml"],
    ),
    (
        "example-unexpected-property",
        "extension-schema-example-probe.yml",
        "POST /events response example of #/components/x-control-schemas/Event has \"Code\", which Fern reads into no type; and components/schemas/Request has an empty required list",
        &["extension-schema-component-control.yml"],
    ),
    // …and those the document alone is at fault for.
    (
        "type-name-collision",
        "operation-ids-of-one-name-probe.yml",
        "both name the request type DeletePetByIdRequest",
        &["operation-ids-of-distinct-names-control.yml"],
    ),
    (
        "type-name-collision",
        "operation-id-in-two-tags-path-and-array-body-probe.yml",
        "PATCH /data/{ue} request type AmfContextRequest collides with that of another operation \"AmfContext\"",
        &["operation-id-in-two-tags-array-body-control.yml", "operation-id-in-two-tags-referenced-body-control.yml"],
    ),
    (
        "type-name-collision",
        "operation-id-in-two-tags-path-and-referenced-body-probe.yml",
        "PATCH /data/{ue} request type AmfContextRequest collides with that of another operation \"AmfContext\"",
        &[],
    ),
    (
        "type-name-not-letter-led",
        "absent-file-union-probe.yml",
        "components/schemas/CellId/oneOf names only files that are not there",
        &["absent-file-union-member-control.yml"],
    ),
    (
        "generator-lint-failure",
        "shared-empty-operation-id-probe.yml",
        "POST /sms and POST /mail share the empty operationId, so neither method has a name",
        &["absent-operation-id-control.yml"],
    ),
    (
        "list-default-not-array",
        "query-nested-array-probe.yml",
        "paths//stats/get/parameters/0/groups/schema default String(\"[[1, 7]]\")",
        &["query-nested-array-list-control.yml"],
    ),
    (
        "object-extends-non-object",
        "open-properties-base-probe.yml",
        "components/schemas/Tagged/allOf extends #/components/schemas/Label",
        &["empty-properties-base-control.yml"],
    ),
    (
        "example-type-mismatch",
        "error-example-list-for-object-probe.yml",
        "GET /kilns response 403 example [{\"text\":\"hot\"}]",
        &["error-example-empty-list-control.yml"],
    ),
    (
        "example-missing-required-property",
        "error-example-probe.yml",
        "POST /kilns response 406 example message",
        &["error-example-complete-control.yml", "error-example-two-bodies-control.yml"],
    ),
    (
        "example-missing-required-property",
        "named-error-example-probe.yml",
        "POST /kilns response 406 examples/Refused message",
        &[],
    ),
    (
        "example-not-enum-value",
        "error-example-probe.yml",
        "POST /kilns response 406 examples/Refused \"expired\"",
        &["error-example-listed-control.yml"],
    ),
];

fn shape(class: &str, name: &str) -> PathBuf {
    repo_root().join(FERN_REFUSALS_DIR).join(class).join(name)
}

/// The certified pair's own verdict on a shape: `shapes.tsv`'s, or for a class's
/// `probe.yml` its refusal record.
fn fern_verdict(class: &str, name: &str) -> String {
    let read = |path: &Path| {
        std::fs::read_to_string(path).unwrap_or_else(|error| panic!("{}: {error}", path.display()))
    };
    if name == "probe.yml" {
        let record = read(&shape(class, "fern-refusal.txt"));
        assert!(record.contains("\ndiagnostic: "), "{class}: {record}");
        return "refused".to_owned();
    }
    read(&repo_root().join("docs/openapi-surface/fern-refusals/shapes.tsv"))
        .lines()
        .map(|line| line.split('\t').collect::<Vec<_>>())
        .find(|cells| cells[0] == class && cells[1] == name)
        .unwrap_or_else(|| panic!("{class}/{name} has no shapes.tsv row"))[8]
        .to_owned()
}

/// Each shape is refused in both modes by the class Fern's own diagnostic is
/// registered under, and each near miss generates in both.
#[test]
fn shapes_behind_the_downloaded_refusals_name_their_registered_class() {
    let mut failures = Vec::new();
    for (class, probe, element, controls) in REFUSED {
        assert_eq!(fern_verdict(class, probe), "refused", "{class}/{probe}");
        for strict in [false, true] {
            let run = refusal_run(&crozier, &shape(class, probe), strict).expect("run crozier");
            failures.extend(
                refused_failures(class, &run, element, false)
                    .into_iter()
                    .map(|failure| format!("{probe}: {failure}")),
            );
        }
        for control in *controls {
            assert_eq!(
                fern_verdict(class, control),
                "generates",
                "{class}/{control}"
            );
            for strict in [false, true] {
                let run =
                    refusal_run(&crozier, &shape(class, control), strict).expect("run crozier");
                if run.code != Some(0) || run.files.is_empty() {
                    failures.push(format!("{class}/{control}: {}", run.stderr.trim()));
                }
            }
        }
    }
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

/// `(class, probe, the text at fault, its repair)`: each document a shape only
/// Fern cannot take stops, made sound OpenAPI by the repair.
const SOUND_TWINS: &[(&str, &str, &str, &str)] = &[
    (
        "type-name-collision",
        "restated-parent-duplicate-operation-id-probe.yml",
        "  /healthz:\n    get:\n      operationId: getHealth",
        "  /healthz:\n    get:\n      operationId: getHealthz",
    ),
    (
        "type-name-collision",
        "restated-parent-pathless-key-probe.yml",
        "  TODO:",
        "  x-todo:",
    ),
    (
        "enum-value-read-as-generic",
        "probe.yml",
        "  /healthz:\n    get:\n      operationId: getHealth",
        "  /healthz:\n    get:\n      operationId: getHealthz",
    ),
    (
        "example-unexpected-property",
        "colliding-component-key-probe.yml",
        "Sync Key",
        "SyncKey",
    ),
    (
        "example-unexpected-property",
        "error-example-unknown-type-probe.yml",
        "type: Engine",
        "type: string",
    ),
    (
        "example-unexpected-property",
        "extension-schema-example-probe.yml",
        "required: [], ",
        "",
    ),
];

/// A shape Fern refuses in a sound document, which no detector of crozier's
/// names: two `operationId`s of two tags whose request types Fern names alike
/// are two methods of two clients.
pub(crate) const FERN_ONLY: &[(&str, &str)] = &[(
    "type-name-collision",
    "operation-ids-of-one-name-two-tags-probe.yml",
)];

/// What makes crozier refuse a shape only Fern cannot take is the rule of
/// OpenAPI the document breaks beside it: repaired, the document generates in
/// both modes, as the registry's `fern-limitation` documents do.
#[test]
fn a_sound_document_with_a_shape_only_fern_refuses_generates() {
    let dir = tempfile::tempdir().expect("tempdir");
    let mut failures = Vec::new();
    let mut generates = |class: &str, probe: &str, document: &Path| {
        for strict in [false, true] {
            let run = refusal_run(&crozier, document, strict).expect("run crozier");
            if run.code != Some(0) || run.files.is_empty() {
                failures.push(format!("{class}/{probe}: {}", run.stderr.trim()));
            }
        }
    };
    for (class, probe) in FERN_ONLY {
        assert_eq!(fern_verdict(class, probe), "refused", "{class}/{probe}");
        generates(class, probe, &shape(class, probe));
    }
    for (index, (class, probe, fault, repair)) in SOUND_TWINS.iter().enumerate() {
        let text = std::fs::read_to_string(shape(class, probe)).expect("read a probe");
        assert!(text.contains(fault), "{class}/{probe} lacks {fault:?}");
        let sound = dir.path().join(format!("sound-{index}.yml"));
        std::fs::write(&sound, text.replacen(fault, repair, 1)).expect("write the twin");
        generates(class, probe, &sound);
    }
    assert!(failures.is_empty(), "{}", failures.join("\n"));
}

/// A component that is one operation's whole body, flattened into its method,
/// stays declared where a tag's response extends it, as Fern declares it. The
/// downloaded spec is `7bec3574` (Confluent's `cdx/v1`, whose
/// `cdx.v1.OptIn` the tag's response classes import): crozier dropped the class
/// and wrote an SDK that failed on import.
const EXTENDED_BODY: &str = "\
openapi: 3.0.3
info: {title: Opt Ins, version: '1'}
paths:
  /opt-in:
    get:
      operationId: getOptIn
      tags: [settings]
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                allOf:
                  - $ref: '#/components/schemas/OptIn'
                  - {type: object, properties: {region: {type: string}}}
    patch:
      operationId: updateOptIn
      tags: [settings]
      requestBody:
        content:
          application/json:
            schema: {$ref: '#/components/schemas/OptIn'}
      responses:
        '204': {description: ok}
components:
  schemas:
    OptIn:
      type: object
      properties:
        kind: {type: string, readOnly: true}
        enabled: {type: boolean}
";

/// The `EXTENDED_BODY` SDK imports, sends the flattened body, and reads the
/// response into the class that extends the body's component.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI, runs mypy/pytest); run via `just test-sdk-env`"]
fn sdk_env_a_body_component_a_tag_response_extends_is_declared_and_parsed() {
    let dir = tempfile::tempdir().expect("tempdir");
    let spec = dir.path().join("openapi.yml");
    std::fs::write(&spec, EXTENDED_BODY).expect("write the document");
    let sdk = dir.path().join("sdk");
    crozier()
        .args(["--no-config", "generate", "python", "--spec"])
        .arg(&spec)
        .arg("--output")
        .arg(&sdk)
        .args(["--package-name", "acme"])
        .assert()
        .success();
    let script = r#"
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import acme

sent = []


class OptIns(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_PATCH(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        sent.append(("PATCH", self.path, body))
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        sent.append(("GET", self.path, b""))
        body = json.dumps({"kind": "OptIn", "enabled": True, "region": "eu"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


server = HTTPServer(("127.0.0.1", 0), OptIns)
threading.Thread(target=server.serve_forever, daemon=True).start()
client = acme.AcmeApi(base_url=f"http://127.0.0.1:{server.server_port}")
client.settings.update_opt_in(enabled=False)
found = client.settings.get_opt_in()
server.shutdown()
assert [(method, path) for method, path, _ in sent] == [("PATCH", "/opt-in"), ("GET", "/opt-in")], sent
assert json.loads(sent[0][2]) == {"enabled": False}, sent
assert isinstance(found, acme.OptIn), type(found).__mro__
assert (found.kind, found.enabled, found.region) == ("OptIn", True, "eu"), found
"#;
    let py = sdk_python_env(&sdk.join("pyproject.toml"))
        .unwrap_or_else(|reason| panic!("the SDK runtime check needs a Python env: {reason}"));
    let run = std::process::Command::new(&py)
        .args(["-c", script])
        .current_dir(sdk.join("src"))
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .output()
        .expect("drive the generated SDK");
    assert!(
        run.status.success(),
        "{}{}",
        String::from_utf8_lossy(&run.stdout),
        String::from_utf8_lossy(&run.stderr)
    );
}

/// A `$ref` in `components.schemas` joins another file's schemas, and the ones
/// that file's own map names; a name the root declares keeps the root's schema.
/// `one.yml`, written beside `shared/two.yml`, is the document the root names
/// `shared/one.yml`, so its `Step` is the root's too. Read as another document,
/// as a path keyed by Windows's mixed separators was, it is a second type,
/// `ShadeStep`. The `/` a joined reference is declared with prints nowhere, so
/// `refs.rs`'s unit tests hold it.
#[test]
fn a_joined_schemas_map_reads_each_file_once_however_a_reference_spells_it() {
    let dir = tempfile::tempdir().expect("tempdir");
    std::fs::create_dir(dir.path().join("shared")).expect("the shared directory");
    for (name, text) in [
        (
            "openapi.yml",
            "\
openapi: 3.0.3
info: {title: Joined Schemas, version: '1'}
paths:
  /steps:
    post:
      operationId: addStep
      tags: [steps]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Step'}
      responses:
        '204': {description: ok}
components:
  schemas:
    Step: {type: object, required: [order], properties: {order: {type: integer}}}
    $ref: 'shared/one.yml#/components/schemas'
",
        ),
        (
            "shared/one.yml",
            "\
components:
  schemas:
    Step: {type: object, required: [name], properties: {name: {type: string}, shade: {$ref: '#/components/schemas/Shade'}}}
    $ref: './two.yml#/components/schemas'
",
        ),
        (
            "shared/two.yml",
            "\
components:
  schemas:
    Shade: {type: object, properties: {step: {$ref: 'one.yml#/components/schemas/Step'}}}
",
        ),
    ] {
        std::fs::write(dir.path().join(name), text).expect("write a document");
    }
    for strict in [false, true] {
        let out = dir.path().join(format!("out-{strict}"));
        crozier()
            .args(["generate", "--spec"])
            .arg(dir.path().join("openapi.yml"))
            .arg("--output")
            .arg(&out)
            .args(["--package-name", "acme"])
            .args(strict.then_some("--fern-strict"))
            .assert()
            .success();
        let types = out.join("src/acme/types");
        let mut files: Vec<String> = std::fs::read_dir(&types)
            .expect("the types package")
            .map(|entry| {
                let name = entry.expect("a type module").file_name();
                name.to_string_lossy().into_owned()
            })
            .collect();
        files.sort();
        assert_eq!(files, ["__init__.py", "shade.py", "step.py"]);
        for (file, field) in [
            ("shade.py", "step: typing.Optional[Step] = None"),
            ("step.py", "order: int"),
        ] {
            let text = std::fs::read_to_string(types.join(file)).expect("a type module");
            assert!(text.contains(field), "{file}: {text}");
        }
    }
}

sdk_env_full_schema!("accepted_specs.rs";
    a_joined_schemas_map_reads_each_file_once_however_a_reference_spells_it,
    a_sound_document_with_a_shape_only_fern_refuses_generates,
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    shapes_behind_the_downloaded_refusals_name_their_registered_class,
);
