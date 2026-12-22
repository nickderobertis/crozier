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

/// freee's request bodies, each an inline `allOf` over a `WithCompanyId`
/// parent and a `*RequestBase` one:
/// - `BusinessCreateRequest`'s inline member declares no properties, only
///   `required: [name]` (freee's also closes it with `additionalProperties:
///   false`, which no request then satisfies); crozier read no body from it,
///   dropped
///   `create_business` and with it the whole `businesses` client.
/// - `CostBudgetCreateRequest`'s second parent is a discriminated `oneOf`;
///   crozier dropped `create_cost_budget` and the whole `cost_budgets`
///   client, where Fern takes the object parent's fields alone (a known Fern
///   bug crozier matches: the union's fields cannot be sent).
/// - `DeliveryCreateRequest` requires names its last parent declares, and
///   `SaleUpdateRequest` restates one of its parent's nullable properties as
///   non-nullable: Fern inlines the overridden parent after the body's own
///   fields (required-only names first, in `required` order) and lets the
///   extended `WithCompanyId` trail, where crozier kept `allOf` order.
const ALLOF_BODIES: &str = "\
openapi: 3.0.3
info: {title: Sales, version: \"1\"}
paths:
  /businesses:
    post:
      tags: [businesses]
      operationId: createBusiness
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - $ref: '#/components/schemas/BusinessBase'
                - type: object
                  required: [name]
      responses:
        '204': {description: created}
    get:
      tags: [businesses]
      operationId: listBusinesses
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /deliveries:
    post:
      tags: [deliveries]
      operationId: createDelivery
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - type: object
                  properties:
                    sales_order_id: {type: string}
                  required: [delivery_date, billing_partner_id, billing_method, lines]
                - $ref: '#/components/schemas/DeliveryBase'
      responses:
        '204': {description: created}
  /deliveries/{id}:
    patch:
      tags: [deliveries]
      operationId: updateDelivery
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - $ref: '#/components/schemas/DeliveryBase'
                - type: object
                  properties:
                    template_id: {type: integer, nullable: false, example: 7}
      responses:
        '204': {description: updated}
    put:
      tags: [deliveries]
      operationId: replaceDelivery
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - type: object
                  properties:
                    branch_no: {type: integer}
                - $ref: '#/components/schemas/DeliveryBase'
      responses:
        '204': {description: replaced}
  /budgets:
    get:
      tags: [budgets]
      operationId: listBudgets
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/BudgetDetail'}
components:
  schemas:
    WithCompanyId:
      type: object
      properties:
        company_id: {type: integer, example: 1}
      required: [company_id]
    BusinessBase:
      type: object
      properties:
        name: {type: string, example: Spring fair}
        code: {type: string}
    DeliveryBase:
      type: object
      properties:
        subject: {type: string}
        delivery_date: {type: string, format: date, example: '2025-04-01'}
        billing_method: {type: string, example: automatic}
        template_id: {type: integer, nullable: true}
        billing_partner_id: {type: integer, example: 1002}
        lines: {type: array, items: {type: string}, example: [a]}
    BudgetDetail:
      oneOf:
        - $ref: '#/components/schemas/ProcurementBudget'
        - $ref: '#/components/schemas/BasicBudget'
      discriminator:
        propertyName: type
        mapping:
          procurement: '#/components/schemas/ProcurementBudget'
          basic: '#/components/schemas/BasicBudget'
    BudgetBase:
      type: object
      properties:
        memo: {type: string}
        period_from: {type: string, format: date}
        period_to: {type: string, format: date}
    ProcurementBudget:
      allOf:
        - $ref: '#/components/schemas/BudgetBase'
        - type: object
          properties:
            type: {type: string, enum: [procurement]}
            quantity: {type: number}
          required: [type, period_to, quantity, period_from]
    BasicBudget:
      allOf:
        - $ref: '#/components/schemas/BudgetBase'
        - type: object
          properties:
            type: {type: string, enum: [basic]}
            amount: {type: integer}
          required: [type]
";

/// The keys of the `json={…}` the first method `opener` starts sends.
fn json_keys(source: &str, opener: &str) -> Vec<String> {
    let start = source
        .find(opener)
        .unwrap_or_else(|| panic!("no `{opener}` in:\n{source}"));
    source[start..]
        .lines()
        .skip_while(|line| line.trim() != "json={")
        .skip(1)
        .take_while(|line| line.trim() != "},")
        .filter_map(|line| {
            let key = line.trim().strip_prefix('"')?;
            Some(key[..key.find('"')?].to_string())
        })
        .collect()
}

/// The keyword names a call to `client.{call}(` passes in `source`, up to its
/// closing parenthesis.
fn call_arguments(source: &str, call: &str) -> Vec<String> {
    let call_at = source
        .find(&format!("client.{call}("))
        .unwrap_or_else(|| panic!("no call to `{call}` in:\n{source}"));
    let start = source[..call_at]
        .rfind('\n')
        .map_or(0, |newline| newline + 1);
    let indent = |line: &str| line.len() - line.trim_start().len();
    let mut lines = source[start..].lines();
    let opener = indent(lines.next().expect("the call's line"));
    lines
        .take_while(|line| line.trim() != ")" || indent(line) != opener)
        .filter(|line| indent(line) == opener + 4)
        .filter_map(|line| Some(line.trim().split_once('=')?.0.to_string()))
        .collect()
}

/// The parameters `reference.md` documents for `client.{call}(`, in order.
fn reference_parameters(reference: &str, call: &str) -> Vec<String> {
    let start = reference
        .find(&format!("client.{call}("))
        .unwrap_or_else(|| panic!("no `{call}` in reference.md"));
    reference[start..]
        .lines()
        .filter_map(|line| {
            line.strip_prefix("**")?
                .split_once(":**")
                .map(|(name, _)| name.to_string())
        })
        .take_while(|name| name != "request_options")
        .collect()
}

#[test]
fn a_required_only_allof_member_keeps_the_method_and_its_client() {
    in_both_modes(ALLOF_BODIES, |out| {
        let raw = read(out, "src/fern/businesses/raw_client.py");
        assert_eq!(
            method_signature(&raw, "def create_business("),
            [
                "name: str",
                "company_id: int",
                "code: typing.Optional[str] = OMIT"
            ],
            "{raw}"
        );
        assert_eq!(
            json_keys(&raw, "def create_business("),
            ["name", "code", "company_id"]
        );
        // The rest of the tag's client is kept with it.
        let client = read(out, "src/fern/businesses/client.py");
        assert!(client.contains("def list_businesses("), "{client}");
        let root = read(out, "src/fern/client.py");
        assert!(root.contains("def businesses(self)"), "{root}");
        // The reference documents the extended parent's field first.
        let reference = read(out, "reference.md");
        assert_eq!(
            reference_parameters(&reference, "businesses.create_business"),
            ["company_id", "name", "code"]
        );
        assert_eq!(
            call_arguments(&reference, "businesses.create_business"),
            ["company_id", "name"]
        );
    });
}

/// [`ALLOF_BODIES`] with a body composing `WithCompanyId` and the
/// discriminated `BudgetDetail`, freee's `CostBudgetCreateRequest`.
fn union_parent_body() -> String {
    ALLOF_BODIES.replace(
        "  /budgets:\n    get:\n",
        "  /budgets:
    post:
      tags: [budgets]
      operationId: createBudget
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - $ref: '#/components/schemas/BudgetDetail'
      responses:
        '204': {description: created}
    get:
",
    )
}

#[test]
fn a_union_allof_parent_lends_the_body_nothing() {
    let spec = union_parent_body();
    assert!(spec.contains("operationId: createBudget"), "{spec}");
    in_both_modes(&spec, |out| {
        let raw = read(out, "src/fern/budgets/raw_client.py");
        assert!(
            raw.contains(
                "def create_budget(\n        self, *, company_id: int, request_options: \
                 typing.Optional[RequestOptions] = None\n    )"
            ),
            "{raw}"
        );
        assert_eq!(json_keys(&raw, "def create_budget("), ["company_id"]);
        let client = read(out, "src/fern/budgets/client.py");
        assert!(client.contains("def list_budgets("), "{client}");
    });
}

#[test]
fn an_overridden_allof_parent_is_laid_out_after_the_bodys_own_fields() {
    in_both_modes(ALLOF_BODIES, |out| {
        let raw = read(out, "src/fern/deliveries/raw_client.py");
        // Required-only names in the `required` list's order, the inline
        // member's own property, the overridden parent's rest, then the
        // extended `WithCompanyId`.
        assert_eq!(
            json_keys(&raw, "def create_delivery("),
            [
                "delivery_date",
                "billing_partner_id",
                "billing_method",
                "lines",
                "sales_order_id",
                "subject",
                "template_id",
                "company_id"
            ]
        );
        assert_eq!(
            method_signature(&raw, "def create_delivery("),
            [
                "delivery_date: dt.date",
                "billing_partner_id: int",
                "billing_method: str",
                "lines: typing.Sequence[str]",
                "company_id: int",
                "sales_order_id: typing.Optional[str] = OMIT",
                "subject: typing.Optional[str] = OMIT",
                "template_id: typing.Optional[int] = OMIT"
            ]
        );
        // A restatement conflicting with the parent's property overrides it
        // too, and keeps its own place ahead of the parent's fields.
        assert_eq!(
            json_keys(&raw, "def update_delivery("),
            [
                "template_id",
                "subject",
                "delivery_date",
                "billing_method",
                "billing_partner_id",
                "lines",
                "company_id"
            ]
        );
        // A member adding an unrelated property overrides nothing: every
        // parent is extended, in `allOf` order, after the body's own field.
        assert_eq!(
            json_keys(&raw, "def replace_delivery("),
            [
                "branch_no",
                "company_id",
                "subject",
                "delivery_date",
                "billing_method",
                "template_id",
                "billing_partner_id",
                "lines"
            ]
        );
        // The docstring's worked call passes the overridden parent's fields in
        // its order, then the extended parent's; the reference passes the
        // extended parent's first, then the signature's.
        let client = read(out, "src/fern/deliveries/client.py");
        assert_eq!(
            call_arguments(&client, "deliveries.create_delivery"),
            [
                "delivery_date",
                "billing_method",
                "billing_partner_id",
                "lines",
                "company_id"
            ]
        );
        let reference = read(out, "reference.md");
        assert_eq!(
            call_arguments(&reference, "deliveries.create_delivery"),
            [
                "company_id",
                "delivery_date",
                "billing_partner_id",
                "billing_method",
                "lines"
            ]
        );
        assert_eq!(
            reference_parameters(&reference, "deliveries.update_delivery"),
            [
                "id",
                "company_id",
                "template_id",
                "subject",
                "delivery_date",
                "billing_method",
                "billing_partner_id",
                "lines"
            ]
        );
    });
}

#[test]
fn a_mapped_variant_takes_the_required_promotion_its_model_declares() {
    in_both_modes(ALLOF_BODIES, |out| {
        let union = read(out, "src/fern/types/budget_detail.py");
        assert!(
            union.contains(
                "class BudgetDetail_Procurement(UniversalBaseModel):\n    \
                 type: typing.Literal[\"procurement\"] = \"procurement\"\n    \
                 period_to: dt.date\n    period_from: dt.date\n    quantity: float\n    \
                 memo: typing.Optional[str] = None\n"
            ),
            "{union}"
        );
        // A variant whose member promotes nothing keeps its parents' fields.
        assert!(
            union.contains(
                "type: typing.Literal[\"basic\"] = \"basic\"\n    \
                 amount: typing.Optional[int] = None\n    memo: typing.Optional[str] = None\n"
            ),
            "{union}"
        );
    });
}

/// lqepoch's `NonNegativeDecimalString` is `allOf: [$ref ExactDecimalString,
/// {pattern}]` beside a description of its own; Fern documents the `str`
/// alias with the referenced scalar's description, and keeps its own only
/// when the target has none (measured at the certified pair on this shape).
const ALLOF_SCALAR_DESCRIPTION: &str = "\
openapi: 3.0.3
info: {title: Quotes, version: \"1\"}
paths:
  /quotes:
    get:
      operationId: getQuote
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  price: {$ref: '#/components/schemas/NonNegativeDecimal'}
                  tick: {$ref: '#/components/schemas/NarrowCode'}
components:
  schemas:
    ExactDecimal:
      type: string
      description: Exact decimal token encoded as a string.
    NonNegativeDecimal:
      allOf:
        - $ref: '#/components/schemas/ExactDecimal'
        - pattern: '^[0-9]+$'
      description: Exact non-negative decimal token.
    PlainCode:
      type: string
    NarrowCode:
      allOf:
        - $ref: '#/components/schemas/PlainCode'
        - pattern: '^[A-Z]+$'
      description: An upper-case code.
";

#[test]
fn an_annotated_scalar_allof_is_documented_by_its_target() {
    in_both_modes(ALLOF_SCALAR_DESCRIPTION, |out| {
        let alias = read(out, "src/fern/types/non_negative_decimal.py");
        assert!(
            alias.ends_with(
                "NonNegativeDecimal = str\n\"\"\"\nExact decimal token encoded as a string.\n\"\"\"\n"
            ),
            "{alias}"
        );
        let undescribed_target = read(out, "src/fern/types/narrow_code.py");
        assert!(
            undescribed_target.ends_with("NarrowCode = str\n\"\"\"\nAn upper-case code.\n\"\"\"\n"),
            "{undescribed_target}"
        );
    });
}

/// lqepoch's `PositiveDecimalString` constrains its scalar `$ref` through an
/// `anyOf` of patterns: `allOf: [$ref ExactDecimalString, {anyOf: [{pattern},
/// {pattern}]}]` beside a description of its own. The certified pair documents
/// it with the referenced scalar's description, as it does the plain-pattern
/// form (measured on this shape); whether the type is an alias or a subclass
/// is another cause's, so only the documentation is asserted.
const ALLOF_SCALAR_ANY_OF_DESCRIPTION: &str = "\
openapi: 3.0.3
info: {title: Quotes, version: \"1\"}
paths:
  /quotes:
    get:
      operationId: getQuote
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  size: {$ref: '#/components/schemas/PositiveDecimal'}
                  lot: {$ref: '#/components/schemas/PositiveLot'}
components:
  schemas:
    ExactDecimal:
      type: string
      description: Exact decimal token encoded as a string.
    PositiveDecimal:
      allOf:
        - $ref: '#/components/schemas/ExactDecimal'
        - anyOf:
            - pattern: '^[1-9][0-9]*$'
            - pattern: '^0\\.[0-9]*[1-9]$'
      description: Exact decimal strictly greater than zero.
    PlainLot:
      type: string
    PositiveLot:
      allOf:
        - $ref: '#/components/schemas/PlainLot'
        - anyOf:
            - pattern: '^[1-9]$'
            - pattern: '^[1-9][0-9]$'
      description: A positive lot size.
";

#[test]
fn an_any_of_constrained_scalar_allof_is_documented_by_its_target() {
    in_both_modes(ALLOF_SCALAR_ANY_OF_DESCRIPTION, |out| {
        let constrained = read(out, "src/fern/types/positive_decimal.py");
        assert!(
            constrained
                .contains("\"\"\"\n    Exact decimal token encoded as a string.\n    \"\"\"")
                || constrained.contains("\"\"\"\nExact decimal token encoded as a string.\n\"\"\""),
            "{constrained}"
        );
        assert!(
            !constrained.contains("strictly greater than zero"),
            "{constrained}"
        );
        // An undescribed target leaves the schema's own description.
        let undescribed_target = read(out, "src/fern/types/positive_lot.py");
        assert!(
            undescribed_target.contains("A positive lot size."),
            "{undescribed_target}"
        );
    });
}

sdk_env_full_schema!("spec_pool_allof.rs";
    a_single_ref_allof_error_body_types_the_class_with_its_component,
    an_error_body_extending_its_ref_keeps_its_own_hoisted_body,
    an_inlined_allof_parent_drops_its_read_only_fields_from_the_request,
    a_sole_inline_allof_element_documents_the_model_over_its_own_description,
    a_required_sole_allof_ref_to_a_nullable_component_is_optional,
    a_required_only_allof_member_keeps_the_method_and_its_client,
    // The known Fern bug crozier matches: the body cannot carry the union's
    // required fields, so the documented call fails its schema.
    a_union_allof_parent_lends_the_body_nothing [
        "POST /budgets": "is not valid under any of the given schemas",
    ],
    an_overridden_allof_parent_is_laid_out_after_the_bodys_own_fields,
    a_mapped_variant_takes_the_required_promotion_its_model_declares,
    an_annotated_scalar_allof_is_documented_by_its_target,
    ;
    "its SDK subclasses a str alias, which pydantic cannot build, until the union-nullable group's allof-scalar-ref-anyof-pattern-member-subclassed lands":
    an_any_of_constrained_scalar_allof_is_documented_by_its_target,
);
