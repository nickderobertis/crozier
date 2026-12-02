//! The certified-pair gap ledger's rows (`spike-gap-ledger`, Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) where crozier keeps its own output as a catalogued
//! departure: four `usefulness` entries the planner's ruling grants
//! ("crozier-more-useful rows become catalogued departures"), and two widened
//! entries. Each journey writes one small document for its shape, builds the
//! pair's side as crozier's own SDK carrying exactly the lines the pair writes
//! there, and runs `crozier compare` over the two as a migrating user does: the
//! comparison passes only because the departure explains every such line, and
//! names it. Unix only: on Windows crozier runs no reference command
//! (`compare_on_windows_runs_no_reference_command`).

#![cfg(unix)]

use std::path::Path;

use super::crozier;

/// One edit of crozier's SDK into the pair's: in `file`, every `from` becomes
/// `to`, and `from` must occur.
struct Edit {
    file: &'static str,
    from: String,
    to: String,
}

fn edit(file: &'static str, from: &str, to: &str) -> Edit {
    Edit {
        file,
        from: from.to_string(),
        to: to.to_string(),
    }
}

fn copy_tree(from: &Path, to: &Path) {
    std::fs::create_dir_all(to).expect("mkdir");
    for entry in std::fs::read_dir(from).expect("read a generated directory") {
        let entry = entry.expect("an entry");
        let target = to.join(entry.file_name());
        if entry.file_type().expect("a file type").is_dir() {
            copy_tree(&entry.path(), &target);
        } else {
            std::fs::copy(entry.path(), &target).expect("copy a generated file");
        }
    }
}

/// Generate `spec` with crozier, apply `edits` to a copy as the pair's side,
/// and run `crozier compare` of the two: its exit code and what it said.
fn compare(spec: &str, edits: &[Edit]) -> (Option<i32>, String) {
    let dir = tempfile::tempdir().expect("tempdir");
    let root = dir.path();
    std::fs::write(root.join("openapi.yml"), spec).expect("write the spec");
    let generated = root.join("generated");
    crozier()
        .current_dir(root)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&generated)
        .args([
            "--package-name",
            "fern",
            "--project-name",
            "default_package_name",
            "--no-config",
        ])
        .assert()
        .success();
    let reference = root.join("reference");
    copy_tree(&generated, &reference);
    for Edit { file, from, to } in edits {
        let path = reference.join(file);
        let text = std::fs::read_to_string(&path).unwrap_or_else(|error| panic!("{file}: {error}"));
        assert!(
            text.contains(from.as_str()),
            "{file} lacks {from:?}:\n{text}"
        );
        std::fs::write(&path, text.replace(from.as_str(), to)).expect("edit");
    }
    std::fs::write(
        root.join("crozier.yml"),
        format!(
            "reference:\n  command: cp -R '{}/.' \"$CROZIER_REFERENCE_OUTPUT\"\n\
             generators:\n  python:\n    spec: ./openapi.yml\n    output: ./sdk\n    package-name: fern\n\
             \x20   project-name: default_package_name\n",
            reference.display()
        ),
    )
    .expect("write the config");
    let output = crozier()
        .current_dir(root)
        .arg("compare")
        .arg("crozier.yml")
        .output()
        .expect("run crozier compare");
    (
        output.status.code(),
        format!(
            "{}{}",
            String::from_utf8_lossy(&output.stdout),
            String::from_utf8_lossy(&output.stderr)
        ),
    )
}

/// `compare` passes, naming `id` among the departures applied.
fn assert_departure(spec: &str, edits: &[Edit], id: &str) {
    let (code, said) = compare(spec, edits);
    assert_eq!(code, Some(0), "{said}");
    assert!(said.contains(id), "{id} not applied:\n{said}");
}

/// corax's `GET /v1/capability-evaluations/{evaluation_id}/executions`: the
/// required path parameter's schema says `nullable: true`; the pair annotates
/// it `typing.Optional[str]`, crozier keeps `str`.
const NULLABLE_PATH_PARAMETER: &str = "\
openapi: 3.0.3
info: {title: Runs, version: \"1\"}
paths:
  /runs/{run_id}/executions:
    get:
      operationId: list_run_executions
      tags: [runs]
      parameters:
        - name: run_id
          in: path
          required: true
          schema: {type: string, format: uuid, nullable: true}
        - name: limit
          in: query
          schema: {type: integer}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
";

#[test]
fn a_nullable_path_parameter_stays_required_as_a_catalogued_departure() {
    let mut edits = Vec::new();
    for file in ["src/fern/runs/client.py", "src/fern/runs/raw_client.py"] {
        edits.push(edit(file, "run_id: str,", "run_id: typing.Optional[str],"));
        edits.push(edit(file, "run_id : str", "run_id : typing.Optional[str]"));
    }
    edits.push(edit(
        "reference.md",
        "**run_id:** `str`",
        "**run_id:** `typing.Optional[str]`",
    ));
    assert_departure(
        NULLABLE_PATH_PARAMETER,
        &edits,
        "nullable-path-parameter-required",
    );
    // The same lines for a parameter that admits no null are a difference no
    // departure explains.
    let (code, said) = compare(
        &NULLABLE_PATH_PARAMETER.replace(", nullable: true", ""),
        &edits,
    );
    assert_eq!(code, Some(3), "{said}");
}

/// uptimerobot's `POST /monitors/{id}/pause`: `required: false` over a bare
/// `{type: object}`; the pair requires `request`, crozier keeps it optional.
const UNREQUIRED_TYPELESS_BODY: &str = "\
openapi: 3.0.3
info: {title: Monitors, version: \"1\"}
paths:
  /monitors/{id}/pause:
    post:
      operationId: pause_monitor
      tags: [monitors]
      parameters:
        - name: id
          in: path
          required: true
          schema: {type: string}
      requestBody:
        required: false
        description: Optional empty body.
        content:
          application/json:
            schema: {type: object}
      responses:
        '204': {description: paused}
";

#[test]
fn an_unrequired_typeless_object_body_stays_optional_as_a_catalogued_departure() {
    let optional = "typing.Optional[typing.Dict[str, typing.Any]]";
    let required = "typing.Dict[str, typing.Any]";
    let mut edits = Vec::new();
    for file in [
        "src/fern/monitors/client.py",
        "src/fern/monitors/raw_client.py",
    ] {
        edits.push(edit(
            file,
            &format!("request: {optional} = None,"),
            &format!("request: {required},"),
        ));
        edits.push(edit(
            file,
            &format!("request : {optional}"),
            &format!("request : {required}"),
        ));
    }
    edits.push(edit(
        "reference.md",
        &format!("**request:** `{optional}`"),
        &format!("**request:** `{required}`"),
    ));
    assert_departure(
        UNREQUIRED_TYPELESS_BODY,
        &edits,
        "unrequired-typeless-object-body-optional",
    );
}

/// NVIDIA's `CompletionLogProbs.top_logprobs` (items `anyOf [map of number,
/// null]`) and goyeti's `EntityTagResponse.tags` (a typeless map of typeless
/// maps of a component), in one document.
const MAPS: &str = "\
openapi: 3.1.0
info: {title: Completions, version: \"1\"}
paths:
  /completions:
    get:
      operationId: get_completion
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/LogProbs'}
  /links:
    get:
      operationId: get_link
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Link'}
  /tags:
    get:
      operationId: get_tags
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/TagResponse'}
components:
  schemas:
    LogProbs:
      type: object
      properties:
        top_logprobs:
          type: array
          items:
            anyOf:
              - {type: object, additionalProperties: {type: number}}
              - {type: 'null'}
    Link:
      type: object
      properties:
        weight: {type: integer}
    TagResponse:
      type: object
      required: [tags]
      properties:
        tags:
          additionalProperties:
            additionalProperties: {$ref: '#/components/schemas/Link'}
";

#[test]
fn a_nullable_map_keeps_its_declared_values_as_a_catalogued_departure() {
    assert_departure(
        MAPS,
        &[edit(
            "src/fern/types/log_probs.py",
            "typing.Dict[str, float]",
            "typing.Dict[str, typing.Optional[float]]",
        )],
        "nullable-map-value-declared",
    );
}

#[test]
fn a_typeless_nested_map_keeps_its_value_type_as_a_catalogued_departure() {
    let edits = [
        edit(
            "src/fern/types/tag_response.py",
            "from .link import Link\n",
            "",
        ),
        edit(
            "src/fern/types/tag_response.py",
            "tags: typing.Dict[str, typing.Dict[str, Link]]",
            "tags: typing.Dict[str, typing.Any]",
        ),
    ];
    assert_departure(MAPS, &edits, "typeless-nested-map-value");
    // A typed outer map is not the typeless shape: the same lines are an
    // unexplained difference.
    let (code, said) = compare(
        &MAPS.replace(
            "        tags:\n          additionalProperties:",
            "        tags:\n          type: object\n          additionalProperties:",
        ),
        &edits,
    );
    assert_eq!(code, Some(3), "{said}");
}

/// wso2's OpenAI `FileSearchTool.filters`: `anyOf: [{$ref: Filters,
/// description}]`; the pair drops the member's description, crozier documents
/// the field with it (`collapsed-anyof-property-description`, widened).
const SOLE_REFERENCE_MEMBER: &str = "\
openapi: 3.0.3
info: {title: Tools, version: \"1\"}
paths:
  /tools:
    get:
      operationId: get_tool
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/SearchTool'}
components:
  schemas:
    Filters:
      type: object
      properties:
        key: {type: string}
    SearchTool:
      type: object
      properties:
        filters:
          anyOf:
            - $ref: '#/components/schemas/Filters'
              description: A filter to apply.
        name: {type: string}
";

#[test]
fn a_sole_reference_members_description_is_kept_as_a_catalogued_departure() {
    assert_departure(
        SOLE_REFERENCE_MEMBER,
        &[edit(
            "src/fern/types/search_tool.py",
            "filters: typing.Optional[Filters] = pydantic.Field(default=None)\n    \"\"\"\n    A filter to apply.\n    \"\"\"\n\n",
            "filters: typing.Optional[Filters] = None\n",
        )],
        "collapsed-anyof-property-description",
    );
}

/// gaggiuino's `Get the haUserId → notify service mapping`, an operation
/// without an `operationId`: both clients define
/// `get_the_ha_user_id_notify_service_mapping`, and the pair's `reference.md`
/// names it with the arrow kept, its heading linking no line range
/// (`emoji-tag-reference-identifiers`, widened).
const SUMMARY_NAMED_METHOD: &str = "\
openapi: 3.0.3
info: {title: Notify, version: \"1\"}
paths:
  /notify-mapping:
    get:
      summary: Get the haUserId \u{2192} notify service mapping
      tags: [orders]
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {target: {type: string}}}
";

#[test]
fn a_summary_named_methods_identifier_is_kept_in_the_reference_as_a_catalogued_departure() {
    let method = "get_the_ha_user_id_notify_service_mapping";
    let raw = "get_the_ha_user_id\u{2192}_notify_service_mapping";
    let dir = tempfile::tempdir().expect("tempdir");
    std::fs::write(dir.path().join("openapi.yml"), SUMMARY_NAMED_METHOD).expect("write");
    crozier()
        .current_dir(dir.path())
        .args([
            "generate",
            "python",
            "--spec",
            "openapi.yml",
            "--output",
            "out",
        ])
        .args(["--package-name", "fern", "--no-config"])
        .assert()
        .success();
    let reference = std::fs::read_to_string(dir.path().join("out/reference.md")).expect("read");
    // crozier's heading anchors the method's lines; the pair's has no range.
    let anchored = reference
        .lines()
        .find(|line| line.contains("<details><summary>") && line.contains(method))
        .expect("the method's heading")
        .to_string();
    let (head, rest) = anchored
        .split_once("client.py#L")
        .expect("an anchored link");
    let (_, after) = rest.split_once('"').expect("the link's end");
    let heading = format!("{head}client.py\"{after}").replace(method, raw);
    // The documented call binds: the client defines the method it names.
    let client = std::fs::read_to_string(dir.path().join("out/src/fern/orders/client.py"))
        .expect("read the client");
    assert!(client.contains(&format!("    def {method}(")), "{client}");
    assert!(
        reference.contains(&format!("client.orders.{method}()")),
        "{reference}"
    );
    assert_departure(
        SUMMARY_NAMED_METHOD,
        &[
            edit("reference.md", &anchored, &heading),
            edit(
                "reference.md",
                &format!("client.orders.{method}()\n"),
                &format!("client.orders.{raw}()\n"),
            ),
        ],
        "emoji-tag-reference-identifiers",
    );
}
