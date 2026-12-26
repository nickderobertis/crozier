//! Two causes the spec-pool witness search's final screen measured at the
//! certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0): a path
//! parameter's referenced example beside a success body Fern reads as none, and
//! a header key beside anonymous operations. Each journey drives the compiled
//! binary over one small document written for its shape, beside a near miss
//! the rule leaves alone.

use std::path::{Path, PathBuf};

use super::crozier;

/// Generate `spec` in `enum_type` mode into a directory of `dir` named for it.
fn generate(dir: &Path, enum_type: &str, spec: &str) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec).expect("write spec");
    let out = dir.join(enum_type);
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", enum_type])
        .arg("--no-config")
        .assert()
        .success();
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// Tide tables whose slot names an example-declaring string component with no
/// `pattern`, answered as a vendor XML body (none to Fern) and as text, and
/// beside a text request.
const TIDES: &str = r##"openapi: 3.0.3
info: {title: Tides, version: "1"}
paths:
  /tides/{day}/{slot}:
    parameters:
      - {name: day, in: path, required: true, schema: {$ref: "#/components/schemas/Day"}}
      - {name: slot, in: path, required: true, schema: {$ref: "#/components/schemas/Slot"}}
    get:
      operationId: getTide
      responses:
        "200":
          description: ok
          content:
            application/vnd.harbour.tide+xml:
              schema: {}
  /notes/{slot}:
    get:
      operationId: getNote
      parameters:
        - {name: slot, in: path, required: true, schema: {$ref: "#/components/schemas/Slot"}}
      responses:
        "200":
          description: ok
          content:
            text/plain:
              schema: {type: string}
  /memos/{slot}:
    put:
      operationId: putMemo
      parameters:
        - {name: slot, in: path, required: true, schema: {$ref: "#/components/schemas/Slot"}}
      requestBody:
        required: true
        content:
          text/plain:
            schema: {type: string}
      responses:
        "204": {description: stored}
components:
  schemas:
    Day: {type: string, format: date, example: "2031-04-09"}
    Slot: {type: string, example: "0615"}
"##;

#[test]
fn a_path_component_s_example_is_passed_beside_a_body_fern_reads_as_none() {
    let dir = tempfile::tempdir().expect("tempdir");
    for enum_type in ["literals", "python-enums"] {
        let out = generate(dir.path(), enum_type, TIDES);
        let reference = read(&out, "reference.md");
        let client = read(&out, "src/fern/client.py");
        // The worked call of `method` in each writer: the Markdown one, and the
        // sync and async docstrings.
        let calls = |method: &str| -> Vec<String> {
            let head = format!("client.{method}(\n");
            [&reference, &client]
                .into_iter()
                .flat_map(|text| text.split(&head).skip(1))
                .map(|rest| {
                    let end = rest.find("\n\n").unwrap_or(rest.len());
                    rest[..end].to_string()
                })
                .collect()
        };
        let tide = calls("get_tide");
        assert_eq!(tide.len(), 3, "{enum_type}: {reference}\n{client}");
        for call in tide {
            assert!(call.contains("slot=\"0615\","), "{enum_type}: {call}");
            assert!(call.contains("2031-04-09"), "{enum_type}: {call}");
        }
        // A text response and a text request keep the parameter's name.
        for method in ["get_note", "put_memo"] {
            let near = calls(method);
            assert!(!near.is_empty(), "{enum_type}: no {method} call");
            for call in near {
                assert!(
                    call.contains("slot=\"slot\","),
                    "{enum_type} {method}: {call}"
                );
            }
        }
    }
}

/// A header key beside a cookie key, with one operation that names the key and
/// one that opts out of security; `root` is the document's own `security`.
fn dock_document(root: &str) -> String {
    format!(
        r##"openapi: 3.0.3
info: {{title: Docks, version: "1"}}
security: {root}
paths:
  /berths:
    post:
      operationId: bookBerth
      security: [{{shipCookie: [], berthToken: []}}]
      responses:
        "204": {{description: booked}}
  /weather:
    get:
      operationId: getWeather
      security: []
      responses:
        "204": {{description: fair}}
components:
  securitySchemes:
    shipCookie: {{type: apiKey, in: cookie, name: ship}}
    berthToken: {{type: apiKey, in: header, name: X-Berth-Token}}
"##
    )
}

#[test]
fn a_header_key_stays_required_beside_anonymous_operations() {
    const REQUIRED: &str = "        api_key: str,\n";
    const OPTIONAL: &str = "        api_key: typing.Optional[str] = None,\n";
    let dir = tempfile::tempdir().expect("tempdir");
    for enum_type in ["literals", "python-enums"] {
        let out = generate(dir.path(), enum_type, &dock_document("[{}]"));
        for file in ["src/fern/client.py", "src/fern/core/client_wrapper.py"] {
            let source = read(&out, file);
            assert!(source.contains(REQUIRED), "{enum_type} {file}: {source}");
            assert!(!source.contains(OPTIONAL), "{enum_type} {file}: {source}");
        }
        let wrapper = read(&out, "src/fern/core/client_wrapper.py");
        assert!(
            wrapper.contains("\n        headers[\"X-Berth-Token\"] = self.api_key\n"),
            "{enum_type}: {wrapper}"
        );
        assert!(
            !wrapper.contains("if self.api_key is not None"),
            "{enum_type}: {wrapper}"
        );
    }
    // An empty root list still leaves the key optional.
    let near = tempfile::tempdir().expect("tempdir");
    let out = generate(near.path(), "python-enums", &dock_document("[]"));
    for file in ["src/fern/client.py", "src/fern/core/client_wrapper.py"] {
        assert!(read(&out, file).contains(OPTIONAL), "{file}");
    }
}

sdk_env_full_schema!("spec_pool_search_causes.rs";
    a_path_component_s_example_is_passed_beside_a_body_fern_reads_as_none,
    a_header_key_stays_required_beside_anonymous_operations,
);
