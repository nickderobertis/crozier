//! The `allof` group of output differences the spec-pool witness search found
//! between crozier and the certified pair (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) in real-world documents: `allOf` merging, request
//! body fields, required promotion and union variant merging. Each cause is
//! driven through the compiled binary over one small document written for its
//! shape, in both enum modes, asserting what the pair writes for that shape.

use std::path::{Path, PathBuf};

use super::crozier;

/// Generate `spec` in `mode` into `dir/out-{mode}`, asserting success.
fn generate(dir: &Path, spec: &str, mode: &str) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec).expect("write spec");
    let out = dir.join(format!("out-{mode}"));
    crozier()
        .current_dir(dir)
        .args(["generate", "python", "--spec", "openapi.yml", "--output"])
        .arg(&out)
        .args(["--package-name", "fern", "--enum-type", mode, "--no-config"])
        .assert()
        .success();
    out
}

fn read(root: &Path, rel: &str) -> String {
    std::fs::read_to_string(root.join(rel)).unwrap_or_else(|error| panic!("{rel}: {error}"))
}

/// Generate `spec` in both enum modes, handing each output root to `check`.
fn in_both_modes(spec: &str, check: impl Fn(&Path)) {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        check(&generate(dir.path(), spec, mode));
    }
}

/// Waves' `POST /utils/script/evaluate` answers its `400` with `allOf: [$ref
/// ApiError]` beside an `example`, where every other operation's `400` names
/// `ApiError` directly. Fern converts the sole `allOf` element in its place, so
/// every `400` agrees and the class is typed with the component; crozier
/// hoisted a `BadRequestErrorBody` alias and, seeing two body types, typed the
/// class `typing.Any`.
const SINGLE_REF_ALLOF_ERROR_BODY: &str = "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /entries:
    get:
      operationId: listEntries
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
        '400': {$ref: '#/components/responses/BadRequest'}
  /entries/evaluate:
    post:
      operationId: evaluateEntry
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
        '400':
          description: Conflicting request
          content:
            application/json:
              schema:
                allOf:
                  - $ref: '#/components/schemas/Problem'
                example: {code: 198, message: conflicting}
components:
  responses:
    BadRequest:
      description: Bad request
      content:
        application/json:
          schema: {$ref: '#/components/schemas/Problem'}
  schemas:
    Problem:
      type: object
      properties:
        code: {type: integer}
        message: {type: string}
";

#[test]
fn a_single_ref_allof_error_body_types_the_class_with_its_component() {
    in_both_modes(SINGLE_REF_ALLOF_ERROR_BODY, |out| {
        let error = read(out, "src/fern/errors/bad_request_error.py");
        assert!(
            error.contains("from ..types.problem import Problem")
                && error.contains("def __init__(self, body: Problem,"),
            "{error}"
        );
        let raw = read(out, "src/fern/raw_client.py");
        assert_eq!(
            raw.matches("type_=Problem,").count(),
            4,
            "every 400 of both operations, sync and async, parses Problem:\n{raw}"
        );
        assert!(
            !out.join("src/fern/types/bad_request_error_body.py")
                .exists(),
            "no BadRequestErrorBody alias is hoisted"
        );
        let types = read(out, "src/fern/types/__init__.py");
        assert!(!types.contains("BadRequestErrorBody"), "{types}");
    });
}

/// The same `400` with an inline member of its own beside the `$ref` is an
/// object of its own: it is hoisted, and the class falls back to `Any` since
/// the two bodies differ.
#[test]
fn an_error_body_extending_its_ref_keeps_its_own_hoisted_body() {
    let spec = SINGLE_REF_ALLOF_ERROR_BODY.replace(
        "                  - $ref: '#/components/schemas/Problem'\n",
        "                  - $ref: '#/components/schemas/Problem'\n                  \
         - {type: object, properties: {hint: {type: string}}}\n",
    );
    in_both_modes(&spec, |out| {
        let error = read(out, "src/fern/errors/bad_request_error.py");
        assert!(
            error.contains("def __init__(self, body: typing.Any,"),
            "{error}"
        );
        let body = read(out, "src/fern/types/bad_request_error_body.py");
        assert!(body.contains("hint: typing.Optional[str] = None"), "{body}");
    });
}

/// PeerTube's `VideoChannelCreate` is `allOf: [$ref VideoChannel, {properties:
/// {name}}]` and requires `displayName`, which `VideoChannel` leaves optional,
/// so Fern inlines the parent and drops its `readOnly` properties from the
/// request; `VideoChannelUpdate` only adds a property, extends `VideoChannel`,
/// and its method keeps them.
const ALLOF_PARENT_READ_ONLY: &str = "\
openapi: 3.0.3
info: {title: Channels, version: \"1\"}
paths:
  /channels:
    post:
      operationId: addChannel
      requestBody:
        content:
          application/json:
            schema: {$ref: '#/components/schemas/ChannelCreate'}
      responses:
        '204': {description: created}
  /channels/{handle}:
    put:
      operationId: putChannel
      parameters:
        - {name: handle, in: path, required: true, schema: {type: string}}
      requestBody:
        content:
          application/json:
            schema: {$ref: '#/components/schemas/ChannelUpdate'}
      responses:
        '204': {description: updated}
components:
  schemas:
    Channel:
      properties:
        displayName: {type: string}
        support: {type: string}
        id: {type: integer, readOnly: true}
        updatedAt: {type: string, format: date-time, readOnly: true}
    ChannelCreate:
      allOf:
        - $ref: '#/components/schemas/Channel'
        - properties:
            name: {type: string}
      required: [name, displayName]
    ChannelUpdate:
      allOf:
        - $ref: '#/components/schemas/Channel'
        - properties:
            bulkUpdate: {type: boolean}
";

#[test]
fn an_inlined_allof_parent_drops_its_read_only_fields_from_the_request() {
    in_both_modes(ALLOF_PARENT_READ_ONLY, |out| {
        let client = read(out, "src/fern/client.py");
        let add = method_signature(&client, "def add_channel(");
        assert_eq!(
            add,
            [
                "display_name: str",
                "name: str",
                "support: typing.Optional[str] = OMIT"
            ],
            "{client}"
        );
        // The extended parent keeps its read-only fields as arguments.
        let put = method_signature(&client, "def put_channel(");
        assert!(
            put.iter()
                .any(|argument| argument == "id: typing.Optional[int] = OMIT")
                && put
                    .iter()
                    .any(|argument| argument == "updated_at: typing.Optional[dt.datetime] = OMIT"),
            "{put:?}"
        );
    });
}

/// The keyword arguments of the first method `opener` starts, between `*,`
/// and `request_options`.
fn method_signature(source: &str, opener: &str) -> Vec<String> {
    let start = source
        .find(opener)
        .unwrap_or_else(|| panic!("no `{opener}` in:\n{source}"));
    source[start..]
        .lines()
        .skip_while(|line| line.trim() != "*,")
        .skip(1)
        .map(str::trim)
        .take_while(|line| !line.starts_with("request_options"))
        .map(|line| line.trim_end_matches(',').to_string())
        .collect()
}

/// OpenMeter's `CustomPlanInput` is `{type: object, description, allOf:
/// [{description, required, properties}]}`; Fern converts the sole inline
/// element in the schema's place, and the element's description documents the
/// model.
const SOLE_INLINE_ALLOF_DESCRIPTION: &str = "\
openapi: 3.0.3
info: {title: Plans, version: \"1\"}
paths:
  /plans:
    get:
      operationId: getPlan
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/PlanInput'}
components:
  schemas:
    PlanInput:
      type: object
      description: Plan input without key and version.
      allOf:
        - type: object
          description: The template for omitting properties.
          required: [name]
          properties:
            name: {type: string}
";

#[test]
fn a_sole_inline_allof_element_documents_the_model_over_its_own_description() {
    in_both_modes(SOLE_INLINE_ALLOF_DESCRIPTION, |out| {
        let model = read(out, "src/fern/types/plan_input.py");
        assert!(
            model.contains("class PlanInput(UniversalBaseModel):\n    \"\"\"\n    The template for omitting properties.\n    \"\"\""),
            "{model}"
        );
        assert!(!model.contains("without key and version"), "{model}");
    });
    // With no description on the element, the schema's own still documents it.
    let undescribed = SOLE_INLINE_ALLOF_DESCRIPTION.replace(
        "          description: The template for omitting properties.\n",
        "",
    );
    in_both_modes(&undescribed, |out| {
        let model = read(out, "src/fern/types/plan_input.py");
        assert!(
            model.contains("Plan input without key and version."),
            "{model}"
        );
    });
}

/// freee requires `business: {allOf: [$ref Business], nullable: false}` over a
/// `nullable: true` `Business`, on a plain model and on a discriminated union's
/// flattened variant; Fern makes both fields optional, as it does a plain
/// `$ref` to a nullable component.
const REQUIRED_SOLE_ALLOF_NULLABLE_TARGET: &str = "\
openapi: 3.0.3
info: {title: Receipts, version: \"1\"}
paths:
  /receipts:
    get:
      operationId: getReceipt
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Receipt'}
  /budgets:
    get:
      operationId: getBudget
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Budget'}
components:
  schemas:
    Business:
      type: object
      nullable: true
      properties:
        id: {type: string}
    Tax:
      type: object
      nullable: true
      properties:
        rate: {type: number}
    Plain:
      type: object
      properties:
        id: {type: string}
    Receipt:
      type: object
      required: [id, business, owner]
      properties:
        id: {type: string}
        business:
          allOf: [{$ref: '#/components/schemas/Business'}]
          nullable: false
        owner:
          allOf: [{$ref: '#/components/schemas/Plain'}]
    Budget:
      oneOf:
        - $ref: '#/components/schemas/ProcurementBudget'
        - $ref: '#/components/schemas/BasicBudget'
      discriminator:
        propertyName: type
        mapping:
          procurement: '#/components/schemas/ProcurementBudget'
          basic: '#/components/schemas/BasicBudget'
    ProcurementBudget:
      type: object
      required: [type, tax]
      properties:
        type: {type: string, enum: [procurement]}
        tax:
          description: Tax division
          allOf: [{$ref: '#/components/schemas/Tax'}]
    BasicBudget:
      type: object
      required: [type]
      properties:
        type: {type: string, enum: [basic]}
";

#[test]
fn a_required_sole_allof_ref_to_a_nullable_component_is_optional() {
    in_both_modes(REQUIRED_SOLE_ALLOF_NULLABLE_TARGET, |out| {
        let receipt = read(out, "src/fern/types/receipt.py");
        assert!(
            receipt.contains("    business: typing.Optional[Business] = None\n"),
            "{receipt}"
        );
        // A target that does not accept null keeps the field required.
        assert!(receipt.contains("    owner: Plain\n"), "{receipt}");
        let budget = read(out, "src/fern/types/budget.py");
        assert!(
            budget.contains("    tax: typing.Optional[Tax] = None\n"),
            "{budget}"
        );
    });
}
