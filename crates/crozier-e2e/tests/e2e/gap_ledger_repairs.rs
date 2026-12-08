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

/// F5's `FastApplication` opens its properties with a YAML merge key
/// (`<<: *fastAs3AppProps`) before its own; the pair's reader declares the
/// merged fields where the key stands, first.
const MERGE_KEY_ORDER: &str = "\
openapi: 3.0.3
info: {title: Apps, version: \"1\"}
paths:
  /apps:
    get:
      operationId: get_app
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/App'}
components:
  schemas:
    Base:
      type: object
      properties: &baseProps
        template: {type: string}
        view: {type: string, description: merged}
    App:
      type: object
      properties:
        <<: *baseProps
        tenant: {type: string}
        view: {type: integer, description: own}
";

#[test]
fn merged_properties_stand_where_their_merge_key_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "openapi.yml", MERGE_KEY_ORDER, "python-enums");
    let app = read(&out, "src/fern/types/app.py");
    let fields: Vec<&str> = app
        .lines()
        .filter_map(|line| {
            line.strip_prefix("    ")?
                .split_once(": ")
                .map(|(name, _)| name)
        })
        .filter(|name| ["template", "view", "tenant"].contains(name))
        .collect();
    // Merged keys first, where `<<` stands; the explicit `view` keeps the
    // merged position and wins its value.
    assert_eq!(fields, ["template", "view", "tenant"], "{app}");
    assert!(app.contains("view: typing.Optional[int]"), "{app}");
}

#[test]
fn a_list_of_merged_mappings_gives_the_earlier_its_shared_key_and_a_scalar_source_fails() {
    // `<<: [*a, *b]`: each source's keys stand where `<<` does, in source
    // order, and the earlier source wins a key both name.
    let spec = MERGE_KEY_ORDER.replace(
        "    App:\n",
        "    Extra:\n      type: object\n      properties: &extraProps\n        view: {type: boolean}\n        region: {type: string}\n    App:\n",
    )
    .replace("<<: *baseProps", "<<: [*baseProps, *extraProps]")
    .replace("        view: {type: integer, description: own}\n", "");
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "openapi.yml", &spec, "python-enums");
    let app = read(&out, "src/fern/types/app.py");
    let fields: Vec<&str> = app
        .lines()
        .filter_map(|line| {
            line.strip_prefix("    ")?
                .split_once(": ")
                .map(|(name, _)| name)
        })
        .filter(|name| ["template", "view", "region", "tenant"].contains(name))
        .collect();
    assert_eq!(fields, ["template", "view", "region", "tenant"], "{app}");
    assert!(app.contains("view: typing.Optional[str]"), "{app}");
    // A merge source that is no mapping is refused with the fix, not dropped.
    std::fs::write(
        dir.path().join("scalar.yml"),
        MERGE_KEY_ORDER.replace("<<: *baseProps", "<<: 7"),
    )
    .expect("write");
    crozier()
        .current_dir(dir.path())
        .args([
            "generate",
            "python",
            "--spec",
            "scalar.yml",
            "--output",
            "x",
        ])
        .args(["--no-config"])
        .assert()
        .failure()
        .stderr(predicates::str::contains(
            "a YAML merge key (`<<`) names 7, not a mapping or a list of mappings",
        ));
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

/// F5's `deleteFASTApplications`: an array body the operation does not
/// require, "all if no body is provided".
const OPTIONAL_ARRAY_BODY: &str = "\
openapi: 3.0.3
info: {title: Apps, version: \"1\"}
servers: [{url: 'https://apps.example'}]
paths:
  /apps:
    delete:
      operationId: deleteApps
      description: Delete applications (all if no body is provided).
      requestBody:
        required: false
        content:
          application/json:
            schema: {type: array, items: {type: string}}
      responses:
        '204': {description: Deleted}
";

/// Calls the generated client's `delete_apps` with no body and with one,
/// through httpx's mock transport, and prints what each request carried.
const OMIT_BODY_SCRIPT: &str = r#"
import sys, httpx
sys.path.insert(0, sys.argv[1])
from fern import FernApi
seen = []
def handler(request):
    seen.append((request.method, request.content))
    return httpx.Response(204)
client = FernApi(base_url="https://apps.example", httpx_client=httpx.Client(transport=httpx.MockTransport(handler)))
client.delete_apps()
client.delete_apps(request=["tenant/app"])
print(seen)
"#;

// llmlint: ignore-block[e2e_not_mocked] httpx.MockTransport stands in only for the external server and records the requests the unmodified generated client sends; crozier and the client run as a user runs them.
/// The generated client lets a caller omit the optional array body, the call
/// the specification describes (`optional-array-request-body`), and sends the
/// body when one is given.
#[test]
#[ignore = "SDK Python-environment tier (builds a venv from PyPI, runs mypy/pytest); run via `just test-sdk-env`"]
fn sdk_env_an_optional_array_body_may_be_omitted() {
    let python = super::runtime_python_env().expect("SDK runtime environment");
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(
        dir.path(),
        "openapi.yml",
        OPTIONAL_ARRAY_BODY,
        "python-enums",
    );
    let client = read(&out, "src/fern/client.py");
    assert!(
        client.contains("request: typing.Optional[typing.Sequence[str]] = None,"),
        "{client}"
    );
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains("**request:** `typing.Optional[typing.List[str]]`"),
        "{reference}"
    );
    let run = std::process::Command::new(&python)
        .args(["-c", OMIT_BODY_SCRIPT])
        .arg(out.join("src"))
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .output()
        .expect("python runs");
    let stdout = String::from_utf8_lossy(&run.stdout);
    assert!(
        run.status.success(),
        "{stdout}\n{}",
        String::from_utf8_lossy(&run.stderr)
    );
    assert_eq!(
        stdout.trim(),
        r#"[('DELETE', b''), ('DELETE', b'["tenant/app"]')]"#
    );
}
// llmlint: ignore-end[e2e_not_mocked]

sdk_env_full_schema!("gap_ledger_repairs.rs";
    a_flow_value_against_its_plain_key_generates_in_both_modes,
    merged_properties_stand_where_their_merge_key_does,
    a_list_of_merged_mappings_gives_the_earlier_its_shared_key_and_a_scalar_source_fails,
    a_one_member_scalar_union_on_an_inline_variant_is_its_member,
    a_response_header_naming_a_header_parameter_generates,
    ;
    "the SDK it generates documents no call that sends a request":
    a_mapping_that_replaces_its_cyclic_members_generates_wrapped_variants,
);
