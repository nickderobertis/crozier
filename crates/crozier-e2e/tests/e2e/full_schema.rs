//! Full-schema validation of the worked calls the example-value journeys
//! generate. Each such journey asserts the value it repairs as text; its
//! `sdk_env_full_schema` twin runs the same journey with every generation it
//! makes sent through `worked_calls_validate.py`, which runs each documented
//! call against the generated SDK and validates the request it sends against
//! its operation's whole schema (required fields, types, formats, enums and
//! composition) with jsonschema. The twins need httpx, pydantic and jsonschema
//! from PyPI, so they are `sdk_env_*` journeys, run by `just test-sdk-env`.

use std::cell::{Cell, RefCell};
use std::path::Path;

thread_local! {
    static ACTIVE: Cell<bool> = const { Cell::new(false) };
    static VALIDATED: Cell<usize> = const { Cell::new(0) };
    static UNSATISFIABLE: RefCell<Vec<String>> = const { RefCell::new(Vec::new()) };
}

const SCRIPT: &str = "crates/crozier-e2e/tests/e2e/worked_calls_validate.py";

/// Name operations (`"POST /path"`) whose schema no value satisfies: under the
/// twin, the validator must reject their requests rather than accept them.
pub(crate) fn unsatisfiable(labels: &[&str]) {
    UNSATISFIABLE
        .with_borrow_mut(|held| held.extend(labels.iter().map(|label| (*label).to_string())));
}

/// Run the validator over the tree `out` generated from `spec`.
pub(crate) fn validate(spec: &Path, out: &Path, unsatisfiable: &[String]) -> std::process::Output {
    let python = super::python_env_with(
        "crozier-worked-calls-validate",
        &[
            "httpx",
            "pydantic",
            "pytest",
            "jsonschema==4.26.0",
            "PyYAML==6.0.3",
        ],
    )
    .expect("an environment holding httpx, pydantic, jsonschema and PyYAML");
    let mut command = std::process::Command::new(python);
    command
        .arg(super::repo_root().join(SCRIPT))
        .arg(out)
        .arg(spec)
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .env_remove("PYTHONPATH");
    for label in unsatisfiable {
        command.arg("--unsatisfiable").arg(label);
    }
    command.output().expect("run the worked-call validator")
}

/// Under a twin, validate every worked call `out` documents against `spec`;
/// otherwise nothing.
pub(crate) fn check(spec: &Path, out: &Path) {
    if !ACTIVE.get() {
        return;
    }
    let unsatisfiable = UNSATISFIABLE.with_borrow(Clone::clone);
    let run = validate(spec, out, &unsatisfiable);
    assert!(
        run.status.success(),
        "a worked call of {} sends a request its schema rejects:\n{}{}",
        out.display(),
        String::from_utf8_lossy(&run.stdout),
        String::from_utf8_lossy(&run.stderr)
    );
    VALIDATED.set(VALIDATED.get() + 1);
}

/// Run `journey` with every generation it makes validated whole.
pub(crate) fn run_validated(journey: fn()) {
    ACTIVE.set(true);
    journey();
    assert!(
        VALIDATED.get() > 0,
        "the journey generated no tree its twin validated"
    );
}

/// The `#[test]` journeys of `source` (a file's text) that are not ignored.
pub(crate) fn journeys(source: &str) -> Vec<String> {
    let mut found = Vec::new();
    let mut attributes = Vec::new();
    for line in source.lines().map(str::trim) {
        if line.starts_with("#[") {
            attributes.push(line);
            continue;
        }
        if let Some(rest) = line.strip_prefix("fn ") {
            if attributes.contains(&"#[test]")
                && !attributes
                    .iter()
                    .any(|attribute| attribute.starts_with("#[ignore"))
            {
                found.push(rest.split('(').next().unwrap_or_default().to_string());
            }
        }
        if !line.starts_with("//") && !line.is_empty() {
            attributes.clear();
        }
    }
    found
}

/// One `sdk_env_full_schema::<journey>` twin per journey named, and a
/// journey asserting the names are every un-ignored journey of `$file`.
macro_rules! sdk_env_full_schema {
    ($file:literal; $($name:ident),* $(,)?) => {
        /// The full-schema twins of this file's journeys (see `full_schema.rs`).
        mod sdk_env_full_schema {
            $(
                #[test]
                #[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
                fn $name() {
                    crate::full_schema::run_validated(super::$name);
                }
            )*
        }

        #[test]
        fn every_journey_has_its_full_schema_twin() {
            let mut named = vec![$(stringify!($name).to_string()),*];
            named.sort();
            let mut journeys = crate::full_schema::journeys(include_str!($file));
            journeys.retain(|name| name != "every_journey_has_its_full_schema_twin");
            journeys.sort();
            assert_eq!(named, journeys, "name each journey in sdk_env_full_schema!");
        }
    };
}

/// The validator over one generated tree: every worked call of a document
/// with a format, an enum, a bounded list and a nullable required property
/// validates; a `reference.md` value its schema rejects is reported with the
/// keyword that rejects it, and the corrected call validates again.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_rejects_a_value_its_schema_does() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /berths:
    post:
      operationId: moor
      tags: [berths]
      parameters:
        - {name: chart, in: query, required: true, schema: {type: string, format: uri}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [tide, slips, pilot]
              properties:
                tide: {type: string, enum: [ebb, flood]}
                slips: {type: array, minItems: 1, items: {type: integer, minimum: 3}}
                pilot: {type: string, nullable: true}
      responses:
        '204': {description: ok}
";
    let (dir, out) = super::generate_ok(spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    for (from, to, says) in [
        (
            "tide=MoorRequestTide.EBB",
            "tide=\"neap\"",
            "'neap' is not one of ['ebb', 'flood']",
        ),
        (
            "chart=\"https://example.com\"",
            "chart=\"not a uri\"",
            "is not a 'uri'",
        ),
        (
            "        3\n",
            "        1\n",
            "1 is less than the minimum of 3",
        ),
        ("pilot=None,\n", "", "'pilot' is a required property"),
    ] {
        assert!(valid.contains(from), "{from} in {valid}");
        std::fs::write(&reference, valid.replacen(from, to, 1)).expect("break the call");
        let run = validate(&spec, &out, &[]);
        let stderr = String::from_utf8_lossy(&run.stderr);
        assert_eq!(run.status.code(), Some(1), "{from}: {stderr}");
        assert!(
            stderr.contains("reference_") && stderr.contains(says),
            "{from}: {stderr}"
        );
    }
    std::fs::write(&reference, &valid).expect("restore the call");
    assert!(validate(&spec, &out, &[]).status.success());
}

/// The validator over object query parameters in the `form` style the
/// runtime sends them: exploded, each property is its own pair
/// (`label=label`); joined (`explode: false`), one `filter=label,label`
/// pair. Every generated call validates; an object sending no pair is a
/// required parameter not sent, and one missing a required property or
/// holding a value of the wrong type is rejected by its schema.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_reads_form_style_object_query_parameters() {
    let operation = |path: &str, id: &str, parameter: &str| {
        format!(
            "  {path}:\n    post:\n      operationId: {id}\n      tags: [berths]\n      parameters:\n        - {parameter}\n      responses:\n        '204': {{description: ok}}\n"
        )
    };
    let spec = format!(
        "openapi: 3.0.3\ninfo: {{title: Harbor, version: '1'}}\npaths:\n{}{}{}components:\n  schemas:\n    Mark:\n      type: object\n      required: [label]\n      properties:\n        label: {{type: string}}\n        rank: {{type: integer}}\n    Feedback:\n      type: object\n      properties:\n        reward: {{type: number}}\n",
        operation(
            "/marks",
            "placeMark",
            "{name: mark, in: query, required: true, schema: {$ref: '#/components/schemas/Mark'}}"
        ),
        operation(
            "/feedback",
            "sendFeedback",
            "{name: json, in: query, required: true, schema: {$ref: '#/components/schemas/Feedback'}}"
        ),
        operation(
            "/filters",
            "applyFilter",
            "{name: filter, in: query, required: true, explode: false, schema: {$ref: '#/components/schemas/Mark'}}"
        ),
    );
    let (dir, out) = super::generate_ok(&spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    let mark = "mark=Mark(\n        label=\"label\",\n    ),";
    let filter = "filter=Mark(\n        label=\"label\",\n    ),";
    for (from, to, says) in [
        (
            "json=Feedback(\n        reward=1.1,\n    ),",
            "json=Feedback(),",
            "POST /feedback: required query parameter 'json' is not sent",
        ),
        (
            mark,
            "mark={\"rank\": 2},",
            "POST /marks: query parameter 'mark'={'rank': 2}: value: 'label' is a required property",
        ),
        (
            mark,
            "mark={\"label\": \"label\", \"rank\": \"high\"},",
            "POST /marks: query parameter 'mark'={'label': 'label', 'rank': 'high'}: ['rank']: 'high' is not of type 'integer'",
        ),
        (
            filter,
            "filter={\"rank\": 2},",
            "POST /filters: query parameter 'filter'={'rank': 2}: value: 'label' is a required property",
        ),
        (
            filter,
            "filter={\"label\": \"label\", \"rank\": \"high\"},",
            "POST /filters: query parameter 'filter'={'label': 'label', 'rank': 'high'}: ['rank']: 'high' is not of type 'integer'",
        ),
    ] {
        assert!(valid.contains(from), "{from} in {valid}");
        std::fs::write(&reference, valid.replacen(from, to, 1)).expect("break the call");
        let run = validate(&spec, &out, &[]);
        let stderr = String::from_utf8_lossy(&run.stderr);
        assert_eq!(run.status.code(), Some(1), "{to}: {stderr}");
        assert!(
            stderr.contains("reference_") && stderr.contains(says),
            "{to}: {stderr}"
        );
    }
    std::fs::write(&reference, &valid).expect("restore the call");
    assert!(validate(&spec, &out, &[]).status.success());
}

/// The validator over a server-sent event stream's documented calls: the
/// sync docstring example yields at module level, and the async one yields
/// from its `main` and runs it with `asyncio.run`, an async generator that
/// sends nothing until it is iterated. Every documented call is driven, so
/// each sends its request and validates. An `Accept` header parameter, which
/// OpenAPI says SHALL be ignored and which the transport sends whatever the
/// operation declares, is not read as the operation's. A value the schema
/// rejects is reported, which proves the request was sent and read.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_drives_streamed_calls_and_ignores_transport_headers() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /tides/{port}/stream:
    get:
      operationId: streamTides
      tags: [tides]
      parameters:
        - {name: port, in: path, required: true, schema: {type: string, minLength: 2}}
        - name: Accept
          in: header
          required: false
          schema: {type: array, items: {$ref: '#/components/schemas/MediaType'}}
      responses:
        '200':
          description: tide events
          content:
            text/event-stream:
              schema: {type: string}
components:
  schemas:
    MediaType:
      type: object
      properties:
        type: {type: string}
";
    let (dir, out) = super::generate_ok(spec);
    let client = std::fs::read_to_string(out.join("src/acme/tides/client.py")).expect("tides");
    assert!(
        client.contains("async for chunk in response:\n                yield chunk")
            && client.contains("asyncio.run(main())"),
        "the async example yields from the `main` it runs: {client}"
    );
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(
        stdout.starts_with("5 worked-call requests validate"),
        "both docstring examples, the reference call and the README's two each send their request: {stdout}"
    );
    let module = out.join("src/acme/tides/client.py");
    let from = "port=\"port\"";
    assert_eq!(client.matches(from).count(), 2, "{client}");
    std::fs::write(&module, client.replace(from, "port=\"p\"")).expect("break the calls");
    let run = validate(&spec, &out, &[]);
    let stderr = String::from_utf8_lossy(&run.stderr);
    assert_eq!(run.status.code(), Some(1), "{stderr}");
    assert_eq!(
        stderr
            .matches("path parameter 'port'='p': value: 'p' is too short")
            .count(),
        2,
        "the sync and the async docstring example each sent its request: {stderr}"
    );
}

/// The validator over a multipart body's JSON parts, which the SDK runtime
/// sends as one text part each: an object part, and a list of objects (the
/// encoding's default content type for both is `application/json`), are read
/// as the JSON they hold, so every worked call validates; a list part whose
/// item breaks the item schema is rejected.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI); run via `just test-sdk-env`"]
fn sdk_env_full_schema_validator_reads_json_multipart_parts() {
    let spec = "\
openapi: 3.0.3
info: {title: Harbor, version: '1'}
paths:
  /manifests:
    post:
      operationId: fileManifest
      tags: [manifests]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [crates, seal]
              properties:
                crates:
                  type: array
                  items: {$ref: '#/components/schemas/Crate'}
                seal:
                  type: object
                  required: [code]
                  properties:
                    code: {type: string}
      responses:
        '204': {description: ok}
components:
  schemas:
    Crate:
      type: object
      required: [mark, weight]
      properties:
        mark: {type: string}
        weight: {type: integer, minimum: 1}
";
    let (dir, out) = super::generate_ok(spec);
    let spec = dir.path().join("api.yml");
    let run = validate(&spec, &out, &[]);
    let stdout = String::from_utf8_lossy(&run.stdout).into_owned();
    assert!(
        run.status.success(),
        "{stdout}{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert!(stdout.contains("worked-call requests validate"), "{stdout}");
    let reference = out.join("reference.md");
    let valid = std::fs::read_to_string(&reference).expect("reference.md");
    let from = "weight=1,";
    assert!(valid.contains(from), "{valid}");
    std::fs::write(&reference, valid.replacen(from, "weight=0,", 1)).expect("break the call");
    let run = validate(&spec, &out, &[]);
    let stderr = String::from_utf8_lossy(&run.stderr);
    assert_eq!(run.status.code(), Some(1), "{stderr}");
    assert!(
        stderr.contains("['crates'][0]['weight']: 0 is less than the minimum of 1"),
        "{stderr}"
    );
}
