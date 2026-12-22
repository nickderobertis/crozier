//! The `union-nullable` group of output differences the spec-pool witness
//! search found between crozier and the certified pair (Fern CLI 5.216.0 /
//! fern-python-sdk 5.42.0) in real-world documents: union hoisting, union
//! branch merging and nullability. Each cause is driven through the compiled
//! binary over one small document written for its shape, in both enum modes,
//! asserting what the pair writes for that shape. Two causes are Fern bugs
//! crozier matches (`docs/matching.md`); their journeys say so.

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

/// The field lines of the class `opener` starts, up to its pydantic config,
/// blank lines and docstrings (the class's and its fields') dropped.
fn class_fields(source: &str, opener: &str) -> Vec<String> {
    let start = source
        .find(opener)
        .unwrap_or_else(|| panic!("no `{opener}` in:\n{source}"));
    let mut in_docstring = false;
    let mut fields = Vec::new();
    for line in source[start..].lines().skip(1) {
        let trimmed = line.trim();
        if trimmed.starts_with("if IS_PYDANTIC_V2") {
            break;
        }
        if trimmed == "\"\"\"" {
            in_docstring = !in_docstring;
            continue;
        }
        if in_docstring || trimmed.is_empty() {
            continue;
        }
        fields.push(trimmed.to_string());
    }
    fields
}

/// ChilliCream's `GET /users` returns items of an inline object declared
/// `nullable: true`; the pair keeps the item's nullability inside the list. A
/// list of a non-nullable inline object beside it is unchanged.
const NULLABLE_RESPONSE_ITEM: &str = "\
openapi: 3.0.3
info: {title: Roster, version: \"1\"}
paths:
  /users:
    get:
      operationId: getUsers
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  nullable: true
                  required: [id]
                  properties:
                    id: {type: string}
  /teams:
    get:
      operationId: getTeams
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  required: [id]
                  properties:
                    id: {type: string}
";

#[test]
fn a_nullable_inline_response_item_stays_optional_in_its_list() {
    in_both_modes(NULLABLE_RESPONSE_ITEM, |out| {
        let client = read(out, "src/fern/client.py");
        assert_eq!(
            client
                .matches(") -> typing.List[typing.Optional[GetUsersResponseItem]]:")
                .count(),
            2,
            "sync and async `get_users`:\n{client}"
        );
        assert_eq!(
            client
                .matches(") -> typing.List[GetTeamsResponseItem]:")
                .count(),
            2,
            "{client}"
        );
        let raw = read(out, "src/fern/raw_client.py");
        assert!(
            raw.contains("type_=typing.List[typing.Optional[GetUsersResponseItem]]"),
            "{raw}"
        );
    });
}

/// freee's `{nullable: true, allOf: [$ref X]}` properties: in an inline
/// response object, and on a base whose discriminated subtypes are flattened
/// into union variants. The pair types both `Optional[X]` and hoists no
/// `{Parent}{Prop}` model.
const NULLABLE_SOLE_ALLOF_REF: &str = "\
openapi: 3.0.3
info: {title: Budgets, version: \"1\"}
paths:
  /schedule:
    get:
      operationId: getSchedule
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: object
                properties:
                  bills_on:
                    nullable: true
                    allOf:
                      - $ref: '#/components/schemas/DateRule'
  /budgets:
    get:
      operationId: getBudget
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema: {$ref: '#/components/schemas/BudgetDetail'}
components:
  schemas:
    DateRule:
      type: object
      properties:
        day: {type: integer}
    Employee:
      type: object
      properties:
        name: {type: string}
    BudgetBase:
      type: object
      properties:
        owner:
          nullable: true
          allOf:
            - $ref: '#/components/schemas/Employee'
    FixedBudget:
      allOf:
        - $ref: '#/components/schemas/BudgetBase'
        - type: object
          required: [kind]
          properties:
            kind: {type: string, enum: [fixed]}
            amount: {type: integer}
    RatioBudget:
      allOf:
        - $ref: '#/components/schemas/BudgetBase'
        - type: object
          required: [kind]
          properties:
            kind: {type: string, enum: [ratio]}
            ratio: {type: number}
    BudgetDetail:
      oneOf:
        - $ref: '#/components/schemas/FixedBudget'
        - $ref: '#/components/schemas/RatioBudget'
      discriminator:
        propertyName: kind
        mapping:
          fixed: '#/components/schemas/FixedBudget'
          ratio: '#/components/schemas/RatioBudget'
";

#[test]
fn a_nullable_sole_allof_ref_property_is_the_optional_component() {
    in_both_modes(NULLABLE_SOLE_ALLOF_REF, |out| {
        let response = read(out, "src/fern/types/get_schedule_response.py");
        assert!(
            response.contains("bills_on: typing.Optional[DateRule] = None"),
            "{response}"
        );
        let union = read(out, "src/fern/types/budget_detail.py");
        assert!(union.contains("from .employee import Employee"), "{union}");
        assert_eq!(
            union
                .matches("owner: typing.Optional[Employee] = None")
                .count(),
            2,
            "both flattened variants:\n{union}"
        );
        for hoisted in [
            "src/fern/types/get_schedule_response_bills_on.py",
            "src/fern/types/budget_base_owner.py",
        ] {
            assert!(!out.join(hoisted).exists(), "{hoisted} is not hoisted");
        }
    });
}

/// PeerTube's `videoId` body property is `oneOf` two pointers into `Video`'s
/// properties, each a described `allOf` of one `$ref` to a scalar alias. The
/// pair's alias is the union of those aliases, and its worked call passes the
/// first alias's example.
const DESCRIBED_SCALAR_REF_MEMBERS: &str = "\
openapi: 3.0.3
info: {title: Playlists, version: \"1\"}
paths:
  /playlists/{playlistId}/videos:
    post:
      operationId: addPlaylistVideo
      parameters:
        - {name: playlistId, in: path, required: true, schema: {type: integer}}
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [videoId]
              properties:
                videoId:
                  oneOf:
                    - $ref: '#/components/schemas/Video/properties/uuid'
                    - $ref: '#/components/schemas/Video/properties/id'
      responses:
        '204': {description: added}
components:
  schemas:
    UUIDv4: {type: string, format: uuid, pattern: '^[0-9a-f-]{36}$', example: 9c9de5e8-0a1e-484a-b099-e80766180a6d}
    VideoId: {type: integer, minimum: 1, example: 42}
    Video:
      type: object
      properties:
        id:
          description: object id for the video
          allOf: [{$ref: '#/components/schemas/VideoId'}]
        uuid:
          description: universal identifier for the video
          allOf: [{$ref: '#/components/schemas/UUIDv4'}]
";

#[test]
fn a_union_member_annotating_a_scalar_ref_is_that_alias() {
    in_both_modes(DESCRIBED_SCALAR_REF_MEMBERS, |out| {
        let alias = read(out, "src/fern/types/add_playlist_video_request_video_id.py");
        assert!(
            alias.contains("AddPlaylistVideoRequestVideoId = typing.Union[UuiDv4, VideoId]"),
            "{alias}"
        );
        for hoisted in ["zero", "one"] {
            let path = format!("src/fern/types/add_playlist_video_request_video_id_{hoisted}.py");
            assert!(!out.join(&path).exists(), "{path} is not hoisted");
        }
        let client = read(out, "src/fern/client.py");
        assert_eq!(
            client
                .matches("video_id=\"9c9de5e8-0a1e-484a-b099-e80766180a6d\",")
                .count(),
            2,
            "sync and async worked calls:\n{client}"
        );
    });
}

/// Waves' `WavesOrAssetId` is `anyOf: [{type: null}, {allOf: [$ref AssetId]}]`
/// over a string alias, and lqepoch's `PositiveDecimalString` is `allOf: [$ref
/// ExactDecimalString, {anyOf: [{pattern}, {pattern}]}]`. The pair declares the
/// first `Optional[AssetId]`, sent as given, and the second a `str` alias
/// documented by its target, where neither is a model subclassing a string.
const SCALAR_ALLOF_ALIASES: &str = "\
openapi: 3.1.0
info: {title: Balances, version: \"1\"}
paths:
  /balances:
    post:
      operationId: getBalances
      requestBody:
        content:
          application/json:
            schema:
              type: object
              required: [owner]
              properties:
                owner: {type: string}
                asset: {$ref: '#/components/schemas/CoinOrAssetId'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    Hash: {type: string, pattern: '^[1-9A-Za-z]{32,44}$'}
    AssetId:
      allOf: [{$ref: '#/components/schemas/Hash'}]
    CoinOrAssetId:
      description: Asset identifier; null means the native coin
      anyOf:
        - {type: 'null'}
        - allOf: [{$ref: '#/components/schemas/AssetId'}]
    Decimal:
      type: string
      description: Exact decimal as a string.
    PositiveDecimal:
      description: A decimal greater than zero.
      allOf:
        - $ref: '#/components/schemas/Decimal'
        - anyOf:
            - pattern: '^[1-9][0-9]*$'
            - pattern: '^0\\.[0-9]*[1-9]$'
    Quote:
      type: object
      properties:
        size: {$ref: '#/components/schemas/PositiveDecimal'}
";

#[test]
fn a_nullable_pair_around_a_scalar_allof_is_the_optional_alias() {
    in_both_modes(SCALAR_ALLOF_ALIASES, |out| {
        let alias = read(out, "src/fern/types/coin_or_asset_id.py");
        assert!(
            alias.contains("CoinOrAssetId = typing.Optional[AssetId]")
                && alias.contains("Asset identifier; null means the native coin")
                && !alias.contains("class "),
            "{alias}"
        );
        let raw = read(out, "src/fern/raw_client.py");
        assert_eq!(
            raw.matches("\"asset\": asset,").count(),
            2,
            "sent as given, sync and async:\n{raw}"
        );
        assert!(
            !raw.contains("annotation=typing.Optional[CoinOrAssetId]"),
            "{raw}"
        );
    });
}

#[test]
fn an_any_of_of_patterns_constrains_the_scalar_alias() {
    in_both_modes(SCALAR_ALLOF_ALIASES, |out| {
        let alias = read(out, "src/fern/types/positive_decimal.py");
        assert!(
            alias.contains("PositiveDecimal = str")
                && alias.contains("Exact decimal as a string.")
                && !alias.contains("class "),
            "{alias}"
        );
        let quote = read(out, "src/fern/types/quote.py");
        assert!(
            quote.contains("size: typing.Optional[PositiveDecimal] = None"),
            "{quote}"
        );
    });
}

/// mcuapi's search items are `allOf: [anyOf: [$ref Movie, $ref TVShow], {type:
/// object, properties: {type: {enum, description}, …}}]`, where the branches
/// type `type` a plain string; and lqepoch's `LocalCapturePairChunkSummaryV2`
/// requires its own `provider` and `feed` enums beside an `allOf` `oneOf` whose
/// branches pin them to `const`s.
const BRANCH_PROPERTY_PRECEDENCE: &str = "\
openapi: 3.0.3
info: {title: Catalog, version: \"1\"}
paths:
  /search:
    get:
      operationId: search
      responses:
        '200':
          description: ok
          content:
            application/json:
              schema:
                type: array
                items:
                  allOf:
                    - anyOf:
                        - $ref: '#/components/schemas/Film'
                        - $ref: '#/components/schemas/Series'
                    - type: object
                      properties:
                        kind:
                          type: string
                          enum: [film, series]
                          description: Content kind discriminator
                        rank: {type: integer}
components:
  schemas:
    Film:
      type: object
      properties:
        title: {type: string}
        kind: {type: string, description: Content kind}
    Series:
      type: object
      properties:
        title: {type: string}
        kind: {type: string, description: Content kind}
        seasons: {type: integer}
    ChunkSummary:
      type: object
      required: [chunk, provider, feed]
      properties:
        chunk: {type: integer}
        provider: {type: string, enum: [north, test]}
        feed: {type: string, enum: [live, test]}
        size: {type: integer}
      allOf:
        - oneOf:
            - properties:
                provider: {const: north}
                feed: {const: live}
            - properties:
                provider: {const: test}
                feed: {const: test}
";

/// The later inline member's redeclaration replaces the property the union
/// lends, in the lent property's place: its enum and its description.
#[test]
fn a_later_allof_member_retypes_a_property_the_union_lends() {
    in_both_modes(BRANCH_PROPERTY_PRECEDENCE, |out| {
        let item = read(out, "src/fern/types/search_response_item.py");
        assert_eq!(
            class_fields(&item, "class SearchResponseItem("),
            [
                "title: typing.Optional[str] = None",
                "kind: typing.Optional[SearchResponseItemKind] = pydantic.Field(default=None)",
                "seasons: typing.Optional[int] = None",
                "rank: typing.Optional[int] = None",
            ],
            "{item}"
        );
        assert!(item.contains("Content kind discriminator"), "{item}");
        let kind = read(out, "src/fern/types/search_response_item_kind.py");
        assert!(
            kind.contains("FILM = \"film\"") && kind.contains("SERIES = \"series\"")
                || kind.contains("typing.Literal[\"film\", \"series\"]"),
            "{kind}"
        );
    });
}

/// The schema's own `provider` and `feed` keep their place and requiredness,
/// typed as the first branch lends them: an enum of `north` (`live`) alone.
/// The narrower enum, which rejects the second branch's values, is a known
/// Fern bug crozier matches (docs/matching.md, "Own properties an allOf
/// union's branches restate").
#[test]
fn own_properties_keep_their_place_typed_by_the_first_branch() {
    in_both_modes(BRANCH_PROPERTY_PRECEDENCE, |out| {
        let summary = read(out, "src/fern/types/chunk_summary.py");
        assert_eq!(
            class_fields(&summary, "class ChunkSummary("),
            [
                "chunk: int",
                "provider: ChunkSummaryProvider",
                "feed: ChunkSummaryFeed",
                "size: typing.Optional[int] = None",
            ],
            "{summary}"
        );
        let provider = read(out, "src/fern/types/chunk_summary_provider.py");
        assert!(
            provider.contains("NORTH = \"north\"")
                || provider.contains("typing.Union[typing.Literal[\"north\"], typing.Any]"),
            "{provider}"
        );
        assert!(!provider.contains("\"test\""), "{provider}");
    });
}

/// OmniTrust's `BaseAttributeConstraint` declares properties beside a mapped
/// `oneOf` whose components restate them, and its `MappedField` maps a value to
/// a subtype that is `allOf: [$ref MappedField]` and nothing more.
const DISCRIMINATED_BASE: &str = "\
openapi: 3.0.3
info: {title: Rules, version: \"1\"}
paths:
  /rules:
    get:
      operationId: getRule
      responses:
        '200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/Constraint'}}}}
  /fields:
    get:
      operationId: getField
      responses:
        '200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/Field'}}}}
components:
  schemas:
    Constraint:
      type: object
      description: A value constraint
      discriminator:
        propertyName: kind
        mapping:
          pattern: '#/components/schemas/PatternConstraint'
          range: '#/components/schemas/RangeConstraint'
      oneOf:
        - $ref: '#/components/schemas/PatternConstraint'
        - $ref: '#/components/schemas/RangeConstraint'
      required: [kind]
      properties:
        note: {type: string, description: Note on the constraint}
        errorMessage: {type: string}
        kind: {type: string}
    PatternConstraint:
      type: object
      required: [kind]
      properties:
        note: {type: string, description: Note on the constraint}
        errorMessage: {type: string}
        kind: {type: string}
        data: {type: string}
    RangeConstraint:
      type: object
      required: [kind]
      properties:
        note: {type: string, description: Note on the constraint}
        errorMessage: {type: string}
        kind: {type: string}
        low: {type: integer}
    Field:
      type: object
      description: A mapped field; its kind selects the subtype
      discriminator:
        propertyName: fieldKind
        mapping:
          name: '#/components/schemas/NameField'
          usage: '#/components/schemas/UsageField'
      required: [fieldKind]
      properties:
        fieldKind: {type: string}
        order: {type: integer}
    NameField:
      allOf:
        - $ref: '#/components/schemas/Field'
        - type: object
          properties:
            label: {type: string}
    UsageField:
      description: The usage bits are the content
      allOf:
        - $ref: '#/components/schemas/Field'
      required: [fieldKind]
";

#[test]
fn a_variant_leaves_base_restated_fields_to_the_base() {
    in_both_modes(DISCRIMINATED_BASE, |out| {
        let union = read(out, "src/fern/types/constraint.py");
        assert!(
            class_fields(&union, "class Base(")
                .iter()
                .any(|line| line.starts_with("note: typing.Optional[str]")),
            "{union}"
        );
        assert!(union.contains("A value constraint"), "{union}");
        assert_eq!(
            class_fields(&union, "class Constraint_Pattern(Base):"),
            [
                "kind: typing.Literal[\"pattern\"] = \"pattern\"",
                "data: typing.Optional[str] = None",
            ],
            "{union}"
        );
        assert_eq!(
            class_fields(&union, "class Constraint_Range(Base):"),
            [
                "kind: typing.Literal[\"range\"] = \"range\"",
                "low: typing.Optional[int] = None",
            ],
            "{union}"
        );
    });
}

/// A subtype adding nothing to its base is an alias of the union. The pair's
/// wrapper holds it in a required `value: "UsageField"` beside the tag, which
/// no finite payload carries; crozier's wrapper carries the tag alone (the
/// `self-aliased-variant-value` departure), with no alias import or
/// `update_forward_refs` call for it.
#[test]
fn a_subtype_adding_nothing_keeps_the_tag_only_wrapper() {
    in_both_modes(DISCRIMINATED_BASE, |out| {
        let union = read(out, "src/fern/types/field.py");
        let usage = class_fields(&union, "class Field_Usage(Base):");
        assert!(
            usage[0].starts_with("field_kind: typing_extensions.Annotated["),
            "{union}"
        );
        assert!(
            union.contains(
                "class Field_Usage(Base):\n    \"\"\"\n    A mapped field; its kind selects the subtype\n"
            ),
            "documented as every flattened wrapper is:\n{union}"
        );
        assert!(
            !usage.iter().any(|line| line.starts_with("value:")),
            "{union}"
        );
        assert!(
            union.contains("pydantic.ConfigDict(extra=\"allow\", frozen=True)"),
            "{union}"
        );
        assert!(!union.contains("update_forward_refs("), "{union}");
        assert!(!union.contains("import UsageField"), "{union}");
        let alias = read(out, "src/fern/types/usage_field.py");
        assert!(alias.contains("UsageField = Field"), "{alias}");
        // The subtype that adds a field is flattened.
        assert!(
            class_fields(&union, "class Field_Name(Base):")
                .iter()
                .any(|line| line == "label: typing.Optional[str] = None"),
            "{union}"
        );
    });
}

/// freee's `BasicLineDetail` is the `basic` variant of one `line_type`
/// union and the `allOf` parent of `SaleBasicLineDetail`, the `basic` variant
/// of another. The pair strips `line_type` from both models.
const STRIPPED_ALLOF_PARENT: &str = "\
openapi: 3.0.3
info: {title: Lines, version: \"1\"}
paths:
  /lines:
    get:
      operationId: getLine
      responses:
        '200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/LineDetail'}}}}
  /sale-lines:
    get:
      operationId: getSaleLine
      responses:
        '200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/SaleLineDetail'}}}}
components:
  schemas:
    LineType: {type: string, enum: [basic, text]}
    BasicLine:
      type: object
      required: [line_type, quantity]
      properties:
        line_type: {$ref: '#/components/schemas/LineType'}
        quantity: {type: integer}
    TextLine:
      type: object
      required: [line_type, text]
      properties:
        line_type: {$ref: '#/components/schemas/LineType'}
        text: {type: string}
    SaleBasicLine:
      allOf:
        - $ref: '#/components/schemas/BasicLine'
        - type: object
          properties:
            tax_rate: {type: number}
    LineDetail:
      discriminator:
        propertyName: line_type
        mapping:
          basic: '#/components/schemas/BasicLine'
          text: '#/components/schemas/TextLine'
      oneOf:
        - $ref: '#/components/schemas/BasicLine'
        - $ref: '#/components/schemas/TextLine'
    SaleLineDetail:
      discriminator:
        propertyName: line_type
        mapping:
          basic: '#/components/schemas/SaleBasicLine'
          text: '#/components/schemas/TextLine'
      oneOf:
        - $ref: '#/components/schemas/SaleBasicLine'
        - $ref: '#/components/schemas/TextLine'
";

#[test]
fn an_allof_parent_of_stripped_variants_drops_their_tag() {
    in_both_modes(STRIPPED_ALLOF_PARENT, |out| {
        let basic = read(out, "src/fern/types/basic_line.py");
        assert_eq!(
            class_fields(&basic, "class BasicLine("),
            ["quantity: int"],
            "{basic}"
        );
        assert!(!basic.contains("LineType"), "{basic}");
        let sale = read(out, "src/fern/types/sale_basic_line.py");
        assert!(!sale.contains("line_type"), "{sale}");
        let union = read(out, "src/fern/types/sale_line_detail.py");
        assert!(
            union.contains("line_type: typing.Literal[\"basic\"] = \"basic\""),
            "{union}"
        );
    });
}

/// PeerTube's OAuth token body maps `grant_type` onto `allOf: [$ref
/// OAuthClient, {grant_type, …}]` subtypes whose `required`, written beside the
/// `allOf`, names the parent's `client_id` and `client_secret`. The pair's
/// variants require them and list them first. This cause was closed by the
/// `allof` group's required-promotion fix; the journey pins it.
const OUTER_REQUIRED_VARIANT: &str = "\
openapi: 3.0.3
info: {title: Auth, version: \"1\"}
paths:
  /token:
    post:
      operationId: getToken
      requestBody:
        content:
          application/json:
            schema:
              discriminator:
                propertyName: grant_type
                mapping:
                  password: '#/components/schemas/TokenPassword'
                  refresh_token: '#/components/schemas/TokenRefresh'
              oneOf:
                - $ref: '#/components/schemas/TokenPassword'
                - $ref: '#/components/schemas/TokenRefresh'
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    Client:
      type: object
      properties:
        client_id: {type: string}
        client_secret: {type: string}
    TokenPassword:
      allOf:
        - $ref: '#/components/schemas/Client'
        - type: object
          properties:
            grant_type: {type: string, enum: [password]}
            username: {type: string}
            password: {type: string}
      required: [client_id, client_secret, grant_type, username, password]
    TokenRefresh:
      allOf:
        - $ref: '#/components/schemas/Client'
        - type: object
          properties:
            grant_type: {type: string, enum: [refresh_token]}
            refresh_token: {type: string}
      required: [client_id, client_secret, grant_type, refresh_token]
";

#[test]
fn an_outer_required_makes_a_variants_inherited_fields_required() {
    in_both_modes(OUTER_REQUIRED_VARIANT, |out| {
        let union = read(out, "src/fern/types/get_token_request.py");
        assert_eq!(
            class_fields(&union, "class GetTokenRequest_Password("),
            [
                "grant_type: typing.Literal[\"password\"] = \"password\"",
                "client_id: str",
                "client_secret: str",
                "username: str",
                "password: str",
            ],
            "{union}"
        );
        assert_eq!(
            class_fields(&union, "class GetTokenRequest_RefreshToken("),
            [
                "grant_type: typing.Literal[\"refresh_token\"] = \"refresh_token\"",
                "client_id: str",
                "client_secret: str",
                "refresh_token: str",
            ],
            "{union}"
        );
    });
}

/// hearthchain's `TransactionLSF` is `allOf: [$ref base, oneOf: [$ref
/// TransferTransactionLSF, …]]`, whose `$ref` branches are `allOf: [$ref
/// Parent, {…}]` restating a parent property. The pair lends each branch's own
/// properties in branch order, then the overridden parents' after every
/// branch, until a parent types a property an earlier parent typed otherwise.
/// A branch that restates nothing of its parent lends only its own. Lending
/// one branch's parent to every payload is a known Fern bug crozier matches
/// (docs/matching.md, "Parents of overriding union branches").
const OVERRIDING_BRANCH_PARENTS: &str = "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /entries/{id}:
    get:
      operationId: getEntry
      parameters:
        - {name: id, in: path, required: true, schema: {type: string}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {$ref: '#/components/schemas/Entry'}}}}
components:
  schemas:
    Amount: {type: integer}
    AmountString: {type: string}
    EntryBase:
      type: object
      properties:
        id: {type: string}
    Transfer:
      type: object
      properties:
        asset: {type: string, description: Asset being moved}
        recipient: {type: string, example: alice}
        total: {allOf: [{$ref: '#/components/schemas/Amount'}], readOnly: true}
    TransferView:
      allOf:
        - $ref: '#/components/schemas/Transfer'
        - type: object
          properties:
            total: {$ref: '#/components/schemas/AmountString'}
    Lease:
      type: object
      required: [lessee]
      properties:
        lessee: {type: string}
    Reserve:
      type: object
      properties:
        asset: {type: string}
        amount: {$ref: '#/components/schemas/Amount'}
        miner: {type: string}
    ReserveView:
      allOf:
        - $ref: '#/components/schemas/Reserve'
        - type: object
          properties:
            amount: {$ref: '#/components/schemas/AmountString'}
    Withdraw:
      type: object
      properties:
        asset: {type: integer}
        amount: {$ref: '#/components/schemas/Amount'}
        source: {type: string}
    WithdrawView:
      allOf:
        - $ref: '#/components/schemas/Withdraw'
        - type: object
          properties:
            amount: {$ref: '#/components/schemas/AmountString'}
    Tagged:
      type: object
      properties:
        tag: {type: string}
    TaggedView:
      allOf:
        - $ref: '#/components/schemas/Tagged'
        - type: object
          properties:
            label: {type: string}
    Entry:
      allOf:
        - $ref: '#/components/schemas/EntryBase'
        - oneOf:
            - $ref: '#/components/schemas/TransferView'
            - $ref: '#/components/schemas/Lease'
            - $ref: '#/components/schemas/ReserveView'
            - $ref: '#/components/schemas/TaggedView'
            - $ref: '#/components/schemas/WithdrawView'
";

#[test]
fn parents_of_overriding_branches_lend_their_fields_after_every_branch() {
    in_both_modes(OVERRIDING_BRANCH_PARENTS, |out| {
        let entry = read(out, "src/fern/types/entry.py");
        assert_eq!(
            class_fields(&entry, "class Entry(EntryBase):"),
            [
                "total: typing.Optional[AmountString] = None",
                "lessee: typing.Optional[str] = None",
                "amount: typing.Optional[AmountString] = None",
                "label: typing.Optional[str] = None",
                "asset: typing.Optional[str] = pydantic.Field(default=None)",
                "recipient: typing.Optional[str] = None",
                "miner: typing.Optional[str] = None",
            ],
            "Withdraw types `asset` an integer, so it and nothing after it lends:\n{entry}"
        );
        assert!(entry.contains("Asset being moved"), "{entry}");
        assert!(!entry.contains("tag:"), "{entry}");
        assert!(!entry.contains("source:"), "{entry}");
    });
}

/// PeerTube's `idOrUUID` path parameter is `oneOf` an integer `id`, a `format:
/// uuid` `UUIDv4` and a plain `shortUUID`. The pair interpolates a `uuid`
/// member as given, referenced or inline, where a `date-time` member is still
/// converted first.
const UUID_PATH_UNION: &str = "\
openapi: 3.0.3
info: {title: Videos, version: \"1\"}
paths:
  /videos/{id}:
    get:
      operationId: getVideo
      parameters:
        - {name: id, in: path, required: true, schema: {$ref: '#/components/schemas/IdOrUuid'}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /plain/{id}:
    get:
      operationId: getPlain
      parameters:
        - {name: id, in: path, required: true, schema: {oneOf: [{type: integer}, {type: string, format: uuid}]}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /dated/{id}:
    get:
      operationId: getDated
      parameters:
        - {name: id, in: path, required: true, schema: {oneOf: [{type: integer}, {type: string, format: date-time}]}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    Id: {type: integer, minimum: 1}
    UUIDv4: {type: string, format: uuid, pattern: '^[0-9a-f-]{36}$', minLength: 36, maxLength: 36}
    ShortUuid: {type: string}
    IdOrUuid:
      oneOf:
        - $ref: '#/components/schemas/Id'
        - $ref: '#/components/schemas/UUIDv4'
        - $ref: '#/components/schemas/ShortUuid'
";

#[test]
fn a_uuid_path_union_member_is_sent_unconverted() {
    in_both_modes(UUID_PATH_UNION, |out| {
        let raw = read(out, "src/fern/raw_client.py");
        for path in ["videos", "plain"] {
            assert_eq!(
                raw.matches(&format!("f\"{path}/{{encode_path_param(id)}}\""))
                    .count(),
                2,
                "{path}, sync and async:\n{raw}"
            );
        }
        assert_eq!(
            raw.matches(
                "f\"dated/{encode_path_param(convert_and_respect_annotation_metadata(\
                 object_=id, annotation=GetDatedRequestId, direction='write'))}\""
            )
            .count(),
            2,
            "{raw}"
        );
    });
}

sdk_env_full_schema!("spec_pool_union_nullable.rs";
    a_nullable_inline_response_item_stays_optional_in_its_list,
    a_nullable_sole_allof_ref_property_is_the_optional_component,
    a_union_member_annotating_a_scalar_ref_is_that_alias,
    a_nullable_pair_around_a_scalar_allof_is_the_optional_alias,
    an_any_of_of_patterns_constrains_the_scalar_alias,
    a_later_allof_member_retypes_a_property_the_union_lends,
    own_properties_keep_their_place_typed_by_the_first_branch,
    a_variant_leaves_base_restated_fields_to_the_base,
    a_subtype_adding_nothing_keeps_the_tag_only_wrapper,
    an_allof_parent_of_stripped_variants_drops_their_tag,
    an_outer_required_makes_a_variants_inherited_fields_required,
    parents_of_overriding_branches_lend_their_fields_after_every_branch,
    a_uuid_path_union_member_is_sent_unconverted,
);
