# Byte-match gap measurements at the certified pair

These are the measurements the gap-ledger spike made, kept as records so that
every ledger row derived from them cites the record that holds its
measurement. `tools/surface-census/byte-match-ledger.py` reads them. They are
point-in-time: they describe crozier `main` at `99b13e932e` (v0.0.180, built
with `cargo build --release`) against the certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0 (`assets/scaffolding/metadata.json`), on 2026-12-01.
No script in this repository rebuilds them, the request-validation sweep apart
([its command](#rebuilding-the-request-validation-sweep)). A later generator change makes a
row stale, so `closeout` re-measured them over the finished tree before it
landed the ledger: see [the closeout re-measurement](#closeout-re-measurement-2026-12-04),
which supersedes the spike's figures where the two differ, and
[its confirmation at the finished tree](#confirmed-at-the-finished-tree-2026-12-06).

Every pair tree used came from the certified-tree store
(`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/`) or was
generated in this spike through `tools/fern-goldens/fern-references.py`'s
`run_fern`, which publishes into that store. Each tree's
`.fern/metadata.json` read 5.216.0 / 5.42.0.

## The records

| File | One row per | What it measured |
| --- | --- | --- |
| [`comparisons.tsv`](comparisons.tsv) | screened document and enum mode | `crozier compare` of crozier at main against the pair's tree: `match`, `differs` (with the differing files), `crozier-refuses`, `fern-refuses`, `fern-timeout`, or `not-measured-sibling-missing` |
| [`causes.tsv`](causes.tsv) | gap (`gap_id`) | one attributed cause of a `differs` comparison: what the pair writes, what crozier writes, the cause in the document and crozier's source, each value's validity, the nearest departure and an assessment against the standing rulings |
| [`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv) | crozier refusal read | why crozier refuses a document the pair generates |
| [`golden-request-validation.tsv`](golden-request-validation.tsv) | gap (`gap_id`) | worked calls of a registered golden that a Prism 5.14.2 mock rejects under full request validation |
| [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) | gap (`gap_id`) | a registered golden's SDK failing at run time, run against crozier's and the pair's tree |
| [`example-combination-controls.tsv`](example-combination-controls.tsv) | control | before/after removal controls of the open example combinations, re-taken at closeout |
| [`fern-generations.tsv`](fern-generations.tsv) | Fern generation | every Fern generation the spike ran, and the two closeout ran for the reconstructed harbor controls, with its exit, UTC window, generation time and lock wait |
| [`registered-unmatched.tsv`](registered-unmatched.tsv) | file a registered golden lists `unmatched` | its cause and classification (manager ruling c19.0) |

`assessment` reads `fern-more-useful` (match Fern), `crozier-more-useful`
(keep crozier as a catalogued departure), `fern-defect` (keep crozier,
catalogue it) or `unclear` (a ruling or closer reading is needed).

## How each was measured

**Comparisons.** The certified screen
(`docs/openapi-surface/witness-search-combinations-schemas/certified.tsv`)
records 105 documents as differing from the pair at older Fern versions. The
20 with a cached pair tree were compared directly. The other 85 were generated
at the pair in both enum modes (170 runs, `cs-*` in `fern-generations.tsv`).
The continuation's six documents recorded as differing
(`witness-search-fixture-only-schemas-continuation/census.tsv`) were
re-generated (`ct-*`). `pair_tree` says which. A comparison whose document's
relative `$ref` names a sibling file the screen never acquired measures
nothing and reads `not-measured-sibling-missing`.

**Causes.** Each `differs` comparison's diff was read against the document and
crozier's source and split into causes. A cause seen in both modes lists both.
`pair_writes` and `crozier_writes` are short excerpts of the two generated
trees at the differing line, enough to identify the difference. Validity was
read against the value's schema, with jsonschema 4.x where it is stated.

**Golden request validation.** Every worked call of the 426 registered goldens
(16,082 calls) was sent from crozier's generated SDK to a Prism 5.14.2 mock of
the golden's document with request validation on. 728 were rejected, over 124
goldens. Each rejection was attributed to a cause; this record keeps the
causes that are a crozier example value (`invalid-example-value`,
`omitted-required-argument`) or a serialization defect of the generated
runtime (`wire-serialization`). `same_as_pair` says whether the pair's SDK
sends the same rejected request.

**Runtime failures.** Each was run against crozier's tree and the pair's tree
for the same golden. The pair's tree fails each one identically.

## Closeout re-measurement (2026-12-04)

Re-taken over the finished tree against the same pair, reusing the
certified-tree store and running no Fern. The comparisons are crozier at
`227118951b` (this node's fixes on `main` `333d250650`, built with
`cargo build --release`); the request validation and runtime checks ran on
`333d250650`, whose fixes touch none of the shapes they measure. The ledger script derives each row's state from these
re-taken records.

**Comparisons.** `crozier compare` of every document with a stored pair tree
(174 documents, 337 document×mode rows), run from a scratch working directory
(the repository's own Ruff config excludes `docs/` and `templates/`, which would
leave those generated packages unformatted), with the reference command copying
the stored tree and pruning `__pycache__`: 283 `match`, 28 `differs`, 12
`fern-refuses`, 10 `crozier-refuses`, 4 `not-measured-sibling-missing`. 137
documents match in both modes. Of the spike's 73 attributed documents, 70 now
match. `comparisons.tsv` gains `screens`, `pair_tree`, `fern_exit` and
`refusal_class`. Six documents the pair refuses (`fern-refuses`) are generated
by crozier in both its modes. Decided by evidence (manager ruling a19): Fern's
diagnostics name the documents' own invalid examples (the `example-*` classes of
[`docs/fern-refusals/classes.tsv`](../fern-refusals/classes.tsv)), so crozier's
default mode generating them is what those classes record, while
`--fern-strict`, which should refuse them as the classes do, generates them —
a valid difference for the fix node, one `residual-ruled` row each.

**Causes.** The 15 newly settled documents that differ were attributed the
spike's way (diff read against the document and crozier's source). `causes.tsv`
gains `classification` (manager ruling a18): `valid-difference-to-fix` (handed
to the fix node a18 adds; `fix_hint` names the code), `fern-defect` (to be
catalogued as a departure) or `fixed`. A cause whose document now byte-matches
in every mode it was seen in is closed by the comparison alone.
`crozier-refusal-causes.tsv` gains `classification` for the three documents
crozier refuses for a `null` where the pair reads it as absent.

**Golden request validation.** Superseded by the
[re-take below](#request-validation-re-taken-2026-12-06), which drives the
root-client calls this run skipped and reads the violations it missed. As first
taken: every worked call of the 427 registered goldens,
in each mode it is registered in (610 golden×mode runs; 563 ran, 20,781 calls),
sent from crozier's SDK to a Prism 5.14.2 mock with request validation on; 252
calls were rejected on a `request` location (a `500` carrying only `response`
locations is the mock's own response validation and is not counted). The
harness is the spike's, extended to the hand-authored goldens and multi-file
corpora. `golden-request-validation.tsv` gains `finished_rejected` — the calls
of the gap's operation still rejected (for a gap whose `pointer` names no
operation, every rejected call of its golden no operation-pointed gap claims,
so it errs toward keeping a gap open) — and `classification`. Of its 137 rows,
63 were then `0`; 36 were the known Fern bugs below; 29 were
`valid-difference-to-fix` (8 of them new at closeout, gap ids naming the
golden), 7 `fern-defect` runtime serializations both SDKs share, and 2
unsatisfiable schemas. 47 runs errored in the harness (webhook-only documents
Prism serves no operation for, external `$ref`s it cannot resolve, a start-up
over the 400 s bound); the two gaps of goldens with no run keep the spike's
measurement.

**Runtime failures.** All seven pass over the finished tree
(`finished_tree`).

**Registered goldens' unmatched files.** At closeout, komga's 16 and
webflow-v2's 45 `unmatched` files (`crates/crozier-e2e/tests/e2e.rs`), each
with its cause from a `crozier compare` of the committed source against the
pair's tree. The fix node closed every one: both lists are empty on the
finished tree, and the goldens' byte-match tests hold every file
([below](#fix-node-unmatched-files)).

**Example-combination controls.** All 11 re-taken on 2026-12-05 with crozier
at `2cef5bd340` (`cargo build -p crozier`), each a `crozier compare` against
Fern's tree at the pair; every one matches, 0 differing files
([below](#example-combination-controls)).

### Confirmed at the finished tree (2026-12-06)

The figures above were taken on earlier commits. Each was confirmed on
crozier at `1c42f8f150` (`cargo build --release`), the last commit to change
`src/`, against the same certified-tree store, with no Fern run:

- **Comparisons:** all 325 document×mode rows with a stored pair tree were
  re-compared and re-assembled under the same rules. The result equals
  `comparisons.tsv` byte for byte: 283 `match`, 28 `differs`,
  10 `crozier-refuses`, 4 `not-measured-sibling-missing`. The 12
  `fern-refuses` rows have no pair tree. All six of their documents generate
  in both modes, both with and without `--fern-strict`.
- **Request validation and runtime failures:** both were measured on
  `333d250650` (request validation re-taken over every golden since:
  [below](#request-validation-re-taken-2026-12-06)). Every registered golden×mode was generated with that binary
  and with `1c42f8f150`: 624 byte-identical trees over all 435 goldens; two
  runs (`folio-mod-authtoken`, `raybot` in python-enums) exit 1 under both.
  Both records therefore describe the finished tree.
- **Rows 7300–7308:** these were registered after that run, so each was
  request-validated at `1c42f8f150` (18 golden×mode runs, 402 calls).
  - Only `spdustin-nws-api` has rejections: two per mode, both on the
    `gridpoint` path value `0,0`. That value satisfies the declared schema
    (`type: string`, `pattern: ^\d{1,2},\d{1,2}$`); the mock splits a comma in
    a simple-style path value into an array and then reports
    `must be string`. That is a mock artefact, not a crozier value, so it adds
    no gap row.
  - `ft-aslan-downite` and `scaleapi-llm-engine` call only root-client
    methods, which the driver then skipped, so they recorded 0 endpoints, as
    84 earlier golden×mode runs did. The
    [re-take below](#request-validation-re-taken-2026-12-06) drives them.
- **Example-combination controls:** the ten controls with a stored pair tree
  re-compare to the committed rows, with the same files compared, 0 differing
  and the same departures applied. `before-mockserver` reads the registered
  golden, which the weekly comparison's whole-suite gate below passes.
- **Weekly comparison:** `weekly.py apply` and `decide` ran at `1c42f8f150`
  on a fresh copy of the cached closeout bundle, repointed there. Of 427
  gates, 0 failed and 0 could not run. The whole `crozier-e2e` suite gave
  1,284 passed and 123 skipped. `apply` regenerated the departures ledger and
  the invalid-example inventory, and the tree did not change.

### Request validation re-taken (2026-12-06)

The first closeout run missed two kinds of calls. Root-client calls
(`client.<method>(…)`, an operation in no sub-client group) were never driven,
because the live-e2e driver recognised only `client.<sub>.<method>(…)`. That
left 84 golden×mode runs over 58 goldens, and `ft-aslan-downite` and
`scaleapi-llm-engine`, at 0 endpoints, and skipped the root calls of 44 mixed
goldens. Second, a violation Prism reports only in its generated `422`
`application/problem+json` body (`validation`) was not read; Prism uses the
`sl-violations` header only when the spec declares its own validation response.
So, for example, amazonaws.com-cloudfront's nine body-less calls read as
accepted.

`tests/live_e2e/_driver.py` now drives root-client calls, keyed by their bare
method name; `test_root_client_endpoint_is_driven_for_real` holds it. The
harness reads the violation body too. Then every registered golden was re-taken
with crozier built at `24a828bf98` (`cargo build --release`; its `src/`,
`templates/`, `assets/` and `Cargo.lock` equal `1c42f8f150`'s), against the same Prism 5.14.2 mock with request validation
on: 628 golden×mode runs over 436 goldens. 581 runs ran, with 23,927 calls over
23,724 documented endpoints, and **no run records 0 endpoints**.
`ft-aslan-downite` drives 23 endpoints per mode and `scaleapi-llm-engine` 66.
330 calls were rejected on a `request` location.

In that pass, 47 runs errored before any call was sent. Manager ruling c61.0
had each one attributed by cause. The ones caused by the harness or its
environment were fixed and re-run on the same binary, and each one still
standing has its reason here. Figures below are after the re-runs.

**Harness defects, fixed and re-run (31 runs).**

- *Wrong root document* (3 runs). A multi-file corpus lists every file
  under one name in `corpus-sources.tsv`. The harness took the first row,
  not the file `corpus_spec_url` names.
  - folio-mod-authtoken and raybot were generated from a fragment, so crozier
    rejected it (`missing openapi version field`).
  - huatuo-node-tree was served from `apis/v1/components.yaml`, so Prism found
    no operations.
  - huatuo-node-tree's root also refers to `../components.yaml`, so the harness
    now copies the whole corpus directory, not just the root's folder.
  - No other golden was affected: the three other multi-file corpora list
    their root first.
  - Re-run: folio-mod-authtoken 6 endpoints, raybot 33, huatuo-node-tree 8.
- *Dangling internal pointers* (20 runs over 16 goldens). The committed source
  holds `$ref`s to components it never defines. Each was checked against the
  source: for example, alma-france refers to
  `#/components/schemas/ApiResponse` 7 times, thrivecart to `ErrorResponse`
  32 times, and otoroshi has 94 such references. crozier and Fern generate
  without them, but Prism refuses the whole document (`MissingPointerError`).
  The served copy now turns each into `{}` (any value), or drops it where it is
  a path item, a parameter or an example. Every operation the document does
  define is then validated. The 16 goldens are alma-france,
  apivideo-android-uploader, billie, billie-entry, netgsm-sms, otoroshi,
  outreach, crystalshards-monorepo, francineo-easa-dxcomponents,
  samepage-network-openai-samepage, trueblocks-core, skool, skool-entry,
  spendesk, tally and thrivecart.
- *Sibling files the corpus does not hold* (4 runs over 3 goldens). The
  references are to example files (ballerina's `./examples/*.json` under
  `x-ms-examples`, tamoss's `vendor/bbc-tams/api/examples/*.json`) and to two
  GeoJSON schemas (ndw-accessibility-map). They are handled the same way,
  then validated.
- *Remote references* (4 runs). Prism 5.14.2's own fetch crashes under this
  Node (`… to be an instance of AbortSignal`), so the harness fetches each
  pinned, immutable URL with curl and serves a local copy. A fetched
  fragment's `#/` pointers that only the including document holds (ethereum's
  `base-types.yaml` for helios-verifiable-api) are pointed back at it.
  Re-run: fiware-context-generator 1 endpoint, helios-verifiable-api 12,
  mockserver 111 per mode.

Each re-run records what the served copy changed (`served_changes`: URLs
fetched, references dropped or emptied). 28 runs carry it.

**Environment, re-run with a longer bound (1 run).** ere-ps-app's Prism starts
in more than 400 s. With 1,800 s it serves, and 27 endpoints validate.

**Still not validated (15 runs, 12 goldens), and why:**

- *No worked call exists* (14 runs over 11 goldens). Each golden's
  `reference.md` documents 0 calls.
  - Nine declare no operation: `paths` is empty, and the adyen notification
    documents hold only `webhooks`. They are adyen-acs-notification,
    adyen-managed-risk-notification, adyen-report-notification,
    descope-authzcache, go-kratos-casbin-admin, googleapis-youtubeanalytics-v1,
    hasura-metadata, openapi-generator-model-deprecated and
    openapitools-openapi-generator-98d94419.
  - cyberark-conjur-api and onevoice route every path (37 and 119) through a
    sibling file that the corpus does not hold. Fern and crozier generate no
    endpoint for any of them.
  - Prism refuses all 14 (`No operations found in the current file`).
- *Prism cannot start* (1 run, bungie.net, 134 documented calls). Prism never
  listens on its 1.7 MB document, even with 1,800 s. Sampled at 100 s, its
  node process holds 98% CPU and 249 MB while it still prints `Starting
  Prism…`. That is Prism compute-bound on the document, not the harness or
  crozier. These calls are not validated.

After the re-runs: **628 golden×mode runs, 613 ran, 25,089 calls over 24,732
endpoints, no run at 0 endpoints**, and 437 calls rejected on a `request`
location.

Each rejection the first run did not see was attributed:

- **Existing u1 rows, now counted:** the calls of eight `known Fern bug`
  rows, whose `finished_rejected` the first run left at 0, now count:
  cloudfront's `xml-body-not-exposed` (7 operations, 9 calls), hashgraph-guardian's
  `nonstandard-octet-stream-body-not-exposed` (9), jhuapl's `text-body-not-exposed`
  (2), and one each for anchore.io, contribly-com, ecommerce-ai-skills-runtime,
  flask-example-heroku and mnahkies-openapi-code-generator-e2e.
- **New rows:**
  - `output:3a77d217bb1a/required-names-empty-undeclared-property`
    (ft-aslan-downite, a required property named `''`) and
    `output:cabb790bb6f9/required-names-undeclared-message` (nexmo-messages,
    `baseMessageType` requires an undeclared `message`). Both are the u1 class
    "`required` names an undeclared property": Fern's SDK and crozier's alike
    expose no argument for the property.
  - `example-value:3a77d217bb1a/files-form-part-not-array` (ft-aslan-downite).
    A multipart array part is sent as a JSON string, the
    `valid-difference-to-fix` class of the `secrets` and `request` form parts.
- **Mock artefacts, no row**, each shown valid against its schema:
  - **marimo and marimo-client-class-name**,
    `update_cell_outputs`. The schema is OpenAPI 3.1 `prefixItems` + `items:
    false` + `minItems: 2`. crozier's value (departure
    `schema-rejected-array-length-example`) validates under
    `jsonschema.Draft202012Validator` (jsonschema 4.26.0) with no error, and
    Fern's `[]` fails it (`[] is too short`). Prism ignores `prefixItems` and
    applies `items: false` to every item, which is exactly
    `Draft7Validator`'s two `False schema does not allow` errors.
  - **marimo-plugins**, its four `type: null` bodies. crozier sends
    `content=b"null"` with `application/json` (departure
    `required-null-json-body`), the one value the schema admits. Prism reads a
    literal `null` body as absent (`Body parameter is required`), so the row
    stays the departure, with `finished_rejected` 0.
  - **hashgraph-guardian**,
    `POST /policies/{policyId}/tag/{tagName}/blocks`. The document also
    declares `POST /policies/{policyId}/tag/{tag}/blocks`, the same templated
    path under another parameter name, with a required body. Prism routes the
    body-less call to that operation.
  - **confluentinc-schema-registry**, seven operations. These are placeholder
    snippets (`client.update_top_level_config(...)`), with no worked call. The
    body is typed `bytes` because the operation lists
    `application/octet-stream`, and the driver synthesizes the bytes, so no
    generated value is under test.

The re-runs' rejections were attributed the same way:

- **Measured for the first time:**
  - raybot's `command-inputs-required-missing` (1) and mockserver's u1
    `string-body-not-exposed` (2 per mode), until now `not-measured`.
  - Two new tamoss rows, `valid-difference-to-fix` (a18). Both are invalid
    under `jsonschema.Draft202012Validator`, and tamoss is OpenAPI 3.1.0.
    - `frame-rate-required-by-if-then`: the video essence parameters'
      `if`/`then` requires `frame_rate`, an optional SDK field the worked call
      omits.
    - `timerange-placeholder-fails-pattern`: the segment's `timerange` gets the
      placeholder `"timerange"`, which fails its pattern. The invalid-example
      inventory does not list this list-item argument.
- **Mock artefacts, no row:**
  - otoroshi's 100 request rejections are all on operations whose only body
    media type is `application/x-ndjson`. Prism reads such a body as a string:
    sending the valid ndjson line `{"a":1}` to a one-operation document whose
    `application/x-ndjson` schema is `{type: object}` returns `422`
    `Request body must be object`.
  - Its other 84 are response-side (Prism's own response validation), and are
    not counted.

#### New u1 rows checked against the pair (manager ruling a22)

Manager ruling a22 admits a new row to u1 only if crozier's output for its
operation byte-matches Fern's tree at the pair, with that comparison cited. Each
was run with `crozier compare` (crozier at `24a828bf98`), in the
closeout's comparison setup: a scratch `crozier.yml` naming the committed
source, whose `reference.command` copies the pair's tree.
`ft-aslan-downite`'s pair tree is the certified-tree store's
`fern-5.216.0_python-5.42.0/3a77d217bb1a…/{python_enums,literals}/tree`.
`nexmo-messages` has no store entry, so its reference is the committed golden
`tests/fixtures/nexmo-messages/expected` (`cliVersion` 5.216.0,
`fern_python_sdk_version` 5.42.0).

| document | mode | exit | files compared | differing | departures applied | outcome |
|---|---|---|---|---|---|---|
| ft-aslan-downite (`3a77d217bb1a`) | python-enums | 0 | 67 | 0 | 12 | match |
| ft-aslan-downite (`3a77d217bb1a`) | literals | 0 | 66 | 0 | 13 | match |
| nexmo-messages (`cabb790bb6f9`) | python-enums | 0 | 210 | 0 | 18 | match |
| mockserver (`a8d4a8acd35b`) | python-enums | 0 | 505 | 0 | 24 | match |
| mockserver (`a8d4a8acd35b`) | literals | 0 | 504 | 0 | 25 | match |

No departure touches either operation's signature or models. ft-aslan-downite's
departures all sit in the runtime core or `.fern/metadata.json`. nexmo-messages'
departures on `send_message` are `declared-example-over-placeholder`'s `text=`
example lines (`reference.md` 43, `client.py` 155 and 322, `README.md` 50 and
92). Neither SDK exposes the undeclared required property, so both rows stay
u1.

mockserver's `string-body-not-exposed`, first measured in the re-run above,
was checked against the pair the same way. No store entry exists, so the
references are the committed goldens. For python-enums that is
`tests/fixtures/mockserver/expected` (`cliVersion` 5.216.0, generator 5.42.0).
For literals it is that tree materialized with its `expected-literals/`
overlay, as `overlay_goldens.rs`'s `materialize` builds it: `expected/` minus
`src/fern/core/enum.py`, plus the overlay's files. Since `24a828bf98`, the
only change under `src/`, `templates/` or `assets/` is a reworded comment in
`src/ir.rs`. Both modes match. Neither the pair nor crozier exposes the
required `text/xml` or `application/graphql` string body on those methods, so
the row stays u1.

`golden-request-validation.tsv` now holds 142 rows. 73 read `0` and none
reads `not-measured`. The rest are classified: 38 `known-fern-matching-bug`, 32
`valid-difference-to-fix`, 7 `fern-defect` and 2 `unsatisfiable-schema`.

## Fix node (2026-12-07)

Manager rulings a18 and a19 hand closeout's `valid-difference-to-fix` rows to a
fix node. That node's finished tree was re-measured here, against the same
certified-tree store, with one Fern run (below) and no other.

**Comparisons.** Every `comparisons.tsv` row with a stored pair tree (325
document×mode rows) was re-compared with `crozier compare` (crozier at
`6a69ac710b` and again at `c76d12b872`, which gave the same 337 rows, `cargo build --release`), in the closeout's setup. 26 rows
changed, 13 documents in both modes, and none of the other 299 did. Seven
documents now `match` in both modes (`30d1f6be63dd`, `68028386d898`,
`8b192e3c8762`, `9aa05adffa32`, `ce1a891079fe`, `d27889ac89b5`,
`f6ee743e78f9`). The other six still differ, but only in the hunks of rows
classified otherwise:
`13674fa8b33c` (`nullable-member-discriminated-wrapper`), `3e72b04d9e7d` and
`61ee364c4204` (`form-reference-documents-whole-request`), `4e828cf153c4` (the
two dangling-mapping unions), `bddbfed903ec` (`tuple-min-items-anyof-items`)
and `e69dca9a046e` (`allof-inline-required-override`, which also keeps the
two required arguments first). The causes the fix node closed in those six
documents read `fixed` in `causes.tsv`. Three population-screen documents
(`30d1f6be63dd`, `f6ee743e78f9`, `68028386d898`) now byte-match, so their
`settlement.tsv` rows read `byte-matched`. Each one's key already has a
registered witness.

**Golden request validation.** For every gap of `golden-request-validation.tsv`
the fix node closed or reclassified, the golden's committed source was
generated with the same binary in both modes. Then
`crates/crozier-e2e/tests/e2e/worked_calls_validate.py`, the sdk_env
full-schema lane's validator (jsonschema 4.26.0, in the lane's
`crozier-worked-calls-validate` environment), ran each documented call and
validated the request it sent against its operation's whole schema. This
validator stands in for the spike's Prism harness, which is not committed.
raybot's multi-file source was bundled into one document first, because the
validator does not follow a path item's cross-file `$ref`.
The fixed, mock-artefact and unsatisfiable rows were re-taken at `2fe7643605`
(`cargo build`) in every mode their golden is registered in (31
golden×mode runs over 20 goldens, raybot excepted). Every gap's operation
was accepted, except where its row says otherwise.
raybot, and assemblyai's `b306bf44` golden again, were then validated at
`4e0ef9d82f` (`cargo build --release`; `src/`, `templates/`, `assets/` and
`Cargo.lock` equal `2fe7643605`'s) in python-enums and literals. raybot's
source was bundled into one document by inlining each path item and turning
every other cross-file `$ref` into a component. In each mode the validator
rejects only the gap's operation and accepts every other call:
- raybot: 98 calls accepted. The three `POST /commands` calls are rejected
  with `['inputs']: {'key': 'value'} is valid under each of
  {'$ref': '#/components/schemas/ScanLocationInputs'},
  {'$ref': '#/components/schemas/StopInputs'}`.
- assemblyai: 27 calls accepted. The five `POST /v2/transcript` calls are
  rejected with `Additional properties are not allowed ('audio_url',
  'speech_models' were unexpected)`.

In both goldens, a run with `--unsatisfiable` naming that operation exits 0
(`98 worked-call requests validate against their full schema, 3 unsatisfiable
ones are rejected`; for assemblyai, `27 … 5 …`).
Other rejections in those runs are all on operations outside these gaps, in
goldens the branch did not change. Each one is either a row already
classified as u1, `fern-defect` or `unsatisfiable-schema`, or one of three
calls no row names (rd-alliance's adjacent `{level}{int}` path variables,
nussknacker's undeclared `processProperties`, teldrive's unexposed
`teldrive_refresh` cookie). Under user ruling u1 (manager ruling c99.0)
each of those three is now its own `known-fern-matching-bug` row
(`output:c5da87bb95be/adjacent-path-variables-ambiguous`,
`output:895f35189bd7/undeclared-required-processproperties`,
`output:bb74a9e2/refresh-cookie-unexposed`), so the ledger names every
rejection. Any later fix is a follow-up.

- **Fixed (finished_rejected 0).** Every call of the gap's operation is
  accepted in both modes. Each row's `cause` says so.
  - Fixed by the fix node: tamoss `frame-rate-required-by-if-then` and
    `timerange-placeholder-fails-pattern` (3 calls each).
  - Already valid on the finished tree before the fix node: loonfs, get-a-room,
    malach, fergus (both rows), nussknacker `POST /api/migrate`, the seekstorm
    tuple body, rd-alliance's `PATCH` items and both free5gc `GlobalRanNodeId`
    calls.
- <a id="fix-node-mock-artefacts"></a>**Mock artefacts (no-change-owed,
  `docs/byte-match-ledger-decisions.tsv`).** crozier's bytes for these calls
  did not change, and the validator accepts the request they send in both modes:
  - gambitcomm's nested-array path value (Prism splits no nested array from a
    path).
  - The JSON multipart parts of ft-aslan-downite (`files`), gravitlauncher
    (`secrets`) and openparser-ocr (`request`). Prism 5.14.2 reads an untyped
    part as text, where OpenAPI's default content type for an object or array
    part is `application/json`.
  - komga's array `Accept` header parameter, which OpenAPI says SHALL be
    ignored.
  - sftpgo's `filenames`, svix's `event_types` and torrentarr's `kind`.
  - teldrive's `uploadId`: neither SDK documents a worked call for
    `putPublicShareUploadPart` (only the `(...)` form), and the rejected
    `string` value was the live-e2e driver's substitute.
- **Known Fern bugs matched (u1).** Each still rejected in both modes, with
  the same value in Fern's tree. Their causes are listed under
  [Known Fern bugs matched](#known-fern-bugs-matched-user-ruling-u1).
- **Unsatisfiable (no-change-owed).** raybot's `CommandInputs` `oneOf` lists
  bare `{type: object}` branches, and assemblyai's `TranscriptParams` `allOf`
  closes both branches with `additionalProperties: false`. See
  [the contradictory schemas](../departures/evidence/invalid-example-values/README.md#the-contradictory-schemas).

<a id="fix-node-unmatched-files"></a>**The registered goldens' unmatched files.** The fix node emptied both
`unmatched` lists: 106 paths in all, komga's 16 and webflow-v2's 45 in each
of `expected` and `expected-literals`. On the finished tree, `just
fixtures-diff komga` and `just fixtures-diff webflow-v2` print no diff for the
`expected` trees. `komga_matches_fern_output` and
`webflow_v2_matches_fern_output` pass, and so does
`webflow_ticket_export_ownership_matches_fern_in_literals`, which covers
webflow-v2's `expected-literals`. The
paths fall into two groups:

- **Byte-identical to the pair (97).** These files differ from the pair only
  in what every golden comparison normalizes (comments, the SDK-identity
  headers, `__init__.py` import order). No departure line is pinned for them in
  `tests/fixtures/departures-ledger.tsv`. They are komga's 8 streamed-image
  `client.py`/`raw_client.py` files (all 12 but the four poster `client.py`
  below) and `client_settings/client.py`, and every webflow-v2
  path except `reference.md`, in both modes.
- **Equal through a catalogued departure (9).** Fern's lines here are a
  defect, so crozier departs from them, and each departure line is pinned in
  `tests/fixtures/departures-ledger.tsv`:
  - komga `src/fern/types/search_operator_boolean.py` and
    `search_operator_date.py`: departure `self-aliased-variant-value`. The
    pair's wrapper cannot parse `{"operator": "isTrue"}`
    ([evidence](../departures/evidence/self-aliased-variant-value.md)).
    crozier's `isTrue`/`isFalse` series searches, sent through the generated
    client to a Prism 5.14.2 mock with request validation on, answer `200`
    with no violation in both modes. jsonschema cannot judge them, because
    `SearchOperatorIsTrue` is `allOf: [$ref SearchOperatorBoolean]` and
    resolving it recurses without end.
  - komga `book_poster`, `collection_poster`, `readlist_poster` and
    `series_poster` `client.py`: `multipart-object-required-file-example`.
  - komga `reference.md`: `reference-anchor-follows-corrected-client`
    (17 lines).
  - webflow-v2 `reference.md`, in both modes:
    `markdown-omitted-required-argument` (2 lines),
    `reference-anchor-follows-corrected-client` (4) and
    `unsatisfied-body-example-arguments` (1).

<a id="fix-node-pair-refusals"></a>**The six documents the pair refuses (manager ruling a19).**
- Five are now refused the way the pair refuses them, in both modes. The
  `example-*` classes' status is `refuse` in both modes, and
  `--fern-strict` only marks the message. Each refused shape has a journey in
  `crates/crozier-e2e/tests/e2e/gap_ledger_refusals.rs`, and each class's
  `evaluation.md` records it:
  - `6c0d8bb2e634`: `example-unexpected-property`. An inline union is named
    like a later component, and the first member's example is validated
    against that component.
  - `9426188fbb7e`: `example-missing-required-property`. A variant property
    is named like a later variant.
  - `b597b5e6664a`: `example-not-enum-value`. A required discriminant string
    shadows a later `allOf` member's enum.
  - `ca635139ee9b` and `cdc088246888`: `example-missing-required-property`.
    No `oneOf` member of the error body accepts the `400` example.
  The re-measure above, at `c76d12b872`, shows no document the pair generates
  newly refused.
- `ef93a2b8eeaa` is refused by the pair only for colliding component names
  (`ApiResultOfObject` beside `ApiResultOfObject[]`, and nine more). crozier
  generates it on purpose: that is departure `colliding-component-own-class`.

## Known Fern bugs matched (user ruling u1)

The user ruled (u1): *log these as known bugs where fern still matches crozier, and accept matching the bug for now*. Each is a documented call of a registered golden whose required input the generated SDK — Fern's and crozier's alike — cannot send, so Prism's full request validation rejects it. No signature or model changes for them. Each is a `residual-ruled` row of [`docs/byte-match-ledger.tsv`](../byte-match-ledger.tsv) with the ruling "user u1: known Fern bug, matched for now", and [`golden-request-validation.tsv`](golden-request-validation.tsv) classifies it `known Fern bug matched (user ruling u1)` — never an example-value gap, never fixed. Grouped by cause:

**`required` names an undeclared property** (12):

- `output:1001c992f9e5/undeclared-required-location-ids` (`squareup.com`): Spec quirk: SearchSubscriptionsRequest requires location_ids, which it never declares (it lives under query.filter), so the SDK has no such argument
- `output:3a77d217bb1a/required-names-empty-undeclared-property` (`ft-aslan-downite`): the multipart body of POST /meta/file requires a property named '' that it never declares, so the SDK exposes no argument for it
- `output:614a2b05e652/required-names-undeclared-status` (`registered-literals-konfig-dev-konfig-614a2b05`): inline body required lists status, which is not in properties
- `output:748ff9ba7fba/undeclared-root-required` (`vtex-marketplace-protocol`): Spec quirk: body root required lists item-level names (id/quantity/seller
- `output:79291d99cc1d/required-names-undeclared-properties` (`registered-literals-apis-guru-openapi-directory-79291d99`): required lists disbursement_limits/payment_limits/transaction_frequency, which are not in properties
- `output:7d069e43ca10/required-names-undeclared-properties` (`langchain-agent-protocol`): Spec defect, not Prism: RunStream (copied from Run) requires run_id/created_at/updated_at/status but declares only stream_mode, so the typed SDK cannot send them (spec defect, not a Prism limitation: required names a property the schema never declares, so the SDK exposes no argument for it
- `output:7ddfc4202f39/required-names-undeclared-tenantname` (`registered-literals-core-ncsrd-katana-7ddfc420`): nfvo.required lists tenantname, which is not in properties
- `output:895f35189bd7/undeclared-required-scenarioproperties` (`registered-literals-touk-nussknacker-895f3518`): Spec quirk: scenarioProperties is listed in required but not declared under properties, so the SDK has no field for it
- `output:90e57c45ea62/undeclared-required-url` (`short-io`): Spec quirk: url is in required but not declared under properties, so the SDK exposes no url argument
- `output:a96f8580c841/required-names-undeclared-status` (`registered-literals-jentic-jentic-public-apis-a96f8580`): required lists status, which is not in properties
- `output:cabb790bb6f9/required-names-undeclared-message` (`nexmo-messages`): baseMessageType requires `message`, which no member of any message arm declares, so the SDK exposes no argument for it
- `output:ea13f9366724/required-names-undeclared-property` (`airbyte.local-config`): Spec defect, not Prism: required lists 'dockerImageag' (typo of dockerImageTag), a property the schema never declares, so no typed SDK call can satisfy it

**Required body not exposed** (16):

- `output:19868d0f1ec7/schemaless-json-body-not-exposed` (`flask-example-heroku`): Required application/json body declares no schema
- `output:3c3b1c22c737/binary-csv-body-not-exposed` (`ecommerce-ai-skills-runtime`): Required binary body (text/csv | tsv | xlsx) is not exposed as an argument
- `output:50b46856542f/get-body-dropped` (`contribly-com`): GET /subscriptions declares a required JSON body
- `output:63ba2735ef53/nonstandard-octet-stream-body-not-exposed` (`registered-literals-hashgraph-guardian-63ba2735`): required zip body declared under non-standard media type 'binary/octet-stream'
- `output:664fde993194/text-plain-body-not-exposed` (`anchore.io`): Required 'text/plain
- `output:7da1db69e60d/allof-branch-credentials-not-exposed` (`registered-literals-fossology-fossology-rest-dotnet-7da1db69`): form body is allOf[TokenRequest, inline {username,password required}]
- `output:7da1db69e60d/multipart-report-file-not-exposed` (`registered-literals-fossology-fossology-rest-dotnet-7da1db69`): multipart body requires binary 'report' beside a oneOf(DecisionImporter|SpdxRdfImport)
- `output:7ddfc4202f39/mixed-case-json-media-type-body-not-exposed` (`registered-literals-core-ncsrd-katana-7ddfc420`): required body declared under media type 'Application/Json' (capitalised)
- `output:8833361ab842/text-body-not-exposed` (`mnahkies-openapi-code-generator-e2e`): Required text/plain string body is not exposed by the generated method at all, so the call can never send it
- `output:895f35189bd7/text-plain-comment-body-unexposed` (`registered-literals-touk-nussknacker-895f3518`): Required text/plain string body
- `output:8f76e024762c/string-body-not-exposed` (`mockserver`): Required non-JSON string bodies (text/xml WSDL, application/graphql SDL) are not exposed by the generated method, so the call can never send them
- `output:9c5b2b63a991/text-plain-body-not-exposed` (`registered-literals-blues-notehub-js-9c5b2b63`): required text/plain string body (JSONata expression)
- `output:b73096c45484/get-body-not-exposed` (`registered-literals-seekstorm-seekstorm-b73096c4`): GET operation declares a required JSON body (GetDocumentRequest)
- `output:c80f55a97519/jwt-body-not-exposed` (`6-dot-authentiqio.appspot.com`): Required application/jwt (non-JSON) body
- `output:c8b2a76e799e/xml-body-not-exposed` (`amazonaws.com-cloudfront`): Every required body is text/xml only
- `output:de4dc81fea08/text-body-not-exposed` (`registered-literals-jhuapl-dtnma-dtnma-tools-de4dc81f`): required bodies are text/plain (TextEid) and text/uri-list|application/cbor (ARI)

**Required header dropped or lifted to a client global** (10):

- `output:17325f8c34bf/content-type-header-param-dropped` (`chaingateway-io`): Body-less POSTs declare a required Content-Type header parameter
- `output:1c6d0a3178ca/lifted-required-request-timeout-header` (`milvus-restful-v2-4`): Per-operation required Request-Timeout header is lifted to an optional client-constructor global (request_timeout)
- `output:36c6ed02169d/user-agent-header-unexposed` (`subsloth`): Required User-Agent header param is not exposed by the SDK (no argument), so httpx default python-httpx/x is sent and fails the pattern
- `output:65a245723349/lifted-required-request-timeout-header` (`milvus-restful-v2-3`): Per-operation required Request-Timeout header is lifted to an optional client-constructor global (request_timeout)
- `output:7313a0c63d5f/content-type-header-unexposed` (`vtex-pricing`): Required Content-Type header param on a bodiless GET
- `output:7313a0c63d5f/get-content-type-header-omitted` (`vtex-pricing`): the SDK exposes no argument for a required Content-Type header parameter, so no documented call can send it
- `output:adbf311837cc/global-ocs-apirequest-header-unset` (`registered-literals-nextcloud-client-sdks-adbf3118`): required OCS-APIRequest header (schema default 'true') is hoisted to an optional client-constructor arg ocs_api_request
- `output:b73096c45484/global-apikey-header-unset` (`registered-literals-seekstorm-seekstorm-b73096c4`): required apikey header is hoisted to an optional client-constructor arg
- `output:b9dbaaa79cc4/content-type-header-param-dropped` (`fergus`): Body-less POST declares a required Content-Type: text/plain header param
- `output:d33548174dfc/lifted-required-notion-version-header` (`notion-mcp-server`): Per-operation required Notion-Version header is lifted to an optional client global (notion_version, Literal 2025-09-03)

**A `oneOf` branch requires a property only its parent declares** (5, fix node):
the branch's model has no field for it, in Fern's SDK and crozier's alike, so
no worked call can send it.

- `example-value:1b408ec81711/policy-patch-placeholders` (`qredence-fleet-rlm`): the settings patch branch requires `revision`, which only the parent declares; `SettingsPolicyPatchRequestPath` has no such field (3 calls rejected per mode)
- `example-value:2e988128433b/fulfillment-option-missing-variant-object` and `example-value:cea60d723dd9/fulfillment-option-missing-variant-object` (the two agentic-commerce-protocol goldens): the `type: shipping` branch requires `shipping`, declared only on the parent, so `SelectedFulfillmentOptionZero` has no `shipping` field (3 per mode each)
- `example-value:6024a778ac86/jwt-verifier-required-undeclared-type` and `example-value:6024a778ac86/ldap-required-undeclared-metadatafield` (`maif.local-otoroshi`): `GlobalJwtVerifier` requires `type` and `LdapAuthModuleConfig` requires `metadataField`, neither declared; `InQueryParam` and `InCookie` are also identical shapes, so no source value matches one `oneOf` branch alone (6 per mode each)

**Overlapping `oneOf` branches** (4, fix node): every natural value matches
more than one branch. The only values that match exactly one deliberately send
an out-of-range value for another branch's own property, for example
paloalto's `{seconds: 180, minutes: 0, hours: 0, days: 0}`. Fern's worked
value and crozier's are the same, and no departure touches it or the
operation's signature or models. Each golden byte-matches whole
(`unmatched: &[]`).

- `example-value:2e2e9a872f06/empty-lifetime-oneof` (`paloalto-remote-networks`): `Lifetime` is a `oneOf` of four objects with one optional property each; `lifetime={}` (6 calls per mode)
- `example-value:9c5b2b63a991/empty-alert-route-oneof` (`registered-literals-blues-notehub-js-9c5b2b63`): three all-optional open notification objects (3 per mode)
- `example-value:flowdapt/config-body-oneof-ambiguous` (`flowdapt`): `V1Alpha1ConfigResourceCreateRequest` and `V1Alpha2…` differ only in an optional `spec.new` and selector type (3 per mode)
- `example-value:cf7b3e6ef5a6/overlapping-oneof-compressed-full` (`openepcis-dpp-ready`): `Compressed` admits any property (`additionalProperties: true`), so every `Full` value also matches it (3 per mode)

## Witness 60cc3990

`causes.tsv` row `example-value:60cc39900828` and the `60cc3990…` row of
`comparisons.tsv`: `crozier compare` against the cached pair tree mismatched
3 of 121 files with 20 departures applied. Both sides' values validate
against their schemas.

## Example-combination controls

For each open combination whose seam is `examples`, the witness is compared
unperturbed (`before`), then with every `example` at the combination's anchors
removed (`after`). Closeout re-took all 11 over the finished tree (crozier at
`2cef5bd340`) on 2026-12-05. Each control is a `crozier compare` against
Fern's tree at the pair: the certified-tree store's entry for the document's
SHA-256 (`document_sha256`), or for `before-mockserver` the registered
golden's tree, because Fern's own run of that document passes the 900 s bound.
**All 11 match, 0 differing files.**

How each perturbed document was obtained (`note`):

* supabase-api-v1, farmvibes-ai and dashy-route-api: rebuilt from the
  committed sources with the spike's procedure (remove `example` at the
  census's anchors for the combination's selector, write JSON with a
  one-space indent). Each rebuild hashes to the spike's document, so the
  stored tree is reused and Fern did not run again.
* mockserver: the spike's perturbed bytes, recovered with their relative
  sibling. The spike measured a 19-file difference against a lane tree that
  lacked that sibling. A later run of the spike, `rc-mockserver-after-sibling`,
  copied the sibling and replaced that store entry. The comparison against it
  decides the control, so the plain `fern generate` control was not needed
  (manager ruling a20).
* harbor's two `after` documents: reconstructions with new hashes (manager
  ruling a20). The spike's bytes (`7998fbb7d99f`, `713b74ca30d8`) are on no
  path of this host, and no subset of example removals from the committed
  source reproduces them. Its procedure also removes nothing for
  `combo-annotated-ref-property-example`, because the node it records as the
  anchor is not the node that holds `example`. Each was rebuilt by the
  procedure's intent: the `tracking` parameter's `example` removed, or
  `category`'s. Each was generated once at the pair through `run_fern`
  (`rc-harbor-*-reconstructed` in `fern-generations.tsv`).

## Issue 993

Counted on `main` with `grep -c -E ':[A-Za-z0-9_.-]+--[A-Za-z0-9_.-]+/'`, the
identities still under their download's `<owner>--<repo>/` prefix:

| File | Prefixed identities |
| --- | --- |
| `docs/openapi-surface/witness-search-operation-combinations/population.tsv` | 15 |
| `docs/openapi-surface/witness-search-schema-interactions/population.tsv` | 15 |
| `docs/openapi-surface/witness-search-operation-combinations/outstanding-candidates.tsv` | 13 |
| `docs/openapi-surface/witness-search-schema-interactions/outstanding-candidates.tsv` | 15 |
| `docs/openapi-surface/witness-search-combination-populations/population.tsv` | 0 |

The 15 are Box `openapi.json`; Cloudflare `openapi.json` and `openapi.yaml`;
Codat `Codat-Accounting.json` and `.yaml`; seven Intercom descriptions (0,
2.7–2.10, 2.12, 2.13); and Stripe `latest/openapi.spec3.json`,
`latest/openapi.spec3.sdk.json` and `preview/openapi.spec3.sdk.json`. The
operation-combinations outstanding index omits the two Stripe
`spec3.sdk.json`. Only that index has a builder,
`tools/surface-census/handed-off-combination-verdicts.py write`; the other
three files were written by one-off processes.

## Issue 1025

A small document with a `Holder` model whose `shape` field is a `oneOf` with
discriminator `schema`, mapped to `Circle` and `Square`, was generated by
crozier at main and parsed with `parse_obj_as`:

| Pydantic | `Shape` alone | `Holder.shape` |
| --- | --- | --- |
| 1.10.27 | parses | fails: `Discriminator 'schema_' is missing in value` |
| 2.14.4 | parses | parses |

The pair's `src/fern/core/pydantic_utilities.py` (from `60cc3990`'s cached
tree) equals crozier's `assets/core/pydantic_utilities.py`, comments aside,
except the lines of departure `discriminated-union-v1-wire-keys`. The model
branch the issue names is the same in both, so the defect is the pair's and a
fix extends that departure rather than matching Fern. The pair's tree for the
same document (`issue-1025-reproduction` in `fern-generations.tsv`) cannot be
imported under either Pydantic major, which departure
`escaped-discriminator-field-name` already corrects.

## Issue 1026

`unresolvable_mapped_union` (`src/ir.rs`) was renamed with its body unchanged
across 17 lines of `src/ir.rs` and `src/name_refusals.rs`, in a throwaway
worktree, and crozier's own `reach_store.plan` was run against main's
published reach base (`golden-reach-base-99b13e932e…`, CI run 46596813282):

| Tree | Golden tests re-run | Hand-written fixtures re-run |
| --- | --- | --- |
| unchanged | 0 of 426 | 0 of 43 |
| renamed | 423 of 426 | 43 of 43 |

The definition alone is reached by 422 tests. Its five callers
(`Builder::add_named_shape`, `build_endpoint`, `resolve_request_body`,
`unresolvable_mapped_error_body`, `name_refusals::check_schema_names`) go stale
too, because each digest covers the tokens of the name it calls.

## Reach of the closeout registrations (issue 1062)

Each key of [`registrations.tsv`](registrations.tsv) was registered because its
document byte-matches; whether that document is the key's golden witness is a
second measurement, of what the instrumented generator executes at the key's
handling site. Each was run over the registered source at the certified pair
(Fern CLI 5.216.0 / `fernapi/fern-python-sdk` 5.42.0), in python-enums and
literals mode, as `executed/total` counter regions of the site.

| key | witness (corpus row) | handling site | measured | outcome |
|---|---|---|---|---|
| `schema-sdk-group-name` | `tryagi-assemblyai` (7303) | `src/ir.rs::build[\.map\(\x7csegments\x7c \{]` | 8/8 | promoted to `golden`; the `vineyard-cellar-glossary` cover is retired to [superseded fixtures](../fern-measurements/superseded-fixtures/README.md) |
| `combo-header-array-accepted-placements` | `spdustin-nws-api` (7305) | `src/ir.rs::header_py_type[\.map_or\(HeaderType::Str, \x7citems\x7c \{]` | 7/10, the list arm's own lines 2/2 | promoted to `golden`, with three control documents that execute the arm only where a header's schema is the array |
| `property-oneof-sole-string-enum-member` | `spezillm-openai` (7302) | `src/ir.rs::sole_string_enum_member`'s one-member guard | 6/6 | promoted to `golden`; `dormant-sensor-unions`' cover of this key is retired (its optional property executes 0/6) |
| `combo-success-oneof-nullable` | `meow-sci-gatos-sim` (7306) | `src/ir.rs::nullable_success_union[if schema\.one_of\.is_some\(\) \{]` | 0/2 | not promoted: its success schema is `oneOf` of one model and `null`, lowered as an optional model before the union arm |
| `combo-success-anyof-nullable` | `pythinker-cli-web` (7307) | `src/ir.rs::nullable_success_union[if schema\.any_of\.is_some\(\) \{]` | 0/2 | not promoted: its success schema is `anyOf` of one model and `null`, lowered the same way |
| `literal-enum-value-quote-escaping` | `ft-aslan-downite` (7300) | `src/emit.rs::escape_py_str` | no region of its own | not promoted: its only special enum values are two apostrophes (`Don't create subfolder`), with no double quote, backslash or non-ASCII character, and the escaper has no per-character arm to execute; the key's search record already rules an apostrophe-only document no witness |
| `ref-into-component-response-schema-named-by-last-segment` | `openbanking-brasil-financings-rc8-8` (7301) | `src/openapi.rs::normalize_component_response_schema_refs[if reference\.starts_with\("#/components/responses/"\) \{]` | 0/3 | not promoted: its four `$ref`s into component responses are response header schemas, none a body schema, and the arm reads bodies (`parcel-response` executes 3/3) |
| `schema-example-array-null-element` | `geoserver-oseo-stac` (7308) | `src/emit.rs::ExampleCtx::value_from_example[if value\.is_null\(\) \{]` | 0/9 | not promoted: it declares one array example holding a null, and its run executes neither that arm nor any of the 13 regions of `src/emit.rs::build_example_inner`'s list arm (`lunar-null-labels` executes the first) |
| `enum-value-description-extension-dropped` | `tryagi-assemblyai` (7303) | `src/openapi.rs::Schema::enum_member_description` | 11/12 | not promoted: the document declares 109 described `x-fern-enum` entries, but that function's entry-found region runs for any `x-fern-enum` entry, described or not (`truefoundry-trueforge` executes 12/12), and the census's `schema.x-fern-enum` selector counts 33 sites in 10 sources without reading a description, so neither the reach nor the declaration count isolates a described member |
| `ref-with-nullable-sibling-made-optional` | `scaleapi-llm-engine` (7304) | none of its own | — | not promoted: the document writes 114 `$ref`s beside a sibling `nullable` (2 on required properties), but removing the sibling from the hand-written fixture moves no executed region outside deserialization, and no census selector counts the sibling, so there is neither a site nor a declaration count for a golden row to rest on |

The seven rows not promoted keep their hand-written cover and their search
record's verdict. The first five are settled by a specification that reaches
the arm; the last two need a census selector for the shape before any witness
can be counted.

## Rebuilding the request-validation sweep

The golden request-validation sweep is one committed command
(`tools/request-validation/sweep.py`, whose docstring is its contract). The
invocation behind the published sweep is:

```text
uv run --locked --all-packages python tools/request-validation/sweep.py \
  --goldens all --modes registered --mock-security stripped --output <directory>
```

`uv run --locked --all-packages` supplies the interpreter the generated SDKs run
in (httpx, pydantic) and the pinned ruff. The command builds crozier itself
(`cargo build --release`, or `CROZIER_BIN`) and runs the Prism that
`tests/live_e2e/conftest.py` pins (`PRISM_PKG`, 5.14.2), refusing any other
version.

- **What is swept.** Every `tests/fixtures/<golden>/` with an `expected/` tree,
  in `python-enums`, and in `literals` where it has an `expected-literals/`
  tree, with the flags of its `tests/fixtures/fern-generator-config.txt` row.
  The SDK is generated from the committed source
  (`tools/corpus/corpus_sources.py prepare`, which picks a multi-file corpus's
  root document and points remote references at their committed copies).
- **What a call is.** Every fenced snippet of the generated `reference.md`:
  root-client calls (`client.<method>(…)`), grouped calls at any depth
  (`client.<group>.<group>.<method>(…)`), and placeholder snippets, resolved
  into real calls as the live suite resolves them. `calls.jsonl` holds exactly
  one record per snippet, in the reference's order. A golden that cannot be
  generated or served still gets one `harness-error` record per snippet of its
  committed reference, so a run cannot read as 0 calls.
- **What the mock serves.** A separate copy of the source, served with request
  validation on and seeded dynamic responses (`prism mock -d --seed 1`).
  `--mock-security stripped` removes the root and per-operation `security` from
  that copy only, so a call Prism would answer `401` reaches parameter and body
  validation; `original` leaves them. Either way a `$ref` that names nothing
  (a missing internal pointer, a sibling file the corpus does not hold) is
  emptied to `{}`, or dropped where it is a path item, a parameter or a named
  example, because Prism refuses the whole document otherwise. `run.json` lists
  each copy's changes (`served_changes`).
- **What counts.** A call is `rejected` when Prism reports a violation on the
  `request` location, in its `sl-violations` header (including the truncated
  `Too many violations!` form) or in its generated `application/problem+json`
  body, and for a problem that says the request does not fit the document
  (`UNAUTHORIZED`, no path or method matched, an unsupported content type, an
  unacceptable `Accept`). A violation on the `response` location is the mock's
  own and the call is `accepted`. `sdk-error` is the SDK raising before a
  request left; `harness-error` is the measurement failing, and is never a
  rejection.
- **What it writes.** `calls.jsonl`; `summary.tsv`, the counts of those records
  per golden and mode with a `total` row; `rejections.tsv`, the rejected calls
  per golden and operation in `golden-request-validation.tsv`'s columns, where
  `calls` and `finished_rejected` are counts of those records and the
  attribution columns read `-`; and `run.json`, with the Prism version and each
  source document's SHA-256. Two runs over the same goldens write the same
  `calls.jsonl`.

Rows of `golden-request-validation.tsv` are still attributed by reading the
document; the sweep supplies their counts. The figures above this section were
taken with the earlier uncommitted harness and stand until a re-take with this
command replaces them. `--mock-start-seconds` raises the bound on one Prism
start (default 400; ere-ps-app needed 1,800), and `--jobs` sweeps several
goldens at once.
