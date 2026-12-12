//! The certified-pair gap ledger's `output` rows (`spike-gap-ledger`, Fern CLI
//! 5.216.0 / fern-python-sdk 5.42.0) where crozier now writes what the pair
//! writes: nullable bodies and their content type, nullable maps, aliases and
//! path parameters, schemaless and format-only parameters, bracketed operation
//! ids, a `core` group and a `self` component, reference headings, a long
//! streaming call's docstring, typeless aliases, empty-schema responses and
//! `text/plain` error unions. Each journey drives the compiled binary over one
//! small document written for its shape.

use std::path::{Path, PathBuf};

use super::crozier;

/// Generate `spec` (named `name`) as python-enums into `dir/out-{name}`.
fn generate(dir: &Path, name: &str, spec: &str) -> PathBuf {
    std::fs::write(dir.join(name), spec).expect("write spec");
    let out = dir.join(format!("out-{name}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", name, "--output"])
        .arg(&out)
        .args([
            "--package-name",
            "fern",
            "--enum-type",
            "python-enums",
            "--no-config",
        ])
        .assert()
        .success();
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// The code of a generated module, its `#` header lines dropped.
fn code(root: &Path, rel: &str) -> String {
    read(root, rel)
        .lines()
        .filter(|line| !line.starts_with('#'))
        .collect::<Vec<_>>()
        .join("\n")
}

/// The text of `method`'s body in `source`, from its `def` to the next `def`.
fn method_body<'a>(source: &'a str, method: &str) -> &'a str {
    let start = source
        .find(&format!("def {method}("))
        .unwrap_or_else(|| panic!("no `def {method}(` in\n{source}"));
    let rest = &source[start..];
    let end = rest[4..].find("    def ").map_or(rest.len(), |at| at + 4);
    &rest[..end]
}

/// Every method name `client.py` defines.
fn defined_methods(client: &str) -> Vec<String> {
    client
        .lines()
        .filter_map(|line| {
            let line = line.trim_start();
            let line = line.strip_prefix("async ").unwrap_or(line);
            line.strip_prefix("def ")
                .and_then(|rest| rest.split_once('('))
                .map(|(name, _)| name.to_string())
        })
        .collect()
}

/// Shapes one document can hold: a schemaless path parameter, an empty-schema
/// JSON success beside a `204`, a bracketed operation id, a declared and an
/// undeclared spelling of one tag, a `format: string` array, a nullable
/// `anyOf` body with a free-form object and a `null` member, a nested array of
/// nullable unions, and a component named `self`.
const MISC: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
tags:
  - name: notification-configurations
paths:
  /products/{id}:
    get:
      operationId: get_product_by_id
      parameters:
        - {name: id, in: path, required: true, description: ID of the product, example: 1}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/self'}
  /plans/{id}/json-output-redacted:
    get:
      operationId: getPlanJSONOutputRedacted
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      responses:
        '200':
          description: inline
          content:
            application/json: {}
        '204': {description: not yet}
        '307': {description: redirect}
  /api/chat/schema/tool-responses:
    get:
      operationId: "getV2[dummy] tool response type export for codegen"
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                anyOf:
                  - {$ref: '#/components/schemas/self'}
                  - {$ref: '#/components/schemas/Cell'}
  /projects/{project_id}/notification-configurations:
    get:
      operationId: listProjectNotificationConfigurations
      tags: [Notification Configurations]
      parameters:
        - {name: project_id, in: path, required: true, schema: {type: string}}
      responses:
        '204': {description: ok}
  /workspaces/{workspace_id}/notification-configurations:
    get:
      operationId: listWorkspaceNotificationConfigurations
      tags: [notification-configurations]
      parameters:
        - {name: workspace_id, in: path, required: true, schema: {type: string}}
      responses:
        '204': {description: ok}
  /metadata:
    get:
      operationId: metadata
      parameters:
        - name: _elements
          in: query
          schema: {type: array, format: string, items: {format: string}}
      responses:
        '204': {description: ok}
  /import/{provider_id}:
    put:
      operationId: import_provider
      parameters:
        - {name: provider_id, in: path, required: true, schema: {type: string}}
      requestBody:
        content:
          application/json:
            schema:
              title: Data
              anyOf:
                - {$ref: '#/components/schemas/self'}
                - {$ref: '#/components/schemas/Cell'}
                - {type: object, additionalProperties: true}
                - {type: 'null'}
      responses:
        '204': {description: ok}
components:
  schemas:
    self:
      type: object
      properties:
        href: {type: string}
    Cell:
      type: object
      properties:
        data:
          type: array
          items:
            type: array
            items:
              nullable: true
              anyOf:
                - {type: string}
                - {type: integer}
                - {type: boolean}
"#;

/// Rows `schemaless-path-param-type` (go-httputil), `format-only-array-items-type`
/// (HL7 NZ) and `empty-schema-response-optional-any` (HCP Terraform): a path
/// parameter with no schema is `str`, `format: string` items are `str`, and a
/// schemaless JSON success beside a `204` is `Optional[Any]` — in the
/// signatures and in the reference that documents them.
#[test]
fn schemaless_and_format_only_shapes_type_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "misc.yml", MISC);
    let client = read(&out, "src/fern/client.py");
    assert!(
        client.contains(
            "def get_product_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Self:"
        ),
        "{client}"
    );
    assert!(
        client
            .contains("elements: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,"),
        "{client}"
    );
    let plan = method_body(&client, "get_plan_json_output_redacted");
    assert!(plan.contains(") -> typing.Optional[typing.Any]:"), "{plan}");
    let raw = read(&out, "src/fern/raw_client.py");
    let raw_plan = method_body(&raw, "get_plan_json_output_redacted");
    assert!(
        raw_plan.contains(") -> HttpResponse[typing.Optional[typing.Any]]:"),
        "{raw_plan}"
    );
    // The reference documents the same types.
    let reference = read(&out, "reference.md");
    assert!(reference.contains("**id:** `str`"), "{reference}");
    assert!(
        reference.contains("-> typing.Optional[typing.Any]</code>"),
        "{reference}"
    );
    assert!(
        reference
            .contains("**elements:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]`"),
        "{reference}"
    );
}

/// Rows `bracket-operation-id-method-name` and `bracket-operation-id-type-name`
/// (AutoGPT): square brackets break words in a method name and in the type it
/// names, and the reference documents the method the client defines.
#[test]
fn a_bracketed_operation_id_names_its_method_and_response_without_brackets() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "misc.yml", MISC);
    let client = read(&out, "src/fern/client.py");
    assert!(
        client.contains("def get_v2dummy_tool_response_type_export_for_codegen("),
        "{client}"
    );
    assert!(code(
        &out,
        "src/fern/types/get_v2dummy_tool_response_type_export_for_codegen_response.py"
    )
    .contains("GetV2DummyToolResponseTypeExportForCodegenResponse = typing.Union[Self, Cell]"),);
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains("client.get_v2dummy_tool_response_type_export_for_codegen()"),
        "{reference}"
    );
    let methods = defined_methods(&client);
    for line in reference.lines().filter(|line| line.starts_with("client.")) {
        let called = line["client.".len()..]
            .split('(')
            .next()
            .unwrap_or_default();
        // A group's calls are checked against its own client.
        if called.contains('.') {
            continue;
        }
        assert!(
            methods.iter().any(|method| method == called),
            "the reference calls `{called}`, which client.py does not define"
        );
    }
}

/// Row `reference-heading-mixed-tag-spelling` (HCP Terraform): one group filed
/// under an undeclared and a declared spelling of its tag is headed by the
/// declared one, and the section documents the group's methods.
#[test]
fn a_group_spelled_two_ways_is_headed_by_its_declared_tag() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "misc.yml", MISC);
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains("\n## notification-configurations\n"),
        "{reference}"
    );
    assert!(
        !reference.contains("## NotificationConfigurations"),
        "{reference}"
    );
    let section = reference
        .split("\n## notification-configurations\n")
        .nth(1)
        .expect("the section");
    let client = read(&out, "src/fern/notification_configurations/client.py");
    let methods = defined_methods(&client);
    for method in [
        "list_project_notification_configurations",
        "list_workspace_notification_configurations",
    ] {
        assert!(methods.iter().any(|defined| defined == method), "{client}");
        assert!(
            section.contains(&format!("client.notification_configurations.{method}(")),
            "{section}"
        );
    }
}

/// Rows `self-schema-module-escape` (HCP Terraform),
/// `nullable-anyof-free-form-object-null-member-any` (DV-EOS) and
/// `nullable-anyof-array-item-dropped` (Resistant AI): the `self` component
/// lives in `self_.py`; a body union's `null` member is the optional argument,
/// not a `typing.Any` member; a `nullable` beside a nested item's alternatives
/// makes the cell optional.
#[test]
fn self_module_null_body_member_and_nullable_cells_match_the_pair() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "misc.yml", MISC);
    assert!(out.join("src/fern/types/self_.py").is_file());
    assert!(!out.join("src/fern/types/self.py").exists());
    let types = read(&out, "src/fern/types/__init__.py");
    assert!(types.contains("    from .self_ import Self\n"), "{types}");
    assert!(types.contains("\"Self\": \".self_\""), "{types}");
    let body = code(&out, "src/fern/types/import_provider_request_body.py");
    assert!(
        body.contains(
            "ImportProviderRequestBody = typing.Union[Self, Cell, typing.Dict[str, typing.Any]]\n"
        ) || body.ends_with(
            "ImportProviderRequestBody = typing.Union[Self, Cell, typing.Dict[str, typing.Any]]"
        ),
        "{body}"
    );
    let client = read(&out, "src/fern/client.py");
    assert!(
        client.contains("request: typing.Optional[ImportProviderRequestBody] = None,"),
        "{client}"
    );
    let cell = read(&out, "src/fern/types/cell.py");
    assert!(
        cell.contains(
            "data: typing.Optional[typing.List[typing.List[typing.Optional[CellDataItemItem]]]] = None"
        ),
        "{cell}"
    );
}

/// A nullable path-parameter alias, typeless aliases and a nullable map.
const ALIASES: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /v1/capabilities/{capability_id}:
    get:
      operationId: get_capability
      parameters:
        - name: capability_id
          in: path
          required: true
          description: The ID or semantic ID of the capability
          schema: {$ref: '#/components/schemas/Capability_Id'}
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Holder'}
components:
  schemas:
    Capability_Id:
      anyOf:
        - {format: uuid, nullable: true, type: string}
        - {nullable: true, type: string}
      description: The ID or semantic ID of the capability
      title: Capability Id
    Query_value:
      anyOf: [{}, {}, {items: {}}]
    Hops:
      anyOf: [{}, {}]
      title: Hops
    VectorStoreFileAttributes:
      type: object
      nullable: true
      additionalProperties:
        oneOf:
          - {type: string}
          - {type: number}
          - {type: boolean}
    Holder:
      type: object
      properties:
        query:
          type: object
          additionalProperties: {$ref: '#/components/schemas/Query_value'}
        hops: {$ref: '#/components/schemas/Hops'}
        attributes: {$ref: '#/components/schemas/VectorStoreFileAttributes'}
"#;

/// Rows `nullable-anyof-path-param-alias` (corax),
/// `all-typeless-anyof-component-alias-name` (goyeti) and
/// `nullable-map-alias-optional` (the OpenAI spec): alternatives nullable alike
/// collapse to the pair's `…One` alias and the path argument naming it is
/// `Optional`; typeless alternatives collapse to `Any` under the last member's
/// index; a nullable map is optional, values included.
#[test]
fn collapsed_and_nullable_aliases_are_named_and_typed_as_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "aliases.yml", ALIASES);
    for (module, line) in [
        ("capability_id_one", "CapabilityIdOne = typing.Optional[str]"),
        ("query_value_two", "QueryValueTwo = typing.Any"),
        ("hops_one", "HopsOne = typing.Any"),
        (
            "vector_store_file_attributes",
            "VectorStoreFileAttributes = typing.Optional[typing.Dict[str, typing.Optional[VectorStoreFileAttributesValue]]]",
        ),
    ] {
        let alias = code(&out, &format!("src/fern/types/{module}.py"));
        assert!(alias.contains(line), "{module}: {alias}");
    }
    for gone in ["capability_id", "query_value", "hops"] {
        assert!(
            !out.join(format!("src/fern/types/{gone}.py")).exists(),
            "{gone}.py"
        );
    }
    let client = read(&out, "src/fern/client.py");
    assert!(
        client.contains("capability_id: typing.Optional[CapabilityIdOne],"),
        "{client}"
    );
    let holder = read(&out, "src/fern/types/holder.py");
    assert!(
        holder.contains("query: typing.Optional[typing.Dict[str, QueryValueTwo]] = None"),
        "{holder}"
    );
    assert!(
        holder.contains("hops: typing.Optional[HopsOne] = None"),
        "{holder}"
    );
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains("**capability_id:** `typing.Optional[CapabilityIdOne]`"),
        "{reference}"
    );
}

/// Optional nullable `anyOf: [$ref, null]` bodies titled as FastAPI titles
/// them, one beside a path parameter.
const NULLABLE_BODIES: &str = r#"openapi: 3.1.0
info: {title: T, version: "1"}
paths:
  /sessions:
    post:
      operationId: create_session
      tags: [sessions]
      requestBody:
        content:
          application/json:
            schema:
              title: Body
              anyOf:
                - $ref: '#/components/schemas/CreateSessionRequest'
                - type: 'null'
      responses:
        '204': {description: ok}
  /sessions/{id}/title:
    post:
      operationId: generate_title
      tags: [sessions]
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        content:
          application/json:
            schema:
              title: Body
              anyOf:
                - $ref: '#/components/schemas/CreateSessionRequest'
                - type: 'null'
      responses:
        '204': {description: ok}
components:
  schemas:
    CreateSessionRequest:
      type: object
      properties: {name: {type: string}}
"#;

/// Rows `optional-nullable-body-content-type` (AutoGPT) and
/// `nullable-anyof-body-content-type-header` / `nullable-optional-body-content-type-header`
/// (pythinker, reachy_mini, idun, lemma ×2): an optional `anyOf: [$ref, null]`
/// JSON body leaves its content type to httpx, as the pair does, while one
/// beside a path parameter still names it.
#[test]
fn an_optional_nullable_ref_body_sends_no_explicit_content_type() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", NULLABLE_BODIES);
    let raw = read(&out, "src/fern/sessions/raw_client.py");
    let create = method_body(&raw, "create_session");
    assert!(
        create.contains("annotation=typing.Optional[CreateSessionRequest], direction=\"write\""),
        "{create}"
    );
    assert!(!create.contains("content-type"), "{create}");
    let title = method_body(&raw, "generate_title");
    assert!(
        title.contains("\"content-type\": \"application/json\","),
        "{title}"
    );
    // Both the sync and the async client agree.
    assert_eq!(
        raw.matches("\"content-type\": \"application/json\",")
            .count(),
        2,
        "{raw}"
    );
}

/// An array of inline objects as a `deepObject` query parameter.
const DEEP_OBJECT_FILTER: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /evals/{id}/outcomes:
    get:
      operationId: listOutcomes
      tags: [evals]
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
        - name: filter
          in: query
          style: deepObject
          explode: true
          required: false
          description: Filter outcomes.
          schema:
            type: array
            items:
              type: object
              properties:
                status: {type: string, enum: [passed, failed], description: Filter by status.}
                level: {type: string, enum: [advisory, mandatory]}
      responses:
        '204': {description: ok}
"#;

/// Row `deepobject-array-filter-item-model` (HCP Terraform): the array's inline
/// object is the model `{Ctx}Request{Param}Item` with its enums, and the value
/// is converted against it.
#[test]
fn a_query_array_of_inline_objects_names_its_item_model() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "deep.yml", DEEP_OBJECT_FILTER);
    let item = read(
        &out,
        "src/fern/evals/types/list_outcomes_request_filter_item.py",
    );
    assert!(
        item.contains("class ListOutcomesRequestFilterItem(UniversalBaseModel):"),
        "{item}"
    );
    assert!(
        item.contains("status: typing.Optional[ListOutcomesRequestFilterItemStatus]"),
        "{item}"
    );
    assert!(
        item.contains("level: typing.Optional[ListOutcomesRequestFilterItemLevel] = None"),
        "{item}"
    );
    let status = read(
        &out,
        "src/fern/evals/types/list_outcomes_request_filter_item_status.py",
    );
    assert!(
        status.contains("class ListOutcomesRequestFilterItemStatus(enum.StrEnum):"),
        "{status}"
    );
    let raw = read(&out, "src/fern/evals/raw_client.py");
    assert!(
        raw.contains(
            "object_=filter, annotation=ListOutcomesRequestFilterItem, direction=\"write\""
        ),
        "{raw}"
    );
    let client = read(&out, "src/fern/evals/client.py");
    let documented = "filter : typing.Optional[typing.Union[ListOutcomesRequestFilterItem, typing.Sequence[ListOutcomesRequestFilterItem]]]";
    assert!(client.contains(documented), "{client}");
    let reference = read(&out, "reference.md");
    assert!(
        reference.contains(
            "**filter:** `typing.Optional[typing.Union[ListOutcomesRequestFilterItem, typing.Sequence[ListOutcomesRequestFilterItem]]]`"
        ),
        "{reference}"
    );
}

/// A group tagged `Core`, whose package is the runtime's own directory.
const CORE_TAG: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /api/core/operators:
    get:
      operationId: resolveAccessOperators
      tags: [Core]
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  operators:
                    type: array
                    items: {$ref: '#/components/schemas/OperatorMetadata'}
  /api/users:
    get:
      operationId: listUsers
      tags: [Users]
      responses:
        '204': {description: ok}
components:
  schemas:
    OperatorMetadata:
      type: object
      properties:
        name: {type: string}
"#;

/// Row `core-tag-collides-with-core-package` (Rebecca): the group's lazy loader
/// merges into the runtime's, so `fern.core` still exports every runtime name
/// beside the group's type, and the hoisted type imports the runtime as its
/// parent package.
#[test]
fn a_core_group_keeps_the_runtime_exports_beside_its_types() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "core.yml", CORE_TAG);
    let init = read(&out, "src/fern/core/__init__.py");
    assert!(
        init.contains(
            "if typing.TYPE_CHECKING:\n    from .types import ResolveAccessOperatorsResponse\n    from .api_error import ApiError\n"
        ),
        "{init}"
    );
    for entry in [
        "    \"RequestOptions\": \".request_options\",\n    \"ResolveAccessOperatorsResponse\": \".types\",\n    \"Rfc2822DateTime\": \".datetime_utils\",\n",
        "    \"RequestOptions\",\n    \"ResolveAccessOperatorsResponse\",\n    \"Rfc2822DateTime\",\n",
        "    \"UniversalBaseModel\",\n",
    ] {
        assert!(init.contains(entry), "{entry:?} in\n{init}");
    }
    let model = read(
        &out,
        "src/fern/core/types/resolve_access_operators_response.py",
    );
    assert!(
        model.contains(
            "from ...types.operator_metadata import OperatorMetadata\nfrom ..pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel\n"
        ),
        "{model}"
    );
    // The merged package imports, its runtime and its group type both resolve.
    let check = "import fern.core as c; c.ApiError; c.UniversalBaseModel; c.ResolveAccessOperatorsResponse; print(sorted(c.__all__) == c.__all__)";
    let python = super::runtime_python_env().expect("SDK runtime environment");
    let output = std::process::Command::new(python)
        .env("PYTHONPATH", out.join("src"))
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .args(["-c", check])
        .output()
        .expect("run python");
    assert!(output.status.success(), "{output:?}");
    assert_eq!(String::from_utf8_lossy(&output.stdout).trim(), "True");
}

/// A server-sent-events operation whose summary names a 96-character method.
const LONG_STREAM: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /api/events:
    get:
      tags: [System]
      summary: Server-Sent Events stream multiplexing every push event type over one connection (#735/#736)
      responses:
        "200":
          description: the stream
          content:
            text/event-stream:
              schema: { type: string }
"#;

/// Row `long-stream-call-docstring-wrap` (gaggiuino): a call with no
/// arguments that overflows the line is parenthesized onto its own line, as the
/// pair's docstring writes it, and names the method the client defines.
#[test]
fn an_overlong_argumentless_stream_call_is_parenthesized_in_its_docstring() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "stream.yml", LONG_STREAM);
    let client = read(&out, "src/fern/system/client.py");
    let method =
        "server_sent_events_stream_multiplexing_every_push_event_type_over_one_connection735736";
    assert!(
        defined_methods(&client).iter().any(|name| name == method),
        "{client}"
    );
    assert!(
        client.contains(&format!(
            "        response = (\n            client.system.{method}()\n        )\n        for chunk in response:\n"
        )),
        "{client}"
    );
}

/// `text/plain` error responses answering a union of two error schemas.
const TEXT_ERROR_UNIONS: &str = r#"openapi: 3.0.1
info: {title: T, version: "1"}
paths:
  /group/info/:
    get:
      operationId: groupInfo
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {type: object, properties: {id: {type: string}}}
        '400':
          description: invalid
          content:
            text/plain:
              schema:
                anyOf:
                  - $ref: '#/components/schemas/nullCharactersForbiddenError'
                  - $ref: '#/components/schemas/groupIdRequiredError'
        '403':
          description: forbidden
          content:
            text/plain:
              schema:
                anyOf:
                  - $ref: '#/components/schemas/publicKeyRequiredError'
                  - $ref: '#/components/schemas/publicKeyInvalidError'
components:
  schemas:
    nullCharactersForbiddenError: {type: string, default: Null characters are not allowed.}
    groupIdRequiredError: {type: string, default: group_id is required.}
    publicKeyRequiredError: {type: string, default: pub_key is required.}
    publicKeyInvalidError: {type: string, default: pub_key is invalid.}
"#;

/// Row `text-error-anyof-body-alias` (Uploadcare): a `text/plain` error union
/// declares the pair's exported `{Error}Body` alias, so the error class that
/// names it imports a module that exists.
#[test]
fn a_text_plain_error_union_declares_its_body_alias() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "errors.yml", TEXT_ERROR_UNIONS);
    for (module, line) in [
        (
            "bad_request_error_body",
            "BadRequestErrorBody = typing.Union[NullCharactersForbiddenError, GroupIdRequiredError]",
        ),
        (
            "forbidden_error_body",
            "ForbiddenErrorBody = typing.Union[PublicKeyRequiredError, PublicKeyInvalidError]",
        ),
    ] {
        let alias = code(&out, &format!("src/fern/types/{module}.py"));
        assert!(alias.contains(line), "{module}: {alias}");
    }
    let root = read(&out, "src/fern/__init__.py");
    assert!(
        root.contains("\"BadRequestErrorBody\": \".types\""),
        "{root}"
    );
    let python = super::runtime_python_env().expect("SDK runtime environment");
    let output = std::process::Command::new(python)
        .env("PYTHONPATH", out.join("src"))
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .args([
            "-c",
            "import fern.errors.bad_request_error, fern.errors.forbidden_error; from fern import BadRequestErrorBody, ForbiddenErrorBody",
        ])
        .output()
        .expect("run python");
    assert!(output.status.success(), "{output:?}");
}

/// Two string alternatives that render alike as array items (geoserver STAC),
/// an all-zero UUID enum member (Grace Server), a sequence written as a `oneOf`
/// member (Grace Server) and a unit spelled across a case boundary (Akkudoktor
/// EOS).
const SCALAR_SHAPES: &str = r#"openapi: 3.1.0
info: {title: T, version: "1"}
paths:
  /items:
    get:
      operationId: listItems
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Item'}
components:
  schemas:
    Item:
      type: object
      properties:
        extensions: {$ref: '#/components/schemas/stac_extensions'}
        sentinel: {$ref: '#/components/schemas/Sentinel'}
        unit: {$ref: '#/components/schemas/Unit'}
        result: {$ref: '#/components/schemas/Result'}
    stac_extensions:
      type: array
      items:
        anyOf:
          - {type: string, format: uri, title: Reference to a JSON Schema}
          - {type: string, title: Reference to a core extension}
    Sentinel:
      type: string
      enum: ["00000000-0000-0000-0000-000000000000"]
    Unit:
      type: string
      enum: [kW, kWh, W, 4-20 mA]
    Result:
      oneOf:
        - - $ref: '#/components/schemas/Unit'
        - - $ref: '#/components/schemas/Sentinel'
"#;

/// Row `deduped-scalar-item-union-wrapper` (geoserver STAC): plain string
/// alternatives that dedupe to one are that `str`, not a one-armed `Union`.
#[test]
fn deduped_scalar_item_alternatives_are_the_scalar() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "scalars.yml", SCALAR_SHAPES);
    let alias = code(&out, "src/fern/types/stac_extensions.py");
    assert!(
        alias.contains("\nStacExtensions = typing.List[str]"),
        "{alias}"
    );
}

/// Row `uuid-enum-zero-led-digit-run` (Grace Server): an all-zero UUID's
/// leading run reads as the number zero, so the member is `ZERO…`.
#[test]
fn an_all_zero_uuid_enum_member_is_spelled_zero() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "scalars.yml", SCALAR_SHAPES);
    let members = code(&out, "src/fern/types/sentinel.py");
    for line in [
        "    ZERO000000000000000000000000 = \"00000000-0000-0000-0000-000000000000\"",
        "    def visit(self, zero000000000000000000000000: typing.Callable[[], T_Result]) -> T_Result:",
    ] {
        assert!(members.contains(line), "{line:?} in\n{members}");
    }
}

/// Row `sequence-oneof-member-any` (Grace Server): a sequence written as a
/// `oneOf` member is an unconstrained `typing.Any`, as a boolean member is.
#[test]
fn a_sequence_composition_member_is_any() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "scalars.yml", SCALAR_SHAPES);
    let alias = code(&out, "src/fern/types/result_one.py");
    assert!(alias.contains("\nResultOne = typing.Any"), "{alias}");
}

/// Row `case-boundary-single-letter-enum-member` (Akkudoktor EOS): `kW` keeps
/// its case boundary as `kWh` does, but once the value has a separator the
/// letters join again (haas-seventilation's `4-20 mA` is the pair's `FOUR20MA`).
#[test]
fn single_letters_split_by_case_stay_apart_in_enum_members() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "scalars.yml", SCALAR_SHAPES);
    let members = code(&out, "src/fern/types/unit.py");
    for line in [
        "    K_W = \"kW\"",
        "    K_WH = \"kWh\"",
        "            return k_w()",
        "    FOUR20MA = \"4-20 mA\"",
    ] {
        assert!(members.contains(line), "{line:?} in\n{members}");
    }
}

/// A multipart upload with a date-time and a date part (immich), two
/// octet-stream JSON bodies written with 3.1's `contentMediaType` (one
/// described, one not) and two tags whose clients both export
/// `AsyncMessagesClient` (private-gpt).
const BODY_SHAPES: &str = r#"openapi: 3.1.0
info: {title: T, version: "1"}
paths:
  /assets:
    post:
      operationId: uploadAsset
      tags: [Assets]
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              required: [assetData, fileCreatedAt, takenOn]
              properties:
                assetData: {type: string, format: binary}
                fileCreatedAt: {type: string, format: date-time}
                takenOn: {type: string, format: date}
                deviceId: {type: string}
      responses:
        '204': {description: ok}
  /files/{key}:
    put:
      operationId: putFile
      tags: [Files]
      parameters:
        - {name: key, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: string
              contentMediaType: application/octet-stream
              description: Raw file bytes.
      responses:
        '204': {description: ok}
  /blobs:
    put:
      operationId: putBlob
      tags: [Blobs]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: string
              contentMediaType: application/octet-stream
      responses:
        '204': {description: ok}
  /messages:
    post:
      operationId: sendMessage
      tags: [Messages]
      responses:
        '204': {description: ok}
  /async-messages:
    post:
      operationId: sendAsyncMessage
      tags: [Async Messages]
      responses:
        '204': {description: ok}
"#;

/// Row `multipart-datetime-part-encoding` (immich): a date-time or date part
/// is encoded into `data=`, which httpx can send, rather than passed raw: a
/// date part JSON-encoded as the pair does, a date-time part as its text (the
/// `multipart-datetime-part-text` departure, #1082).
#[test]
fn a_multipart_datetime_part_is_json_encoded() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODY_SHAPES);
    let raw = read(&out, "src/fern/assets/raw_client.py");
    assert!(
        raw.contains("                \"fileCreatedAt\": jsonable_encoder(file_created_at),\n"),
        "{raw}"
    );
    assert!(
        raw.contains("                \"takenOn\": json.dumps(jsonable_encoder(taken_on)),\n"),
        "{raw}"
    );
    assert!(
        raw.contains("                \"deviceId\": device_id,\n"),
        "{raw}"
    );
}

/// Row `octet-stream-content-media-type-json-body-bytes` (private-gpt): a
/// string body whose `contentMediaType` is `application/octet-stream` is
/// `bytes` and sends its content-type header, as `format: binary` does, whether
/// or not the schema carries a description.
#[test]
fn an_octet_stream_content_media_type_body_is_bytes() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODY_SHAPES);
    let client = read(&out, "src/fern/files/client.py");
    let put = method_body(&client, "put_file");
    assert!(put.contains("*, request: bytes, request_options"), "{put}");
    assert!(put.contains("        request : bytes\n"), "{put}");
    let raw = read(&out, "src/fern/blobs/raw_client.py");
    let put = method_body(&raw, "put_blob");
    assert!(put.contains("*, request: bytes, request_options"), "{put}");
    assert!(
        put.contains(
            "            json=request,\n            headers={\n                \"content-type\": \"application/json\",\n            },\n"
        ),
        "{put}"
    );
}

/// Row `root-client-colliding-subclient-class-alias` (private-gpt): `messages`
/// and `async_messages` both export `AsyncMessagesClient`, so the root client
/// imports each under its module's alias and types each property with its own.
#[test]
fn colliding_sub_client_classes_are_aliased_in_the_root_client() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), "bodies.yml", BODY_SHAPES);
    let root = read(&out, "src/fern/client.py");
    for line in [
        "    from .async_messages.client import AsyncAsyncMessagesClient\n    from .async_messages.client import AsyncMessagesClient as async_messages_client_AsyncMessagesClient\n",
        "    from .messages.client import AsyncMessagesClient as messages_client_AsyncMessagesClient\n    from .messages.client import MessagesClient\n",
        "        self._async_messages: typing.Optional[async_messages_client_AsyncMessagesClient] = None\n",
        "        self._messages: typing.Optional[messages_client_AsyncMessagesClient] = None\n",
        "            self._messages = messages_client_AsyncMessagesClient(client_wrapper=self._client_wrapper)\n",
    ] {
        assert!(root.contains(line), "{line:?} in\n{root}");
    }
}

sdk_env_full_schema!("gap_ledger_output.rs";
    schemaless_and_format_only_shapes_type_as_the_pair_does,
    a_bracketed_operation_id_names_its_method_and_response_without_brackets,
    a_group_spelled_two_ways_is_headed_by_its_declared_tag,
    self_module_null_body_member_and_nullable_cells_match_the_pair,
    collapsed_and_nullable_aliases_are_named_and_typed_as_the_pair_does,
    an_optional_nullable_ref_body_sends_no_explicit_content_type,
    a_query_array_of_inline_objects_names_its_item_model,
    a_core_group_keeps_the_runtime_exports_beside_its_types,
    an_overlong_argumentless_stream_call_is_parenthesized_in_its_docstring,
    a_text_plain_error_union_declares_its_body_alias,
    deduped_scalar_item_alternatives_are_the_scalar,
    an_all_zero_uuid_enum_member_is_spelled_zero,
    a_sequence_composition_member_is_any,
    single_letters_split_by_case_stay_apart_in_enum_members,
    // Known defect, emitted by the certified pair too: a multipart date part is sent JSON-quoted.
    a_multipart_datetime_part_is_json_encoded [
        "POST /assets": "is not a 'date'",
    ],
    // Known defect, emitted by the certified pair too: a multipart date part is sent JSON-quoted.
    an_octet_stream_content_media_type_body_is_bytes [
        "POST /assets": "is not a 'date'",
    ],
    // Known defect, emitted by the certified pair too: a multipart date part is sent JSON-quoted.
    colliding_sub_client_classes_are_aliased_in_the_root_client [
        "POST /assets": "is not a 'date'",
    ],
);
