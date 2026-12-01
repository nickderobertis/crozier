//! The generator gaps the certified-pair gap ledger measured on unregistered
//! documents (`spike-gap-ledger`, Fern CLI 5.216.0 / fern-python-sdk 5.42.0),
//! each driven through the compiled binary over one small document written
//! for its shape: refusals of documents the pair generates, and the output
//! differences crozier now matches.

use std::path::Path;

use super::crozier;

/// Generate `spec` (named `name`) in `mode` into `dir/out`, asserting success.
fn generate(dir: &Path, name: &str, spec: &str, mode: &str) -> std::path::PathBuf {
    std::fs::write(dir.join(name), spec).expect("write spec");
    let out = dir.join(format!("out-{mode}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", name, "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// F5's AS3 templates document writes plain keys against their flow mapping
/// values (`gitSubDir:{…}`), which the YAML 1.1 reader the pair uses reads as
/// `gitSubDir: {…}`; crozier refused the whole document as unparseable.
const ADJACENT_FLOW_VALUE: &str = "\
openapi: 3.0.3
info: {title: Templates, version: \"1\"}
paths:
  /settings:
    get:
      operationId: get_settings
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {name: {type: string},limits:{type: object, properties: {max: {type: integer}}}}}
";

#[test]
fn a_flow_value_against_its_plain_key_generates_in_both_modes() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), "openapi.yml", ADJACENT_FLOW_VALUE, mode);
        let response = read(&out, "src/fern/types/get_settings_response.py");
        assert!(
            response.contains("limits: typing.Optional[GetSettingsResponseLimits] = None"),
            "{response}"
        );
        let limits = read(&out, "src/fern/types/get_settings_response_limits.py");
        assert!(
            limits.contains("max: typing.Optional[int] = None"),
            "{limits}"
        );
    }
    // A flow mapping the reader refuses for another reason is still refused.
    std::fs::write(
        dir.path().join("broken.yml"),
        ADJACENT_FLOW_VALUE.replace("{type: integer}}}}}", "{type: integer}}}"),
    )
    .expect("write");
    crozier()
        .current_dir(dir.path())
        .args([
            "generate",
            "python",
            "--spec",
            "broken.yml",
            "--output",
            "x",
        ])
        .args(["--no-config"])
        .assert()
        .failure();
}

/// F5's request variants declare `gitSubDir` as a `nullable` one-member
/// `oneOf: [{type: string}]`; the pair types it `Optional[str]` there as on a
/// component, where crozier declared a one-member `Union[str]` alias.
const ONE_MEMBER_SCALAR_UNION: &str = "\
openapi: 3.0.3
info: {title: Templates, version: \"1\"}
paths:
  /sets:
    post:
      operationId: post_sets
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - type: object
                  title: GitHub Repo
                  required: [gitHubRepo]
                  properties:
                    gitHubRepo: {type: string}
                    gitSubDir:
                      nullable: true
                      default: null
                      oneOf:
                        - type: string
                - type: object
                  title: GitLab Repo
                  required: [gitLabRepo]
                  properties:
                    gitLabRepo: {type: string}
      responses:
        '204': {description: ok}
";

#[test]
fn a_one_member_scalar_union_on_an_inline_variant_is_its_member() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(
        dir.path(),
        "openapi.yml",
        ONE_MEMBER_SCALAR_UNION,
        "python-enums",
    );
    let variant = read(&out, "src/fern/types/post_sets_request_git_hub_repo.py");
    assert!(
        variant.contains("typing.Optional[str], FieldMetadata(alias=\"gitSubDir\")"),
        "{variant}"
    );
    assert!(
        !out.join("src/fern/types/post_sets_request_git_hub_repo_git_sub_dir.py")
            .exists(),
        "no one-member alias module"
    );
}

/// datamodel-code-generator's discriminated cycle: `X` is a `oneOf` of `A`
/// and `B`, each `allOf: [X, …]`, but its discriminator maps `a`/`b` to the
/// free-form `ASchema`/`BSchema`. The pair builds `X` from the mapping, so the
/// cycle never expands; crozier refused it as `heap-exhausted`.
const MAPPED_CYCLE: &str = r##"{
  "openapi": "3.1.0",
  "info": {"title": "Cycle", "version": "1"},
  "paths": {},
  "components": {"schemas": {
    "ASchema": {"type": "object", "description": "Mapped."},
    "BSchema": {"type": "object"},
    "X": {
      "type": "object",
      "discriminator": {"propertyName": "kind",
        "mapping": {"a": "#/components/schemas/ASchema", "b": "#/components/schemas/BSchema"}},
      "oneOf": [{"$ref": "#/components/schemas/A"}, {"$ref": "#/components/schemas/B"}]
    },
    "A": {"allOf": [{"$ref": "#/components/schemas/X"},
      {"type": "object", "required": ["kind"], "properties": {"kind": {"const": "a"}}}]},
    "B": {"allOf": [{"$ref": "#/components/schemas/X"},
      {"type": "object", "required": ["kind"], "properties": {"kind": {"const": "b"}}}]}
  }}
}"##;

#[test]
fn a_mapping_that_replaces_its_cyclic_members_generates_wrapped_variants() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "openapi.json", MAPPED_CYCLE, "python-enums");
    let union = read(&out, "src/fern/types/x.py");
    for wrapper in [
        "class X_A(UniversalBaseModel):\n    value: ASchema\n    kind: typing.Literal[\"a\"] = \"a\"",
        "class X_B(UniversalBaseModel):\n    value: BSchema\n    kind: typing.Literal[\"b\"] = \"b\"",
    ] {
        assert!(union.contains(wrapper), "{wrapper}\n{union}");
    }
    assert!(!union.contains("extra=\"allow\""), "{union}");
    // Without the mapping, the members' cycle still grows without bound.
    let unmapped = MAPPED_CYCLE.replace(
        r##""mapping": {"a": "#/components/schemas/ASchema", "b": "#/components/schemas/BSchema"}"##,
        r#""mapping": {}"#,
    );
    std::fs::write(dir.path().join("unmapped.json"), unmapped).expect("write");
    crozier()
        .current_dir(dir.path())
        .args([
            "generate",
            "python",
            "--spec",
            "unmapped.json",
            "--output",
            "x",
        ])
        .args(["--no-config"])
        .assert()
        .failure()
        .stderr(predicates::str::contains("heap-exhausted"));
}

/// tapir's redirect responses reference their headers as declared header
/// Parameter Objects (`#/components/parameters/…`), which the pair resolves.
const HEADER_PARAMETER_REF: &str = "\
openapi: 3.0.3
info: {title: Redirects, version: \"1\"}
paths:
  /redirect:
    get:
      operationId: redirect
      responses:
        '307':
          description: Moved
          headers:
            Location: {$ref: '#/components/parameters/Location'}
        '200':
          description: ok
          content:
            application/json:
              schema: {type: string}
components:
  parameters:
    Location: {name: Location, in: header, required: true, schema: {type: string}}
";

#[test]
fn a_response_header_naming_a_header_parameter_generates() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(
        dir.path(),
        "openapi.yml",
        HEADER_PARAMETER_REF,
        "python-enums",
    );
    let client = read(&out, "src/fern/client.py");
    assert!(client.contains("def redirect("), "{client}");
    // A reference to a parameter that is not a header is still refused.
    std::fs::write(
        dir.path().join("query.yml"),
        HEADER_PARAMETER_REF.replace("in: header", "in: query"),
    )
    .expect("write");
    crozier()
        .current_dir(dir.path())
        .args(["generate", "python", "--spec", "query.yml", "--output", "x"])
        .args(["--no-config"])
        .assert()
        .failure()
        .stderr(predicates::str::contains("unresolved-reference"));
}
