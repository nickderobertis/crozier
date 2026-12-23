//! The `naming-remote` group of output differences the spec-pool witness
//! search found between crozier and the certified pair (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) in real-world documents: how a component fetched by
//! absolute URL is named, and how an enum value's words are joined. Each cause
//! is driven through the compiled binary over one small document written for
//! its shape, in both enum modes, asserting what the pair writes for that
//! shape. The remote documents are served over a real loopback socket, as
//! crozier's other remote-`$ref` journeys are.

use std::path::{Path, PathBuf};

use super::{crozier, LocalDocumentServer};

/// Write `spec` (with `@BASE@` replaced by `base`) and generate it in `mode`
/// into `dir/out-{mode}`, asserting success.
fn generate(dir: &Path, spec: &str, base: &str, mode: &str) -> PathBuf {
    std::fs::write(dir.join("openapi.yml"), spec.replace("@BASE@", base)).expect("write spec");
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

/// Generate `spec` in both enum modes against `base`, handing each mode and
/// output root to `check`.
fn in_both_modes(spec: &str, base: &str, check: impl Fn(&str, &Path)) {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        check(mode, &generate(dir.path(), spec, base, mode));
    }
}

/// A fetched contract that declares, under `components.schemas`, two names the
/// root document declares too (`Stamp`, `Report`), one it does not (`Entry`),
/// and a `Query` whose properties the root's parameters point into.
const CONTRACT: &str = "\
openapi: 3.0.3
info: {title: Contract, version: \"1\"}
paths: {}
components:
  schemas:
    Stamp:
      type: string
      description: A shared instant written as text.
    Report:
      type: object
      required: [kind, entries]
      properties:
        kind:
          type: string
          enum: [daily, weekly]
        at:
          $ref: '#/components/schemas/Stamp'
        entries:
          type: array
          items:
            $ref: '#/components/schemas/Entry'
    Entry:
      type: object
      properties:
        at:
          $ref: '#/components/schemas/Stamp'
    Query:
      type: object
      properties:
        window_start:
          allOf:
            - $ref: '#/components/schemas/Moment'
          description: Inclusive lower bound.
        tier:
          type: string
          enum: [free, paid]
          description: Plan tier.
        page_size:
          type: integer
    Moment:
      type: string
      format: date-time
";

/// lqepoch's market-data-platform answers `GET /v1/market/bars` with a
/// `BarsResponseV1` fetched from its trading-core contract, which also
/// declares `UtcTimestamp` and `ExactDecimalString`: three names the root
/// declares as different schemas. Fern keeps each document's component apart,
/// registering the fetched one as `Schemas{Name}` and pointing the fetched
/// document's own references at it; crozier inlined the response as a hoisted
/// `…Response` and let the fetched `UtcTimestamp` overwrite the root's.
const COLLIDING_REMOTE_COMPONENTS: &str = "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /reports/remote:
    get:
      operationId: getRemoteReport
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '@BASE@/contract.yaml#/components/schemas/Report'}
  /reports/local:
    get:
      operationId: getLocalReport
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/Report'}
components:
  schemas:
    Stamp:
      type: string
      format: date-time
    Report:
      type: object
      properties:
        at: {$ref: '#/components/schemas/Stamp'}
";

#[test]
fn a_fetched_component_the_root_also_declares_is_prefixed_with_its_pointer_segment() {
    let server = LocalDocumentServer::start(&[("/contract.yaml", CONTRACT)]);
    in_both_modes(
        COLLIDING_REMOTE_COMPONENTS,
        &server.base_url,
        |mode, out| {
            let types = "src/fern/types";
            let fetched = read(out, &format!("{types}/schemas_report.py"));
            assert!(
            fetched.contains("class SchemasReport(UniversalBaseModel):")
                && fetched.contains("kind: SchemasReportKind")
                && fetched.contains("at: typing.Optional[SchemasStamp] = None")
                && fetched.contains("entries: typing.List[Entry]"),
            "{mode}: the fetched Report is its own class, typed by the fetched document:\n{fetched}"
        );
            let fetched_stamp = read(out, &format!("{types}/schemas_stamp.py"));
            assert!(
                fetched_stamp.contains("SchemasStamp = str")
                    && fetched_stamp.contains("A shared instant written as text."),
                "{mode}: {fetched_stamp}"
            );
            // The root's own declarations keep their names and their schemas.
            let stamp = read(out, &format!("{types}/stamp.py"));
            assert!(
                stamp.contains("Stamp = dt.datetime") && !stamp.contains("shared instant"),
                "{mode}: the root's Stamp is not overwritten by the fetched one:\n{stamp}"
            );
            let report = read(out, &format!("{types}/report.py"));
            assert!(
                report.contains("class Report(UniversalBaseModel):")
                    && report.contains("at: typing.Optional[Stamp] = None"),
                "{mode}: {report}"
            );
            // A fetched component the root does not declare keeps its bare name,
            // and its own pointer at the colliding `Stamp` follows the prefix.
            let entry = read(out, &format!("{types}/entry.py"));
            assert!(
                entry.contains("class Entry(UniversalBaseModel):")
                    && entry.contains("at: typing.Optional[SchemasStamp] = None"),
                "{mode}: {entry}"
            );
            let client = read(out, "src/fern/client.py");
            assert!(
                client.contains(") -> SchemasReport:") && client.contains(") -> Report:"),
                "{mode}: each operation returns its own document's Report:\n{client}"
            );
            assert!(
                !out.join(format!("{types}/get_remote_report_response.py"))
                    .exists(),
                "{mode}: no hoisted response copy is declared"
            );
        },
    );
}

/// lqepoch's query parameters each name a property of the fetched
/// `BarsRequestV1` (`…#/components/schemas/BarsRequestV1/properties/start`).
/// Fern declares one type per such pointer, named after its last segment and
/// carrying the property's description; crozier inlined each property,
/// hoisting its enums under the operation's name. A date-time behind the
/// alias chain is still written through `serialize_datetime`.
const REMOTE_PROPERTY_PARAMETERS: &str = "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /items:
    get:
      operationId: listItems
      parameters:
        - name: window_start
          in: query
          required: true
          schema: {$ref: '@BASE@/contract.yaml#/components/schemas/Query/properties/window_start'}
        - name: tier
          in: query
          required: true
          schema: {$ref: '@BASE@/contract.yaml#/components/schemas/Query/properties/tier'}
        - name: page_size
          in: query
          required: false
          schema: {$ref: '@BASE@/contract.yaml#/components/schemas/Query/properties/page_size'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
";

#[test]
fn a_remote_pointer_into_a_component_s_properties_is_a_type_named_for_its_last_segment() {
    let server = LocalDocumentServer::start(&[("/contract.yaml", CONTRACT)]);
    in_both_modes(REMOTE_PROPERTY_PARAMETERS, &server.base_url, |mode, out| {
        let types = "src/fern/types";
        let window_start = read(out, &format!("{types}/window_start.py"));
        assert!(
            window_start.contains("WindowStart = Moment")
                && window_start.contains("Inclusive lower bound."),
            "{mode}: {window_start}"
        );
        assert!(read(out, &format!("{types}/moment.py")).contains("Moment = dt.datetime"));
        assert!(read(out, &format!("{types}/page_size.py")).contains("PageSize = int"));
        let tier = read(out, &format!("{types}/tier.py"));
        if mode == "python-enums" {
            assert!(
                tier.contains("class Tier(enum.StrEnum):") && tier.contains("Plan tier."),
                "{tier}"
            );
        } else {
            assert!(
                tier.contains(
                    "Tier = typing.Union[typing.Literal[\"free\", \"paid\"], typing.Any]"
                ),
                "{tier}"
            );
        }
        let raw = read(out, "src/fern/raw_client.py");
        assert!(
            raw.contains("window_start: WindowStart,")
                && raw.contains("tier: Tier,")
                && raw.contains("page_size: typing.Optional[PageSize] = None,"),
            "{mode}: each parameter is typed by its named type:\n{raw}"
        );
        assert_eq!(
            raw.matches("\"window_start\": serialize_datetime(window_start),")
                .count(),
            2,
            "{mode}: sync and async serialize the aliased date-time:\n{raw}"
        );
        assert!(
            !out.join(format!("{types}/list_items_request_tier.py"))
                .exists(),
            "{mode}: no operation-named enum is hoisted"
        );
    });
}

/// The same pointer written *inside* the root document stays what it was: a
/// copy of the property where it is used, with no type of its own.
#[test]
fn an_in_document_pointer_into_a_component_s_properties_is_still_copied_in_place() {
    let spec = format!(
        "{}components:\n  schemas:\n    Query:\n      type: object\n      properties:\n        \
         tier: {{type: string, enum: [free, paid]}}\n",
        "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /items:
    get:
      operationId: listItems
      parameters:
        - name: tier
          in: query
          required: true
          schema: {$ref: '#/components/schemas/Query/properties/tier'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
"
    );
    in_both_modes(&spec, "", |mode, out| {
        assert!(
            !out.join("src/fern/types/tier.py").exists(),
            "{mode}: an in-document property pointer declares no type of its own"
        );
        let raw = read(out, "src/fern/raw_client.py");
        assert!(!raw.contains("tier: Tier,"), "{mode}: {raw}");
    });
}

/// lqepoch's `RemoteQuerySummary.schema_id` holds the single value
/// `lqepoch.us_equity_trade_bar_1m.v1`. Fern camelCases a value before it
/// splits it into words, so the trailing letter of the digit-led `1m` and the
/// leading letter of `v1` meet as one capital run (`1MV1`) and the member is
/// `…_BAR1MV1`; crozier broke the words at the `.` (`…_BAR1M_V1`). A following
/// word of more than one letter keeps its break.
const DIGIT_TOKEN_ACROSS_A_DOT: &str = "\
openapi: 3.0.3
info: {title: Feeds, version: \"1\"}
paths:
  /feeds:
    get:
      operationId: listFeeds
      responses:
        '200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/Feed'}}}}
components:
  schemas:
    Feed:
      type: object
      properties:
        series:
          type: string
          enum: [vendor.tick_1m.v1, vendor.tick_5s.r12, vendor.tick_1m.view1]
";

#[test]
fn a_digit_led_token_s_letter_joins_the_next_word_s_leading_letter_across_a_dot() {
    in_both_modes(DIGIT_TOKEN_ACROSS_A_DOT, "", |mode, out| {
        if mode == "literals" {
            let series = read(out, "src/fern/types/feed_series.py");
            assert!(series.contains("\"vendor.tick_1m.v1\""), "{series}");
            return;
        }
        let series = read(out, "src/fern/types/feed_series.py");
        for line in [
            "VENDOR_TICK1MV1 = \"vendor.tick_1m.v1\"",
            "VENDOR_TICK5SR12 = \"vendor.tick_5s.r12\"",
            "VENDOR_TICK1M_VIEW1 = \"vendor.tick_1m.view1\"",
            "vendor_tick1mv1: typing.Callable[[], T_Result],",
            "vendor_tick5sr12: typing.Callable[[], T_Result],",
            "vendor_tick1m_view1: typing.Callable[[], T_Result],",
            "return vendor_tick1mv1()",
        ] {
            assert!(series.contains(line), "missing {line}:\n{series}");
        }
    });
}

sdk_env_full_schema!("spec_pool_naming_remote.rs";
    a_fetched_component_the_root_also_declares_is_prefixed_with_its_pointer_segment,
    a_remote_pointer_into_a_component_s_properties_is_a_type_named_for_its_last_segment,
    an_in_document_pointer_into_a_component_s_properties_is_still_copied_in_place,
    a_digit_led_token_s_letter_joins_the_next_word_s_leading_letter_across_a_dot,
);
