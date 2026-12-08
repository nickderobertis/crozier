//! The invalid-example repairs through `crozier compare`, the interface a
//! migrating user checks crozier against their own Fern SDK with: the compiled
//! binary over a real temporary repository whose reference command writes a
//! reference tree. The reference is crozier's own tree with each repaired value
//! put back to what Fern writes there — the declared `42` beneath `maximum: 1`,
//! an empty tuple, an empty list of a recursive model and the import that does
//! not name it — or to a value the schema accepts, which is no defect.
//! `compare` must match the defect through the catalogued departures and
//! mismatch every non-defect, the boundary the departure rules hold.

use std::path::Path;

use super::crozier;

/// One operation whose body declares an example its schema rejects, a tuple
/// Fern has no item for, and a recursive list Fern stops at.
const SPEC: &str = "\
openapi: 3.1.0
info: {title: Plans, version: \"1\"}
paths:
  /plans:
    post:
      operationId: file_plan
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Plan'}
      responses:
        '204': {description: Filed}
components:
  schemas:
    Plan:
      type: object
      required: [share, bounds, filter]
      properties:
        share: {type: number, maximum: 1, example: 42}
        bounds:
          type: array
          items: false
          minItems: 2
          maxItems: 2
          prefixItems: [{type: number}, {type: number}]
        filter: {$ref: '#/components/schemas/Filter'}
    Filter:
      type: object
      required: [all]
      properties:
        all:
          type: array
          minItems: 1
          items:
            anyOf:
              - {$ref: '#/components/schemas/Filter'}
              - type: object
                required: [field]
                properties:
                  field: {type: string}
";

/// `reference.sh MODE`: generate the tree with the crozier under test, then
/// write back what MODE says Fern writes in each worked example.
const REFERENCE: &str = r#"#!/bin/sh
set -eu
"$CROZIER_UNDER_TEST" generate python --spec openapi.yml --output "$CROZIER_REFERENCE_OUTPUT" \
  --package-name fern --project-name plans --no-config >/dev/null
python3 - "$CROZIER_REFERENCE_OUTPUT" "$1" <<'PY'
import pathlib, re, sys
root, mode = pathlib.Path(sys.argv[1]), sys.argv[2]
share = {"defect": "42", "valid-share": "0.5"}.get(mode)
bounds = {"defect": "[]", "valid-bounds": "[2.5, 3.5]"}.get(mode)
empty_filter = mode == "defect"
lose_import = mode in ("defect", "import-only")
for name in ("README.md", "reference.md", "src/fern/client.py"):
    path = root / name
    text = path.read_text()
    if share is not None:
        text = re.sub(r"share=1(\.0)?,", lambda m: f"share={share}{'.0' if m.group(1) and share == '42' else ''},", text)
    if bounds is not None:
        text = re.sub(r"bounds=\[[^\]]*\]", f"bounds={bounds}", text)
    if empty_filter:
        text = re.sub(r"all_=\[\s*FilterAllItemField\(\s*field=\"string\",\s*\)\s*\]", "all_=[]", text)
    if lose_import:
        text = text.replace(", Filter, FilterAllItemField", ", Filter")
    path.write_text(text)
PY
"#;

fn write(root: &Path, rel: &str, text: &str) {
    let path = root.join(rel);
    std::fs::create_dir_all(path.parent().expect("a parent")).expect("mkdir");
    std::fs::write(path, text).expect("write");
}

// llmlint: ignore[expensive_tests_stay_behind_their_own_edge] One `crozier compare` over a one-operation document with four reference generators, about 1.4 seconds, on the crozier-e2e edge every compare journey shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
#[test]
fn compare_matches_fern_s_invalid_examples_through_their_departures_and_nothing_else() {
    use std::os::unix::fs::PermissionsExt;
    let repo = tempfile::tempdir().expect("repo tempdir");
    let root = repo.path();
    write(root, "openapi.yml", SPEC);
    write(root, "reference.sh", REFERENCE);
    std::fs::set_permissions(
        root.join("reference.sh"),
        std::fs::Permissions::from_mode(0o755),
    )
    .expect("chmod");
    let generators: String = ["defect", "valid-share", "valid-bounds", "import-only"]
        .iter()
        .map(|mode| format!("  {mode}:\n    reference:\n      command: ./reference.sh {mode}\n"))
        .collect();
    write(
        root,
        "crozier.yml",
        &format!(
            "spec: ./openapi.yml\noutput: ./sdk\npackage-name: fern\nproject-name: plans\n\
             generators:\n{generators}"
        ),
    );
    let output = crozier()
        .current_dir(root)
        .env("CROZIER_UNDER_TEST", super::crozier_bin())
        .env_remove("NO_COLOR")
        .env_remove("CLICOLOR_FORCE")
        .args(["compare", "--json", "-"])
        .output()
        .expect("compare runs");
    let report: serde_json::Value =
        serde_json::from_slice(&output.stdout).unwrap_or_else(|error| {
            panic!(
                "{error}: {}\n{}",
                String::from_utf8_lossy(&output.stdout),
                String::from_utf8_lossy(&output.stderr)
            )
        });
    assert_eq!(output.status.code(), Some(3), "{report:#}");
    let result = |generator: &str| {
        report["results"]
            .as_array()
            .expect("results")
            .iter()
            .find(|result| result["generator"] == generator)
            .unwrap_or_else(|| panic!("no result for {generator}: {report:#}"))
            .clone()
    };
    // Fern's defects are crozier's departures, each where it stands.
    let defect = result("defect");
    assert_eq!(defect["status"], "matched", "{defect:#}");
    let applied: Vec<(String, String)> = defect["comparison"]["departures"]
        .as_array()
        .expect("departures")
        .iter()
        .map(|found| {
            (
                found["id"].as_str().expect("an id").to_string(),
                found["file"].as_str().expect("a file").to_string(),
            )
        })
        .collect();
    for (id, file) in [
        ("schema-rejected-declared-example", "src/fern/client.py"),
        ("schema-rejected-declared-example", "README.md"),
        ("schema-rejected-array-length-example", "src/fern/client.py"),
        ("schema-rejected-array-length-example", "reference.md"),
    ] {
        assert!(
            applied.iter().any(|found| found.0 == id && found.1 == file),
            "{id} in {file}: {applied:?}"
        );
    }
    // A value the schema accepts in Fern's place is no defect to depart
    // from, and an import naming a model no seeded list builds is no repair.
    for (generator, differs) in [
        ("valid-share", "src/fern/client.py"),
        ("valid-bounds", "src/fern/client.py"),
        ("import-only", "src/fern/client.py"),
    ] {
        let found = result(generator);
        assert_eq!(found["status"], "mismatched", "{generator}: {found:#}");
        assert!(
            found["comparison"]["differing"]
                .as_array()
                .expect("differing")
                .iter()
                .any(|path| path == differs),
            "{generator}: {found:#}"
        );
    }
}

/// A free-form object property declaring an OpenAPI 3.1 `examples` array, as
/// fieldflow's n8n credential `data` does.
const FREE_FORM_SPEC: &str = "\
openapi: 3.1.0
info: {title: Vault, version: \"1\"}
paths:
  /credentials:
    post:
      operationId: create_credential
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Credential'}
      responses:
        '204': {description: Created}
components:
  schemas:
    Credential:
      type: object
      required: [name, data]
      properties:
        name: {type: string}
        data:
          type: object
          examples:
            - {token: tok-123, scopes: [read]}
";

/// `free-form.sh MODE`: crozier's own tree, with the declared `data` example
/// put back to the pair's `{"key": "value"}` placeholder (`placeholder`) or
/// to an object the document never declares (`undeclared`).
const FREE_FORM_REFERENCE: &str = r#"#!/bin/sh
set -eu
"$CROZIER_UNDER_TEST" generate python --spec openapi.yml --output "$CROZIER_REFERENCE_OUTPUT" \
  --package-name fern --project-name vault --no-config >/dev/null
python3 - "$CROZIER_REFERENCE_OUTPUT" "$1" <<'PY'
import pathlib, re, sys
root, mode = pathlib.Path(sys.argv[1]), sys.argv[2]
value = {"placeholder": '{"key": "value"}', "undeclared": '{"token": "other"}'}[mode]
found = 0
for name in ("README.md", "reference.md", "src/fern/client.py"):
    path = root / name
    text, count = re.subn(r"data=\{[^=]*?\}(,\n)", lambda m: f"data={value}{m.group(1)}", path.read_text())
    found += count
    path.write_text(text)
assert found >= 3, found
PY
"#;

// llmlint: ignore[expensive_tests_stay_behind_their_own_edge] One `crozier compare` over a one-operation document with two reference generators, on the crozier-e2e edge every compare journey shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
#[test]
fn compare_admits_a_free_form_object_s_declared_example_only_over_fern_s_placeholder() {
    use std::os::unix::fs::PermissionsExt;
    let repo = tempfile::tempdir().expect("repo tempdir");
    let root = repo.path();
    write(root, "openapi.yml", FREE_FORM_SPEC);
    write(root, "reference.sh", FREE_FORM_REFERENCE);
    std::fs::set_permissions(
        root.join("reference.sh"),
        std::fs::Permissions::from_mode(0o755),
    )
    .expect("chmod");
    let generators: String = ["placeholder", "undeclared"]
        .iter()
        .map(|mode| format!("  {mode}:\n    reference:\n      command: ./reference.sh {mode}\n"))
        .collect();
    write(
        root,
        "crozier.yml",
        &format!(
            "spec: ./openapi.yml\noutput: ./sdk\npackage-name: fern\nproject-name: vault\n\
             generators:\n{generators}"
        ),
    );
    let output = crozier()
        .current_dir(root)
        .env("CROZIER_UNDER_TEST", super::crozier_bin())
        .args(["compare", "--json", "-"])
        .output()
        .expect("compare runs");
    let report: serde_json::Value =
        serde_json::from_slice(&output.stdout).unwrap_or_else(|error| {
            panic!(
                "{error}: {}\n{}",
                String::from_utf8_lossy(&output.stdout),
                String::from_utf8_lossy(&output.stderr)
            )
        });
    let result = |generator: &str| {
        report["results"]
            .as_array()
            .expect("results")
            .iter()
            .find(|result| result["generator"] == generator)
            .unwrap_or_else(|| panic!("no result for {generator}: {report:#}"))
            .clone()
    };
    // crozier's own worked call carries the declared example.
    crozier()
        .current_dir(root)
        .args([
            "generate",
            "python",
            "--spec",
            "openapi.yml",
            "--output",
            "own",
        ])
        .args(["--package-name", "fern", "--no-config"])
        .assert()
        .success();
    let client = std::fs::read_to_string(root.join("own/src/fern/client.py")).expect("client");
    assert!(
        client.contains(r#"data={"token": "tok-123", "scopes": ["read"]},"#),
        "{client}"
    );
    let placeholder = result("placeholder");
    assert_eq!(placeholder["status"], "matched", "{placeholder:#}");
    let files: Vec<&str> = placeholder["comparison"]["departures"]
        .as_array()
        .expect("departures")
        .iter()
        .filter(|found| found["id"] == "declared-example-over-placeholder")
        .map(|found| found["file"].as_str().expect("a file"))
        .collect();
    for file in ["README.md", "reference.md", "src/fern/client.py"] {
        assert!(files.contains(&file), "{file}: {placeholder:#}");
    }
    // Any other value in Fern's place is a difference no rule explains.
    let undeclared = result("undeclared");
    assert_eq!(undeclared["status"], "mismatched", "{undeclared:#}");
}

/// A body property typed by an undiscriminated union of two components, whose
/// declared example omits the property the second requires, as NGINX
/// Controller's `ComponentDesiredState` example omits `componentType`.
const VARIANT_SPEC: &str = "\
openapi: 3.0.3
info: {title: Apps, version: \"1\"}
paths:
  /components:
    post:
      operationId: create_component
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Component'}
            examples:
              request: {$ref: '#/components/examples/ComponentRequest'}
      responses:
        '204': {description: Created}
components:
  examples:
    ComponentRequest:
      value:
        desiredState: {ingress: /api/golf/, backend: pool-1}
  schemas:
    Component:
      type: object
      required: [desiredState]
      properties:
        desiredState:
          oneOf:
            - {$ref: '#/components/schemas/WebState'}
            - {$ref: '#/components/schemas/TcpState'}
    WebState:
      allOf:
        - type: object
          required: [ingress, backend]
          properties:
            ingress: {type: string}
            backend: {type: string}
    TcpState:
      allOf:
        - type: object
          required: [componentType, ingress, backend]
          properties:
            componentType: {type: string}
            ingress: {type: string}
            backend: {type: string}
";

/// `reference.sh MODE`: generate the tree with the crozier under test, then
/// construct the alternative MODE names where crozier constructs `WebState`,
/// with its import: `TcpState`, the alternative the example contradicts, as
/// Fern writes it, or `OtherState`, a class no union names.
const VARIANT_REFERENCE: &str = r#"#!/bin/sh
set -eu
"$CROZIER_UNDER_TEST" generate python --spec openapi.yml --output "$CROZIER_REFERENCE_OUTPUT" \
  --package-name fern --project-name apps --no-config >/dev/null
python3 - "$CROZIER_REFERENCE_OUTPUT" "$1" <<'PY'
import pathlib, re, sys
root, mode = pathlib.Path(sys.argv[1]), sys.argv[2]
seen = 0
for name in ("README.md", "reference.md", "src/fern/client.py"):
    path = root / name
    text = path.read_text()
    def construct(match):
        indent = match.group(1)
        return f"{indent}desired_state={mode}(\n{indent}    component_type=\"tcpudp\",\n"
    text, count = re.subn(r"(?m)^( *)desired_state=WebState\(\n", construct, text)
    seen += count
    text = re.sub(r"\bWebState\b", mode, text)
    path.write_text(text)
assert seen, "no WebState argument to rewrite"
PY
"#;

// llmlint: ignore[expensive_tests_stay_behind_their_own_edge] One `crozier compare` over a one-operation document with two reference generators, on the crozier-e2e edge every compare journey shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
#[test]
fn compare_matches_fern_s_contradicted_union_variant_through_its_departure_alone() {
    use std::os::unix::fs::PermissionsExt;
    let repo = tempfile::tempdir().expect("repo tempdir");
    let root = repo.path();
    write(root, "openapi.yml", VARIANT_SPEC);
    write(root, "reference.sh", VARIANT_REFERENCE);
    std::fs::set_permissions(
        root.join("reference.sh"),
        std::fs::Permissions::from_mode(0o755),
    )
    .expect("chmod");
    let generators: String = ["TcpState", "OtherState"]
        .iter()
        .map(|mode| format!("  {mode}:\n    reference:\n      command: ./reference.sh {mode}\n"))
        .collect();
    write(
        root,
        "crozier.yml",
        &format!(
            "spec: ./openapi.yml\noutput: ./sdk\npackage-name: fern\nproject-name: apps\n\
             generators:\n{generators}"
        ),
    );
    let output = crozier()
        .current_dir(root)
        .env("CROZIER_UNDER_TEST", super::crozier_bin())
        .env_remove("NO_COLOR")
        .env_remove("CLICOLOR_FORCE")
        .args(["compare", "--json", "-"])
        .output()
        .expect("compare runs");
    let report: serde_json::Value =
        serde_json::from_slice(&output.stdout).unwrap_or_else(|error| {
            panic!(
                "{error}: {}\n{}",
                String::from_utf8_lossy(&output.stdout),
                String::from_utf8_lossy(&output.stderr)
            )
        });
    let result = |generator: &str| {
        report["results"]
            .as_array()
            .expect("results")
            .iter()
            .find(|result| result["generator"] == generator)
            .unwrap_or_else(|| panic!("no result for {generator}: {report:#}"))
            .clone()
    };
    // The contradicted alternative is the departure, in every worked example.
    let defect = result("TcpState");
    assert_eq!(defect["status"], "matched", "{defect:#}");
    let applied: Vec<String> = defect["comparison"]["departures"]
        .as_array()
        .expect("departures")
        .iter()
        .filter(|found| found["id"] == "example-contradicted-union-variant")
        .map(|found| found["file"].as_str().expect("a file").to_string())
        .collect();
    for file in ["reference.md", "src/fern/client.py"] {
        assert!(
            applied.iter().any(|found| found == file),
            "{file}: {defect:#}"
        );
    }
    // A class the union does not name is no such defect.
    let other = result("OtherState");
    assert_eq!(other["status"], "mismatched", "{other:#}");
}

sdk_env_full_schema!("invalid_example_compare.rs";
    compare_admits_a_free_form_object_s_declared_example_only_over_fern_s_placeholder,
    ;
    "it generates no SDK (a refusal, another command or a repository tool), so it documents no worked call":
    compare_matches_fern_s_invalid_examples_through_their_departures_and_nothing_else,
    compare_matches_fern_s_contradicted_union_variant_through_its_departure_alone,
);
