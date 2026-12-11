//! The certified-pair gap ledger's rows (`spike-gap-ledger`, Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) where crozier keeps its own output as a catalogued
//! departure: four `usefulness` entries the planner's ruling grants
//! ("crozier-more-useful rows become catalogued departures"), two widened
//! entries, and the output tickets #1048, #1051, #1052, #1055, #1056, #1057,
//! #1058 and #1059, each of which also shows an unrelated difference in the
//! same file still mismatching. Each journey writes one small document for its shape, builds the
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
pub(crate) struct Edit {
    pub(crate) file: &'static str,
    pub(crate) from: String,
    pub(crate) to: String,
}

pub(crate) fn edit(file: &'static str, from: &str, to: &str) -> Edit {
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
pub(crate) fn compare(spec: &str, edits: &[Edit]) -> (Option<i32>, String) {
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

/// `compare` fails over `edits` plus one more edit of `file` that no departure
/// explains, naming `file`: a departure applied in a file excuses nothing else
/// in it.
pub(crate) fn assert_unrelated_difference_reported(spec: &str, edits: &[Edit], unrelated: Edit) {
    let file = unrelated.file;
    let mut all: Vec<Edit> = edits
        .iter()
        .map(|Edit { file, from, to }| edit(file, from, to))
        .collect();
    all.push(unrelated);
    let (code, said) = compare(spec, &all);
    assert_eq!(code, Some(3), "{said}");
    assert!(said.contains(&format!("      {file}\n")), "{said}");
}

/// Ergo's `POST /wallet/boxes/collect` (#1058): `targetAssets` is a list of
/// two-item lists whose items are a union; the pair writes the inner list with
/// one item, which its `minItems: 2` rejects, and crozier pads it.
const NESTED_UNION_PAIRS: &str = "\
openapi: 3.0.3
info: {title: Wallet, version: \"1\"}
paths:
  /boxes/collect:
    post:
      operationId: collect_boxes
      tags: [wallet]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/BoxesRequest'}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: array, items: {type: string}}
components:
  schemas:
    BoxesRequest:
      type: object
      required: [targetAssets, targetBalance]
      properties:
        targetAssets:
          type: array
          items:
            type: array
            minItems: 2
            maxItems: 2
            items:
              anyOf:
                - {type: string}
                - {type: integer}
        targetBalance: {type: integer}
";

#[test]
fn a_nested_union_list_padded_to_its_length_is_the_array_length_departure() {
    let client = "src/fern/wallet/client.py";
    let mut edits = vec![edit(
        client,
        "target_assets=[[\"targetAssets\", \"targetAssets\"]],",
        "target_assets=[[\"targetAssets\"]],",
    )];
    // The Markdown pages spread the list over lines, at each snippet's indent.
    for (file, indent) in [
        ("reference.md", "            "),
        ("README.md", "            "),
        ("README.md", "                "),
    ] {
        edits.push(edit(
            file,
            &format!("[\n{indent}\"targetAssets\",\n{indent}\"targetAssets\"\n"),
            &format!("[\n{indent}\"targetAssets\"\n"),
        ));
    }
    assert_departure(
        NESTED_UNION_PAIRS,
        &edits,
        "schema-rejected-array-length-example",
    );
    assert_unrelated_difference_reported(
        NESTED_UNION_PAIRS,
        &edits,
        edit(client, "target_balance=1,", "target_balance=2,"),
    );
}

/// ImmichFrame's `POST /assets` (#1052): a multipart form with a required file
/// part and date-time parts declaring a valid example. The pair writes its own
/// date-time placeholder for those parts and leaves the required file out of
/// its docstrings; crozier passes the declared instants and the file.
const MULTIPART_DATETIME_PARTS: &str = "\
openapi: 3.0.3
info: {title: Photos, version: \"1\"}
paths:
  /assets:
    post:
      operationId: upload_asset
      tags: [assets]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema: {$ref: '#/components/schemas/AssetUpload'}
      responses:
        '201':
          description: created
          content:
            application/json:
              schema: {type: object, properties: {id: {type: string}}}
components:
  schemas:
    AssetUpload:
      type: object
      required: [assetData, fileCreatedAt, fileModifiedAt]
      properties:
        assetData: {type: string, format: binary}
        fileCreatedAt:
          type: string
          format: date-time
          pattern: '^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}(\\.\\d+)?Z$'
          example: '2024-01-01T00:00:00.000Z'
        fileModifiedAt:
          type: string
          format: date-time
          example: '2024-01-01T00:00:00.000Z'
";

/// The pair's placeholder in place of the declared instant, in the one-line
/// spelling of the Markdown pages and the wrapped one of a docstring.
fn datetime_placeholder_edits(client: &'static str) -> Vec<Edit> {
    let mut edits = vec![edit(
        client,
        "\"2024-01-01 00:00:00+00:00\",",
        "\"2024-01-15 09:30:00+00:00\",",
    )];
    for file in ["README.md", "reference.md"] {
        edits.push(edit(
            file,
            "fromisoformat(\"2024-01-01T00:00:00+00:00\")",
            "fromisoformat(\"2024-01-15T09:30:00+00:00\")",
        ));
    }
    edits
}

#[test]
fn a_multipart_datetime_example_composes_with_the_required_file_argument() {
    let client = "src/fern/assets/client.py";
    let mut edits = datetime_placeholder_edits(client);
    for indent in ["            ", "                "] {
        edits.push(edit(
            client,
            &format!("(\n{indent}asset_data=\"example_assetData\",\n"),
            "(\n",
        ));
    }
    let (code, said) = compare(MULTIPART_DATETIME_PARTS, &edits);
    assert_eq!(code, Some(0), "{said}");
    // The Markdown pages keep the file argument on both sides, so only the
    // instants depart there; the docstring call carries both corrections.
    for applied in [
        "reference.md:25 declared-example-over-placeholder",
        "reference.md:26 declared-example-over-placeholder",
        "src/fern/assets/client.py:67 multipart-object-required-file-example",
    ] {
        assert!(said.contains(applied), "{applied} not applied:\n{said}");
    }
    assert_unrelated_difference_reported(
        MULTIPART_DATETIME_PARTS,
        &edits,
        edit(client, "client = FernApi(", "client = OtherApi("),
    );
    // Beside any reference instant but the pair's placeholder, the declared
    // instant is a difference.
    let redeclared = MULTIPART_DATETIME_PARTS.replace(
        "example: '2024-01-01T00:00:00.000Z'",
        "example: '2024-02-02T00:00:00.000Z'",
    );
    let other_reference: Vec<Edit> = edits
        .iter()
        .map(|Edit { file, from, to }| {
            edit(
                file,
                &from.replace("2024-01-01", "2024-02-02"),
                &to.replace("2024-01-15", "2024-03-15"),
            )
        })
        .collect();
    let (code, said) = compare(&redeclared, &other_reference);
    assert_eq!(code, Some(3), "{said}");
}

#[test]
fn a_multipart_datetime_example_its_own_pattern_rejects_is_not_the_departure() {
    let client = "src/fern/assets/client.py";
    // `fileModifiedAt`'s own pattern rejects the instant it declares, which
    // crozier still passes: the pair's placeholder beside it stays a
    // difference, while `fileCreatedAt`'s valid instant is still explained.
    let spec = MULTIPART_DATETIME_PARTS
        .replace(
            "required: [assetData, fileCreatedAt, fileModifiedAt]",
            "required: [fileCreatedAt, fileModifiedAt]",
        )
        .replace("        assetData: {type: string, format: binary}\n", "")
        .replace(
            "        fileModifiedAt:\n          type: string\n          format: date-time\n",
            "        fileModifiedAt:\n          type: string\n          format: date-time\n          pattern: '^\\d{4}$'\n",
        );
    assert!(spec.contains("pattern: '^\\d{4}$'"), "{spec}");
    let (code, said) = compare(&spec, &datetime_placeholder_edits(client));
    assert_eq!(code, Some(3), "{said}");
    assert!(said.contains("declared-example-over-placeholder"), "{said}");
}

#[test]
fn a_multipart_datetime_example_is_kept_in_a_wrapped_docstring_call() {
    let client = "src/fern/assets/client.py";
    // No file part: the wrapped call's string line stands alone.
    let spec = MULTIPART_DATETIME_PARTS
        .replace(
            "required: [assetData, fileCreatedAt, fileModifiedAt]",
            "required: [fileCreatedAt, fileModifiedAt]",
        )
        .replace("        assetData: {type: string, format: binary}\n", "");
    let edits = datetime_placeholder_edits(client);
    let (code, said) = compare(&spec, &edits);
    assert_eq!(code, Some(0), "{said}");
    assert!(
        said.contains("src/fern/assets/client.py:")
            && !said.contains("multipart-object-required-file-example"),
        "{said}"
    );
    assert!(said.contains("declared-example-over-placeholder"), "{said}");
    assert_unrelated_difference_reported(
        &spec,
        &edits,
        edit(client, "client = FernApi(", "client = OtherApi("),
    );
}

/// couriourc's and swagger-faker's `POST /demo/forms/url-encoded` (#1055): a
/// URL-encoded body `allOf: [$ref RequestForm]`. The pair's `reference.md`
/// documents one `request: RequestForm` argument, which the method it
/// generates does not take; crozier documents the three fields it does.
const URLENCODED_FORM_REFERENCE: &str = "\
openapi: 3.0.3
info: {title: Forms, version: \"1\"}
paths:
  /forms/url-encoded:
    post:
      operationId: submit_form
      tags: [forms]
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              allOf:
                - {$ref: '#/components/schemas/RequestForm'}
      responses:
        '204': {description: accepted}
components:
  schemas:
    Pet:
      type: object
      required: [name]
      properties:
        name: {type: string}
    RequestForm:
      type: object
      required: [data, slice, string]
      properties:
        data: {$ref: '#/components/schemas/Pet'}
        slice: {type: array, items: {type: string}}
        string: {type: string}
";

#[test]
fn a_flattened_urlencoded_forms_reference_rows_are_the_request_alias_departure() {
    let block = |row: &str| format!("**{row} \n    \n");
    let between = "</dd>\n</dl>\n\n<dl>\n<dd>\n\n";
    let flattened = [
        block("data:** `Pet`"),
        block("slice:** `typing.List[str]`"),
        block("string:** `str`"),
    ]
    .join(between);
    let edits = [edit(
        "reference.md",
        &flattened,
        &block("request:** `RequestForm`"),
    )];
    assert_departure(
        URLENCODED_FORM_REFERENCE,
        &edits,
        "request-alias-reference-parameters",
    );
    assert_unrelated_difference_reported(
        URLENCODED_FORM_REFERENCE,
        &edits,
        edit(
            "reference.md",
            "**request_options:** `typing.Optional[RequestOptions]`",
            "**request_options:** `RequestOptions`",
        ),
    );
    // A whole-request row naming a model whose fields the method does not
    // take is a difference.
    let (code, said) = compare(
        URLENCODED_FORM_REFERENCE,
        &[edit("reference.md", &flattened, &block("request:** `Pet`"))],
    );
    assert_eq!(code, Some(3), "{said}");
}

/// entity-manager's `create-user` (#1057): the body composes `$ref User`,
/// whose `roleId` and `resourceGroupIds` are read-only, with an inline member
/// redeclaring and requiring both. The pair keeps them optional and its worked
/// calls leave them out; crozier requires and passes them.
const INLINE_REQUIRED_OVERRIDE: &str = "\
openapi: 3.0.3
info: {title: Accounts, version: \"1\"}
paths:
  /users:
    post:
      operationId: create_user
      tags: [user]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/User'
                - type: object
                  required: [roleId, resourceGroupIds]
                  properties:
                    roleId: {type: string}
                    resourceGroupIds: {type: array, items: {type: string}}
      responses:
        '204': {description: created}
components:
  schemas:
    User:
      type: object
      required: [email, password, roleId, resourceGroupIds]
      properties:
        email: {type: string}
        password: {type: string}
        companyId: {type: string}
        roleId: {type: string, readOnly: true}
        resourceGroupIds: {type: array, readOnly: true, items: {type: string}}
";

#[test]
fn an_inline_members_required_override_stays_required_as_a_catalogued_departure() {
    let (client, raw) = ("src/fern/user/client.py", "src/fern/user/raw_client.py");
    let mut edits = Vec::new();
    for file in [client, raw] {
        edits.push(edit(
            file,
            "        role_id: str,\n        resource_group_ids: typing.Sequence[str],\n        \
             company_id: typing.Optional[str] = OMIT,\n",
            "        company_id: typing.Optional[str] = OMIT,\n        \
             role_id: typing.Optional[str] = OMIT,\n        \
             resource_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,\n",
        ));
        edits.push(edit(
            file,
            "        role_id : str\n\n        resource_group_ids : typing.Sequence[str]\n\n        \
             company_id : typing.Optional[str]\n",
            "        company_id : typing.Optional[str]\n\n        \
             role_id : typing.Optional[str]\n\n        \
             resource_group_ids : typing.Optional[typing.Sequence[str]]\n",
        ));
    }
    edits.push(edit(
        client,
        "            role_id=role_id,\n            resource_group_ids=resource_group_ids,\n            \
         company_id=company_id,\n",
        "            company_id=company_id,\n            role_id=role_id,\n            \
         resource_group_ids=resource_group_ids,\n",
    ));
    for indent in ["            ", "                "] {
        edits.push(edit(
            client,
            &format!(
                "{indent}role_id=\"roleId\",\n{indent}resource_group_ids=[\"resourceGroupIds\"],\n"
            ),
            "",
        ));
    }
    let block = |row: &str| format!("**{row} \n    \n</dd>\n</dl>\n\n<dl>\n<dd>\n\n");
    edits.push(edit(
        "reference.md",
        &[
            block("role_id:** `str`"),
            block("resource_group_ids:** `typing.List[str]`"),
            block("company_id:** `typing.Optional[str]`"),
        ]
        .concat(),
        &[
            block("company_id:** `typing.Optional[str]`"),
            block("role_id:** `typing.Optional[str]`"),
            block("resource_group_ids:** `typing.Optional[typing.List[str]]`"),
        ]
        .concat(),
    ));
    // The Markdown worked calls leave the two arguments out as well, which
    // `markdown-omitted-required-argument` accounts for.
    for (file, indent) in [
        ("reference.md", "    "),
        ("README.md", "    "),
        ("README.md", "        "),
    ] {
        edits.push(edit(
            file,
            &format!(
                "\n{indent}role_id=\"roleId\",\n{indent}resource_group_ids=[\n{indent}    \
                 \"resourceGroupIds\"\n{indent}],\n"
            ),
            "\n",
        ));
    }
    let (code, said) = compare(INLINE_REQUIRED_OVERRIDE, &edits);
    assert_eq!(code, Some(0), "{said}");
    for file in [client, raw, "reference.md"] {
        assert!(
            said.lines().any(
                |line| line.contains(file) && line.ends_with(" inline-allof-required-override")
            ),
            "{file}: not applied:\n{said}"
        );
    }
    assert_unrelated_difference_reported(
        INLINE_REQUIRED_OVERRIDE,
        &edits,
        edit(client, "        email : str\n", "        email : bytes\n"),
    );
    assert_unrelated_difference_reported(
        INLINE_REQUIRED_OVERRIDE,
        &edits,
        edit(
            "reference.md",
            "**email:** `str` ",
            "**email:** `typing.Optional[str]` ",
        ),
    );
}

/// private-gpt's `MessageInput.content` and `BinaryBlock.source`: an array's
/// item union whose every mapping target is undeclared beside members that
/// resolve, and an inline property union with one such target.
const DANGLING_INLINE_UNIONS: &str = include_str!("output_dangling_inline_unions.yml");

/// The edit turning crozier's recovered `class_name` wrapper, with its member's
/// `fields`, into the pair's `value: typing.Any` one.
fn dangling_wrapper_edit(file: &'static str, class_name: &str, tag: &str, fields: &str) -> Edit {
    let head = format!("class {class_name}(UniversalBaseModel):\n");
    let literal = format!("    type: typing.Literal[\"{tag}\"] = \"{tag}\"\n");
    let config = |extra: &str, legacy: &str| {
        format!(
            "\n    if IS_PYDANTIC_V2:\n        model_config: typing.ClassVar[pydantic.ConfigDict] = \
             pydantic.ConfigDict({extra}frozen=True)  # type: ignore # Pydantic v2\n    else:\n\n        \
             class Config:\n            frozen = True\n            smart_union = True\n{legacy}"
        )
    };
    edit(
        file,
        &format!(
            "{head}{literal}{fields}{}",
            config(
                "extra=\"allow\", ",
                "            extra = pydantic.Extra.allow\n"
            )
        ),
        &format!("{head}    value: typing.Any\n{literal}{}", config("", "")),
    )
}

const IMAGE_FIELDS: &str = "    url: str\n    width: typing.Optional[int] = None\n";

#[test]
fn an_array_item_union_with_no_declared_mapping_target_keeps_its_members_fields() {
    let file = "src/fern/types/message_content_one_item.py";
    let edits = [
        dangling_wrapper_edit(
            file,
            "MessageContentOneItem_Text",
            "text",
            "    text: str\n",
        ),
        dangling_wrapper_edit(file, "MessageContentOneItem_Image", "image", IMAGE_FIELDS),
    ];
    assert_departure(
        DANGLING_INLINE_UNIONS,
        &edits,
        "dangling-mapping-variant-fields",
    );
    assert_unrelated_difference_reported(
        DANGLING_INLINE_UNIONS,
        &edits,
        edit(file, "discriminator=\"type\"", "discriminator=\"kind\""),
    );
}

#[test]
fn an_inline_property_unions_undeclared_mapping_target_keeps_its_members_fields() {
    let file = "src/fern/types/message_attachment.py";
    let edits = [dangling_wrapper_edit(
        file,
        "MessageAttachment_Image",
        "image",
        IMAGE_FIELDS,
    )];
    assert_departure(
        DANGLING_INLINE_UNIONS,
        &edits,
        "dangling-mapping-variant-fields",
    );
    // The member whose mapping target is declared carries its fields on both
    // sides, so the pair's wrapper shape there is a difference.
    let mut declared = Vec::from(edits);
    declared.push(dangling_wrapper_edit(
        file,
        "MessageAttachment_Text",
        "text",
        "    text: str\n",
    ));
    let (code, said) = compare(DANGLING_INLINE_UNIONS, &declared);
    assert_eq!(code, Some(3), "{said}");
    assert!(said.contains(&format!("      {file}\n")), "{said}");
}

#[test]
fn an_array_item_union_whose_members_miss_its_mapping_tags_stays_a_plain_union() {
    let generated = |spec: &str| {
        let dir = tempfile::tempdir().expect("tempdir");
        std::fs::write(dir.path().join("openapi.yml"), spec).expect("write the spec");
        crozier()
            .current_dir(dir.path())
            .args(["generate", "python", "--spec", "openapi.yml"])
            .args(["--output", "sdk", "--package-name", "fern", "--no-config"])
            .assert()
            .success();
        std::fs::read_to_string(
            dir.path()
                .join("sdk/src/fern/types/message_content_one_item.py"),
        )
        .expect("the item union's module")
    };
    assert!(generated(DANGLING_INLINE_UNIONS).contains("class MessageContentOneItem_Image("));
    // `ImageBlock` tags itself `picture`, which no mapping value names, so no
    // member stands for the dangling `image` target: the union is read as it
    // was before any recovery, without tagged wrappers.
    let tagged = "        type: {type: string, enum: [image]}\n";
    assert_eq!(DANGLING_INLINE_UNIONS.matches(tagged).count(), 1);
    let untagged = generated(
        &DANGLING_INLINE_UNIONS.replace(tagged, "        type: {type: string, enum: [picture]}\n"),
    );
    assert!(
        untagged.contains("MessageContentOneItem = typing.Union[TextBlock, ImageBlock]")
            && !untagged.contains("class MessageContentOneItem_"),
        "{untagged}"
    );
}

/// OGC Moving Features' `crs` and `trs`: unions inferred over members tagged by
/// a one-value `type`, each member an object the document also lets be `null`.
const NULLABLE_TAGGED_MEMBERS: &str = include_str!("output_nullable_tagged_members.yml");

/// The adapters crozier writes on a wrapper holding a nullable member, which
/// the pair's wrapper lacks.
const NULLABLE_MEMBER_ADAPTERS: &str = r#"
    if IS_PYDANTIC_V2:

        @pydantic.model_validator(mode="before")
        @classmethod
        def _unflatten_value(cls, data: typing.Any) -> typing.Any:
            if isinstance(data, dict) and "properties" in data:
                return {"value": data, "type": data.get("type")}
            return data

        @pydantic.model_serializer(mode="wrap")
        def serialize_model(self, handler: typing.Any) -> typing.Any:
            data = handler(self)
            value = data.pop("value", {}) or {}
            return {**value, **data, "type": self.type}
    else:

        @pydantic.root_validator(pre=True)
        def _unflatten_value(cls, data: typing.Any) -> typing.Any:
            if isinstance(data, dict) and "properties" in data:
                return {"value": data, "type": data.get("type")}
            return data

        def _iter(self, *args: typing.Any, **kwargs: typing.Any) -> typing.Any:
            if not kwargs.get("to_dict", False):
                yield from super()._iter(*args, **kwargs)
                return
            data = dict(super()._iter(*args, **kwargs))
            value = data.pop("value", {}) or {}
            if isinstance(value, pydantic.BaseModel):
                value = value.dict(by_alias=kwargs.get("by_alias", False))
            yield from {**value, **data, "type": self.type}.items()
"#;

#[test]
fn a_nullable_tagged_member_keeps_the_pairs_wrapper_with_a_flat_wire() {
    let (crs, trs) = ("src/fern/types/crs.py", "src/fern/types/trs.py");
    // The pair's surface, which crozier's files must hold for the edits to apply.
    let named = "    value: typing.Optional[NamedCrs] = None\n";
    let inline = "    value: typing.Optional[TrsName] = None\n";
    let tag = "    type: NamedCrsType\n";
    let surface = [
        edit(crs, named, named),
        edit(trs, inline, inline),
        edit("src/fern/types/named_crs.py", tag, tag),
    ];
    let mut edits = vec![
        edit(crs, NULLABLE_MEMBER_ADAPTERS, ""),
        edit(trs, NULLABLE_MEMBER_ADAPTERS, ""),
    ];
    edits.extend(surface);
    let (code, said) = compare(NULLABLE_TAGGED_MEMBERS, &edits);
    assert_eq!(code, Some(0), "{said}");
    for file in [crs, trs] {
        assert!(
            said.lines().any(
                |line| line.contains(file) && line.ends_with(" nested-discriminator-flat-wire")
            ),
            "{file}: not applied:\n{said}"
        );
    }
    assert_unrelated_difference_reported(
        NULLABLE_TAGGED_MEMBERS,
        &edits,
        edit(
            crs,
            "    value: typing.Optional[LinkedCrs] = None\n",
            "    value: LinkedCrs\n",
        ),
    );
    // The adapters are the departure only as crozier writes them.
    assert_unrelated_difference_reported(
        NULLABLE_TAGGED_MEMBERS,
        &edits[1..],
        edit(
            crs,
            "            value = data.pop(\"value\", {}) or {}\n            \
             return {**value, **data, \"type\": self.type}\n",
            "            return {**data, \"type\": self.type}\n",
        ),
    );
}

#[test]
fn a_nullable_tagged_member_requiring_only_its_tag_keeps_the_flat_wire_departure() {
    let trs = "src/fern/types/trs.py";
    // The inline member requires nothing beside its tag, so no property tells
    // its flat wire object from a `value` holding one: the adapters read a
    // flat object as one without `value` and with a key besides the tag.
    let held = "          nullable: true\n          required: [type, properties]\n";
    assert_eq!(NULLABLE_TAGGED_MEMBERS.matches(held).count(), 1);
    let spec = NULLABLE_TAGGED_MEMBERS.replace(
        held,
        "          nullable: true\n          required: [type]\n",
    );
    let tag_only_adapters = NULLABLE_MEMBER_ADAPTERS.replace(
        "\"properties\" in data",
        "\"value\" not in data and any(key != \"type\" for key in data)",
    );
    let inline = "    value: typing.Optional[TrsName] = None\n";
    let edits = [
        edit("src/fern/types/crs.py", NULLABLE_MEMBER_ADAPTERS, ""),
        edit(trs, NULLABLE_MEMBER_ADAPTERS, ""),
        edit(trs, &tag_only_adapters, ""),
        edit(trs, inline, inline),
    ];
    let (code, said) = compare(&spec, &edits);
    assert_eq!(code, Some(0), "{said}");
    assert!(
        said.lines()
            .any(|line| line.contains(trs) && line.ends_with(" nested-discriminator-flat-wire")),
        "{trs}: not applied:\n{said}"
    );
    assert_unrelated_difference_reported(&spec, &edits, edit(trs, inline, "    value: TrsName\n"));
}

/// PACER's `date` and `requestedDate`: date-time query parameters the document
/// bounds to the 25 characters of an offset spelling, beside unbounded ones.
const LENGTH_BOUNDED_DATETIME_QUERIES: &str =
    include_str!("output_length_bounded_datetime_queries.yml");

#[test]
fn a_length_bounded_datetime_query_keeps_its_utc_offset_as_a_catalogued_departure() {
    let raw = "src/fern/raw_client.py";
    let offset = ".replace(\"Z\", \"+00:00\")";
    // The unbounded parameters keep the runtime's `Z` on both sides.
    let (at, seen) = (
        "\"at\": serialize_datetime(at),",
        "\"seen\": serialize_datetime(seen) if seen",
    );
    let edits = [
        edit(
            raw,
            &format!("\"until\": serialize_datetime(until){offset},"),
            "\"until\": serialize_datetime(until),",
        ),
        edit(
            raw,
            &format!("\"since\": serialize_datetime(since){offset} if since"),
            "\"since\": serialize_datetime(since) if since",
        ),
        // ruff wraps the longer entry inside the call, where the pair's own
        // wraps at its conditional.
        edit(
            raw,
            "serialize_datetime(last_seen_by_any_registered_visitor).replace(\n                    \
             \"Z\", \"+00:00\"\n                )\n",
            "serialize_datetime(last_seen_by_any_registered_visitor)\n",
        ),
        edit(raw, at, at),
        edit(raw, seen, seen),
    ];
    let (code, said) = compare(LENGTH_BOUNDED_DATETIME_QUERIES, &edits);
    assert_eq!(code, Some(0), "{said}");
    assert!(
        said.lines()
            .any(|line| line.contains(raw)
                && line.ends_with(" length-bounded-datetime-query-offset")),
        "not applied:\n{said}"
    );
    // The offset on an unbounded parameter is no departure.
    assert_unrelated_difference_reported(
        LENGTH_BOUNDED_DATETIME_QUERIES,
        &edits,
        edit(raw, at, &format!("\"at\": serialize_datetime(at){offset},")),
    );
}

sdk_env_full_schema!("gap_ledger_departures_c2.rs";
    a_nullable_path_parameter_stays_required_as_a_catalogued_departure,
    an_unrequired_typeless_object_body_stays_optional_as_a_catalogued_departure,
    a_nullable_map_keeps_its_declared_values_as_a_catalogued_departure,
    a_typeless_nested_map_keeps_its_value_type_as_a_catalogued_departure,
    a_sole_reference_members_description_is_kept_as_a_catalogued_departure,
    a_summary_named_methods_identifier_is_kept_in_the_reference_as_a_catalogued_departure,
    a_nested_union_list_padded_to_its_length_is_the_array_length_departure,
    // Known defect, emitted by the certified pair too: a multipart date-time part is sent JSON-quoted.
    a_multipart_datetime_example_composes_with_the_required_file_argument [
        "POST /assets": "is not a 'date-time'",
    ],
    // Known defect, emitted by the certified pair too: a multipart date-time part is sent JSON-quoted.
    a_multipart_datetime_example_is_kept_in_a_wrapped_docstring_call [
        "POST /assets": "is not a 'date-time'",
    ],
    // Known defect, emitted by the certified pair too: a multipart date-time part is sent JSON-quoted.
    a_multipart_datetime_example_its_own_pattern_rejects_is_not_the_departure [
        "POST /assets": "is not a 'date-time'",
    ],
    // Known defect, crozier's alone (`form-object-field-exploded`): a urlencoded object field is sent exploded, so its own name is missing.
    a_flattened_urlencoded_forms_reference_rows_are_the_request_alias_departure [
        "POST /forms/url-encoded": "'data' is a required property",
    ],
    an_inline_members_required_override_stays_required_as_a_catalogued_departure,
    an_array_item_union_with_no_declared_mapping_target_keeps_its_members_fields,
    an_array_item_union_whose_members_miss_its_mapping_tags_stays_a_plain_union,
    an_inline_property_unions_undeclared_mapping_target_keeps_its_members_fields,
    a_nullable_tagged_member_keeps_the_pairs_wrapper_with_a_flat_wire,
    a_nullable_tagged_member_requiring_only_its_tag_keeps_the_flat_wire_departure,
    a_length_bounded_datetime_query_keeps_its_utc_offset_as_a_catalogued_departure,
);
