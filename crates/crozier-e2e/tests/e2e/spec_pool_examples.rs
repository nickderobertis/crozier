//! The worked-example differences the spec-pool witness search measured between
//! crozier and the certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0)
//! on real-world documents: which example a worked call takes, and in which
//! order it passes its arguments. Each journey generates one small document
//! written for its cause's shape through the compiled binary and asserts the
//! call the certified pair writes; where crozier departs on purpose, a
//! `crozier compare` against a reference tree carrying the pair's spelling must
//! explain every difference by the catalogued departure.

use std::path::{Path, PathBuf};

use super::crozier;

/// Generate `spec` in `mode` into `dir/out-<mode>`, asserting success.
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

/// Assert `text` holds `snippet`, quoting both on failure.
fn assert_holds(text: &str, snippet: &str) {
    assert!(text.contains(snippet), "expected\n{snippet}\nin\n{text}");
}

/// Assert `text` does not hold `snippet`.
fn assert_lacks(text: &str, snippet: &str) {
    assert!(!text.contains(snippet), "unexpected\n{snippet}\nin\n{text}");
}

/// A component that is nothing but `allOf: [$ref Hash]` is an alias of `Hash`,
/// and Fern drops the example written beside it: every argument typed by the
/// alias chain (a path parameter, an alias of an alias, the items of a body
/// array) is worked with `Hash`'s example. A property-level `allOf: [$ref
/// Model]` beside an object example is worked as the model's own required
/// fields alone.
const ALIAS_CHAIN: &str = "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /blocks/{id}:
    get:
      operationId: get_block
      tags: [blocks]
      parameters:
        - {name: id, in: path, required: true, schema: {$ref: '#/components/schemas/BlockId'}}
        - {name: plain, in: query, schema: {$ref: '#/components/schemas/Hash'}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /leases/{id}:
    get:
      operationId: get_lease
      tags: [leases]
      parameters:
        - {name: id, in: path, required: true, schema: {$ref: '#/components/schemas/LeaseId'}}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /leases:
    post:
      operationId: get_leases
      tags: [leases]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [ids, descriptor]
              properties:
                ids: {type: array, items: {$ref: '#/components/schemas/LeaseId'}}
                descriptor: {$ref: '#/components/schemas/Descriptor'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    Hash:
      type: string
      pattern: '^[0-9a-f]{8}$'
      example: aaaa1111
    BlockId:
      description: A block's hash.
      allOf:
        - $ref: '#/components/schemas/Hash'
      example: bbbb2222
    TxId:
      allOf:
        - $ref: '#/components/schemas/Hash'
      example: cccc3333
    LeaseId:
      allOf:
        - $ref: '#/components/schemas/TxId'
    Descriptor:
      type: object
      required: [constraints]
      properties:
        constraints:
          example: {limit: preferred}
          allOf:
            - $ref: '#/components/schemas/Constraint'
    Constraint:
      type: object
      properties:
        limit: {type: string, enum: [required, preferred], example: preferred}
";

#[test]
fn an_alias_chain_is_worked_with_its_root_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), ALIAS_CHAIN, mode);
        let reference = read(&out, "reference.md");
        let blocks = read(&out, "src/fern/blocks/client.py");
        let leases = read(&out, "src/fern/leases/client.py");
        // The alias's own example is never the worked value.
        for text in [&reference, &blocks, &leases] {
            assert_lacks(text, "bbbb2222");
            assert_lacks(text, "cccc3333");
        }
        assert_holds(
            &reference,
            "client.blocks.get_block(\n    id=\"aaaa1111\",\n    plain=\"aaaa1111\",\n)",
        );
        assert_holds(&blocks, "id=\"aaaa1111\",\n");
        assert_holds(
            &reference,
            "client.leases.get_lease(\n    id=\"aaaa1111\",\n)",
        );
        assert_holds(&leases, "id=\"aaaa1111\",\n");
        // The body array's items and the annotated model, in the docstring.
        assert_holds(&leases, "ids=[\"aaaa1111\"],\n");
        assert_holds(&leases, "descriptor=Descriptor(\n");
        assert_holds(&leases, "constraints=Constraint(),\n");
        assert_lacks(&leases, "limit=");
    }
}

/// A property written as `{description, allOf: [$ref id]}` (peertube's
/// `Video.id`), reached by a JSON pointer as a path parameter, the items of a
/// required query array and a required body property: the pair passes `id`'s
/// declared `42` each time, where crozier synthesized `1` from its `minimum`.
const DESCRIBED_ALIAS: &str = "\
openapi: 3.0.0
info: {title: Videos, version: \"1\"}
paths:
  /videos/{videoId}/rating:
    get:
      operationId: get_rating
      tags: [videos]
      parameters:
        - name: videoId
          in: path
          required: true
          schema: {$ref: '#/components/schemas/Video/properties/id'}
        - name: videoIds
          in: query
          required: true
          schema:
            type: array
            items: {$ref: '#/components/schemas/Video/properties/id'}
        - name: after
          in: query
          schema: {$ref: '#/components/schemas/Video/properties/id'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /redundancy:
    post:
      operationId: add_redundancy
      tags: [videos]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [videoId]
              properties:
                videoId: {$ref: '#/components/schemas/Video/properties/id'}
      responses:
        '204': {description: ok}
components:
  schemas:
    id:
      type: integer
      minimum: 1
      example: 42
    Video:
      type: object
      properties:
        id:
          description: The video's id.
          allOf:
            - $ref: '#/components/schemas/id'
        name: {type: string}
";

#[test]
fn a_described_scalar_alias_is_worked_with_the_referenced_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), DESCRIBED_ALIAS, "python-enums");
    let reference = read(&out, "reference.md");
    let client = read(&out, "src/fern/videos/client.py");
    assert_holds(
        &reference,
        "client.videos.get_rating(\n    video_id=42,\n    video_ids=[\n        42\n    ],\n)",
    );
    assert_holds(
        &reference,
        "client.videos.add_redundancy(\n    video_id=42,\n)",
    );
    assert_holds(
        &client,
        "video_id=42,\n            video_ids=[42],\n        )",
    );
    assert_holds(
        &client,
        "client.videos.add_redundancy(\n            video_id=42,\n",
    );
    // The optional parameter stays out of the minimal call (ruling 4).
    assert_lacks(&reference, "after=");
    assert_lacks(&client, "after=42");
}

/// A required body property naming `RunTags`, an undiscriminated `oneOf` of
/// `$ref RunTag` (exampled) and an array of it, declaring no example itself:
/// the pair passes the referenced member's example. A union whose first member
/// is an unexampled enum is worked by the later member declaring an example: a
/// date-time, spelled as Fern spells an instant.
const MEMBER_EXAMPLES: &str = "\
openapi: 3.0.0
info: {title: Runs, version: \"1\"}
paths:
  /runs/{runId}/tags:
    post:
      operationId: add_run_tags
      tags: [runs]
      parameters:
        - {name: runId, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [tags, timing]
              properties:
                tags: {$ref: '#/components/schemas/RunTags'}
                timing:
                  allOf:
                    - $ref: '#/components/schemas/Timing'
                  description: When the change applies.
      responses:
        '204': {description: ok}
  /runs/{runId}/change:
    post:
      operationId: change_run
      tags: [runs]
      parameters:
        - {name: runId, in: path, required: true, schema: {type: string}}
      requestBody:
        required: true
        content:
          application/json:
            schema:
              oneOf:
                - $ref: '#/components/schemas/PlanChange'
                - $ref: '#/components/schemas/CustomChange'
      responses:
        '204': {description: ok}
components:
  schemas:
    RunTag:
      type: string
      maxLength: 128
      example: user_123456
    RunTags:
      oneOf:
        - $ref: '#/components/schemas/RunTag'
        - type: array
          items: {$ref: '#/components/schemas/RunTag'}
    Timing:
      oneOf:
        - $ref: '#/components/schemas/TimingEnum'
        - type: string
          format: date-time
          example: '2023-01-01T01:01:01.001Z'
    TimingEnum:
      type: string
      enum: [immediate, next_billing_cycle]
    PlanChange:
      type: object
      required: [timing, plan]
      properties:
        timing:
          allOf:
            - $ref: '#/components/schemas/Timing'
          description: When the change applies.
        plan: {type: string}
    CustomChange:
      type: object
      required: [custom]
      properties:
        custom: {type: string}
";

#[test]
fn a_union_is_worked_by_the_member_declaring_an_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), MEMBER_EXAMPLES, mode);
        let reference = read(&out, "reference.md");
        let client = read(&out, "src/fern/runs/client.py");
        assert_holds(
            &reference,
            "client.runs.add_run_tags(\n    run_id=\"runId\",\n    tags=\"user_123456\",\n    \
             timing=datetime.datetime.fromisoformat(\"2023-01-01T01:01:01+00:00\"),\n)",
        );
        assert_holds(
            &client,
            "tags=\"user_123456\",\n            timing=datetime.datetime.fromisoformat(\n                \
             \"2023-01-01 01:01:01+00:00\",\n            ),",
        );
        // A model field typed by the union is worked the same way.
        assert_holds(
            &reference,
            "request=PlanChange(\n        \
             timing=datetime.datetime.fromisoformat(\"2023-01-01T01:01:01+00:00\"),\n        \
             plan=\"plan\",\n    ),",
        );
        for text in [&reference, &client] {
            assert_lacks(text, "tags=\"tags\"");
            assert_lacks(text, "IMMEDIATE");
            assert_lacks(text, "timing=\"immediate\"");
        }
    }
}

/// A required property naming a union with a `null` member, `anyOf: [$ref
/// EngineIds (exampled), string, null]`: the pair passes `None`, not the
/// member's example. `wibus-wee/cradle-app`'s OpenAI simulator declares
/// `CompactResponseMethodPublicBody.model` this way.
const NULLABLE_UNION_MEMBER_EXAMPLE: &str = "\
openapi: 3.1.0
info: {title: Digests, version: \"1\"}
paths:
  /digests:
    post:
      operationId: create_digest
      tags: [digests]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/DigestBody'}
      responses:
        '204': {description: ok}
components:
  schemas:
    DigestBody:
      type: object
      required: [engine]
      properties:
        engine: {$ref: '#/components/schemas/DigestEngine'}
    DigestEngine:
      description: The engine that writes the digest.
      anyOf:
        - $ref: '#/components/schemas/EngineIds'
        - type: string
        - type: 'null'
    EngineIds:
      anyOf:
        - type: string
        - type: string
          enum: [swift-1, steady-1]
      example: steady-1
";

#[test]
fn a_nullable_union_is_not_worked_by_its_member_s_example() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), NULLABLE_UNION_MEMBER_EXAMPLE, mode);
        let reference = read(&out, "reference.md");
        let client = read(&out, "src/fern/digests/client.py");
        assert_holds(
            &reference,
            "client.digests.create_digest(\n    engine=None,\n)",
        );
        for text in [&reference, &client] {
            assert_lacks(text, "steady-1\"");
        }
    }
}

/// A union member's required nullable property written as `{type: object,
/// allOf: [$ref FlatPrice], nullable: true, example: {...}}`: the pair drops
/// the example beside the `allOf` and passes `None` in its Markdown (crozier's
/// docstring passes it too, `docstring-required-nullable-none`).
const NULLABLE_ALIAS_EXAMPLE: &str = "\
openapi: 3.0.0
info: {title: Catalog, version: \"1\"}
paths:
  /addons:
    post:
      operationId: create_addon
      tags: [catalog]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [rate_cards]
              properties:
                rate_cards:
                  type: array
                  items: {$ref: '#/components/schemas/RateCard'}
      responses:
        '204': {description: ok}
components:
  schemas:
    RateCard:
      oneOf:
        - $ref: '#/components/schemas/RateCardFlatFee'
        - $ref: '#/components/schemas/RateCardUsage'
      discriminator:
        propertyName: type
        mapping:
          flat_fee: '#/components/schemas/RateCardFlatFee'
          usage: '#/components/schemas/RateCardUsage'
    RateCardFlatFee:
      type: object
      required: [type, key, price]
      properties:
        type: {type: string, enum: [flat_fee]}
        key: {type: string, example: seat}
        price:
          type: object
          allOf:
            - $ref: '#/components/schemas/FlatPrice'
          nullable: true
          description: The price; null when free.
          example: {type: flat, amount: '100'}
    RateCardUsage:
      type: object
      required: [type, key]
      properties:
        type: {type: string, enum: [usage]}
        key: {type: string}
    FlatPrice:
      type: object
      required: [type, amount]
      properties:
        type: {type: string, enum: [flat]}
        amount: {type: string}
";

#[test]
fn a_nullable_alias_property_drops_the_example_beside_it() {
    let dir = tempfile::tempdir().expect("tempdir");
    for mode in ["python-enums", "literals"] {
        let out = generate(dir.path(), NULLABLE_ALIAS_EXAMPLE, mode);
        let reference = read(&out, "reference.md");
        assert_holds(
            &reference,
            "RateCard_FlatFee(\n            key=\"seat\",\n            price=None,\n        )",
        );
        assert_holds(&reference, "from fern import FernApi, RateCard_FlatFee\n");
        for text in [&reference, &read(&out, "src/fern/catalog/client.py")] {
            assert_lacks(text, "FlatPrice(");
            assert_lacks(text, "amount=\"100\"");
        }
    }
}

/// Two inline `allOf` bodies over a `$ref` parent: one requiring nothing of it
/// (the parent's `company_id` is passed first everywhere), and one requiring a
/// second parent's optional fields (that parent's fields first in the
/// docstring, then `company_id`, then the body's own; `company_id` first in
/// `reference.md`).
const COMPOSED_BODIES: &str = "\
openapi: 3.0.3
info: {title: Books, version: \"1\"}
paths:
  /costs:
    post:
      operationId: create_cost
      tags: [costs]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - type: object
                  required: [amount, incurred_date]
                  properties:
                    amount: {type: integer, example: 10000}
                    incurred_date: {type: string, example: '2025-04-01'}
                    memo: {type: string}
      responses:
        '204': {description: ok}
  /sales:
    post:
      operationId: create_sale
      tags: [sales]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              allOf:
                - $ref: '#/components/schemas/WithCompanyId'
                - type: object
                  required: [customer_id, subject, method]
                  properties:
                    method: {type: string, example: automatic}
                - $ref: '#/components/schemas/SaleBase'
      responses:
        '204': {description: ok}
components:
  schemas:
    WithCompanyId:
      type: object
      required: [company_id]
      properties:
        company_id: {type: integer, example: 1}
    SaleBase:
      type: object
      properties:
        customer_id: {type: integer, example: 1001}
        subject: {type: string, example: Sale}
        note: {type: string}
";

#[test]
fn a_composed_body_passes_its_parents_where_the_pair_does() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), COMPOSED_BODIES, "python-enums");
    let reference = read(&out, "reference.md");
    let costs = read(&out, "src/fern/costs/client.py");
    let sales = read(&out, "src/fern/sales/client.py");
    assert_holds(
        &reference,
        "client.costs.create_cost(\n    company_id=1,\n    amount=10000,\n    \
         incurred_date=\"2025-04-01\",\n)",
    );
    assert_holds(
        &costs,
        "client.costs.create_cost(\n            company_id=1,\n            amount=10000,\n",
    );
    assert_holds(
        &reference,
        "client.sales.create_sale(\n    company_id=1,\n    customer_id=1001,\n    \
         subject=\"Sale\",\n    method=\"automatic\",\n)",
    );
    assert_holds(
        &sales,
        "client.sales.create_sale(\n            customer_id=1001,\n            \
         subject=\"Sale\",\n            company_id=1,\n            method=\"automatic\",\n",
    );
}

/// The arguments crozier writes on purpose where the pair writes another
/// value: an optional query parameter typed by an alias of an exampled scalar
/// (`$ref AssetId`, `AssetId: allOf: [$ref Hash]`) and one typed `oneOf: [$ref
/// Category, array of Category]` stay out of the minimal call (ruling 4); a
/// path parameter renamed for a body property of its name keeps its declared
/// ULID, where the body's required typeless `payload` leaves the pair without an
/// example to work; a required list of 128-digit proofs is written valid and wrapped,
/// beside a required read-only property crozier passes.
const DEPARTURES: &str = "\
openapi: 3.0.3
info: {title: Ledger, version: \"1\"}
paths:
  /balances:
    get:
      operationId: get_balances
      tags: [balances]
      parameters:
        - {name: height, in: query, required: true, schema: {type: integer, example: 7}}
        - {name: asset, in: query, schema: {$ref: '#/components/schemas/AssetId'}}
        - name: category
          in: query
          schema:
            oneOf:
              - $ref: '#/components/schemas/Category'
              - type: array
                items: {$ref: '#/components/schemas/Category'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
  /apps/{id}/webhook:
    post:
      operationId: app_webhook
      tags: [apps]
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
            pattern: '^[0-7][0-9A-HJKMNP-TV-Z]{25}$'
            example: 01G65Z755AFWAKHE12NY0CQ9FH
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [id, payload]
              properties:
                id: {type: string, example: evt_1}
                payload: {}
      responses:
        '204': {description: ok}
  /transactions/validate:
    post:
      operationId: validate_tx
      tags: [debug]
      requestBody:
        required: true
        content:
          application/json:
            schema: {$ref: '#/components/schemas/Transaction'}
      responses:
        '200': {description: ok, content: {application/json: {schema: {type: string}}}}
components:
  schemas:
    Hash:
      type: string
      pattern: '^[0-9a-f]{8}$'
      example: aaaa1111
    AssetId:
      allOf:
        - $ref: '#/components/schemas/Hash'
    Category:
      type: integer
      example: 15
    Proof:
      type: string
      pattern: '^[0-9a-fA-F]{128}$'
    TransactionBase:
      type: object
      required: [fee, proofs, sender]
      properties:
        fee: {type: integer, example: 100}
        proofs:
          type: array
          items: {$ref: '#/components/schemas/Proof'}
        sender:
          type: string
          readOnly: true
          example: thr1sender
    Transaction:
      allOf:
        - $ref: '#/components/schemas/TransactionBase'
        - type: object
          properties:
            memo: {type: string}
";

/// `reference.sh MODE`: generate the tree with the crozier under test, then
/// write back the values MODE says the pair writes in each worked example
/// (`pair`), or a value no departure explains (`stray`).
#[cfg(unix)]
const REFERENCE: &str = r#"#!/bin/sh
set -eu
"$CROZIER_UNDER_TEST" generate python --spec openapi.yml --output "$CROZIER_REFERENCE_OUTPUT" \
  --package-name fern --project-name ledger --no-config >/dev/null
python3 - "$CROZIER_REFERENCE_OUTPUT" "$1" <<'PY'
import pathlib, re, sys
root, mode = pathlib.Path(sys.argv[1]), sys.argv[2]
asset = {"pair": "aaaa1111", "stray": "bbbb2222"}[mode]
for path in [root / "README.md", root / "reference.md", *root.glob("src/fern/**/client.py")]:
    text = path.read_text()
    markdown = path.suffix == ".md"
    text = re.sub(
        r'(\n( *)height=7,)',
        lambda m: f'{m.group(1)}\n{m.group(2)}asset="{asset}",\n{m.group(2)}category=15,',
        text,
    )
    text = text.replace('id_path_param="01G65Z755AFWAKHE12NY0CQ9FH"', 'id_path_param="idPathParam"')
    text = re.sub(r'\n *sender="thr1sender",', "", text)
    text = re.sub(
        r'proofs=\[\n( *)"a{128}"\n( *)\],',
        lambda m: (f'proofs=[\n{m.group(1)}"proofs"\n{m.group(2)}],' if markdown else 'proofs=["proofs"],'),
        text,
    )
    path.write_text(text)
PY
"#;

#[cfg(unix)]
fn write(root: &Path, rel: &str, text: &str) {
    let path = root.join(rel);
    std::fs::create_dir_all(path.parent().expect("a parent")).expect("mkdir");
    std::fs::write(path, text).expect("write");
}

/// The certified pair's own trees for a document of these shapes
/// (`docs/fern-measurements/worked-examples/spec-pool-departures`), in both enum
/// modes: every difference is a departure pinned in
/// `tests/fixtures/departures-ledger.tsv`. `rename_app` is `app_webhook` without
/// its typeless property: the pair keeps the declared ULID there.
#[test]
fn the_certified_pair_s_trees_differ_only_by_the_ledger_s_departures() {
    let ulid = "    id_path_param=\"01G65Z755AFWAKHE12NY0CQ9FH\",\n";
    let webhook = format!("client.apps.app_webhook(\n{ulid}");
    let rename = format!("client.apps.rename_app(\n{ulid}    id=\"evt_1\",\n)");
    super::worked_examples::holds(
        "spec-pool-departures",
        &[
            ("renamed-path", "reference.md", &webhook),
            ("renamed-path", "reference.md", &rename),
            (
                "minimal-call",
                "reference.md",
                "client.balances.get_balances(\n    height=7,\n)",
            ),
            ("nullable", "reference.md", "            price=None,\n"),
        ],
    );
}

#[test]
fn crozier_writes_these_calls_on_purpose() {
    let dir = tempfile::tempdir().expect("tempdir");
    let out = generate(dir.path(), DEPARTURES, "python-enums");
    let reference = read(&out, "reference.md");
    let balances = read(&out, "src/fern/balances/client.py");
    assert_holds(
        &reference,
        "client.balances.get_balances(\n    height=7,\n)",
    );
    assert_lacks(&balances, "asset=\"");
    assert_lacks(&balances, "category=15");
    assert_holds(&reference, "id_path_param=\"01G65Z755AFWAKHE12NY0CQ9FH\",");
    let proof = format!(
        "proofs=[\n                \"{}\"\n            ],",
        "a".repeat(128)
    );
    assert_holds(&read(&out, "src/fern/debug/client.py"), &proof);
}

// llmlint: ignore[expensive_tests_stay_behind_their_own_edge] One `crozier compare` over a three-operation document with two reference generators, about a second, on the crozier-e2e edge every compare journey shares; splitting that edge is the drafted follow-up "Give crozier-e2e's generator-replay journeys an Nx edge narrower than e2eReads".
#[cfg(unix)]
#[test]
fn compare_explains_the_pair_s_calls_by_their_departures_and_nothing_else() {
    use std::os::unix::fs::PermissionsExt;
    let repo = tempfile::tempdir().expect("repo tempdir");
    let root = repo.path();
    write(root, "openapi.yml", DEPARTURES);
    write(root, "reference.sh", REFERENCE);
    std::fs::set_permissions(
        root.join("reference.sh"),
        std::fs::Permissions::from_mode(0o755),
    )
    .expect("chmod");
    let generators: String = ["pair", "stray"]
        .iter()
        .map(|mode| format!("  {mode}:\n    reference:\n      command: ./reference.sh {mode}\n"))
        .collect();
    write(
        root,
        "crozier.yml",
        &format!(
            "spec: ./openapi.yml\noutput: ./sdk\npackage-name: fern\nproject-name: ledger\n\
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
    let pair = result("pair");
    assert_eq!(pair["status"], "matched", "{pair:#}");
    let applied: Vec<(String, String)> = pair["comparison"]["departures"]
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
        ("minimal-worked-call-optional-parameter", "reference.md"),
        (
            "minimal-worked-call-optional-parameter",
            "src/fern/balances/client.py",
        ),
        ("schema-rejected-name-example", "src/fern/apps/client.py"),
        ("schema-rejected-name-example", "src/fern/debug/client.py"),
        ("allof-required-body-argument", "src/fern/debug/client.py"),
    ] {
        assert!(
            applied.iter().any(|found| found.0 == id && found.1 == file),
            "{id} in {file}: {applied:?}"
        );
    }
    // Any other value the pair might pass is no departure.
    let stray = result("stray");
    assert_eq!(stray["status"], "mismatched", "{stray:#}");
    assert!(
        stray["comparison"]["differing"]
            .as_array()
            .expect("differing")
            .iter()
            .any(|path| path == "src/fern/balances/client.py"),
        "{stray:#}"
    );
    assert_eq!(output.status.code(), Some(3), "{report:#}");
}

sdk_env_full_schema!("spec_pool_examples.rs";
    an_alias_chain_is_worked_with_its_root_example,
    a_described_scalar_alias_is_worked_with_the_referenced_example,
    a_union_is_worked_by_the_member_declaring_an_example,
    a_nullable_alias_property_drops_the_example_beside_it,
    a_nullable_union_is_not_worked_by_its_member_s_example,
    a_composed_body_passes_its_parents_where_the_pair_does,
    the_certified_pair_s_trees_differ_only_by_the_ledger_s_departures,
    crozier_writes_these_calls_on_purpose,
    #[cfg(unix)]
    compare_explains_the_pair_s_calls_by_their_departures_and_nothing_else,
);
