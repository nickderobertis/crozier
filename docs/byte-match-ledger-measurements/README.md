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
A second closeout re-measured the records on crozier `e6dedc24d9`
([2026-12-10](#closeout-at-the-finished-tree-2026-12-10)), and a third on
crozier `134f33a893`, all but the runtime failures:
[the closeout over the finished tree](#closeout-over-the-finished-tree-2026-12-20)
supersedes every earlier figure where they differ. The four sibling-file
comparisons and the runtime failures were re-taken last, on crozier
`8495974e86`
([2026-12-21](#sibling-file-comparisons-and-runtime-checks-2026-12-21)). The
[closeout of the spec-pool fixes](#closeout-of-the-spec-pool-fixes-2026-12-27)
re-took every comparison and runtime check on crozier `6e50678773` and holds the
current classification of every cause recorded by then. The rows of 29 downloaded
specs came after it
([2026-12-29](#names-imports-and-docstrings-of-the-downloaded-specs-2026-12-29)),
then those of 21 more
([2026-12-29](#tagged-unions-of-the-downloaded-specs-2026-12-29)),
and those of the 25 whose worked calls differed
([2026-12-30](#worked-example-calls-of-the-downloaded-specs-2026-12-30)),
and of the 20 whose example values did
([2026-12-30](#example-values-of-the-downloaded-specs-2026-12-30)).

Every pair tree used came from the certified-tree store
(`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/`) or was
generated in this spike through `tools/fern-goldens/fern-references.py`'s
`run_fern`, which publishes into that store. Each tree's
`.fern/metadata.json` read 5.216.0 / 5.42.0.

## The records

| File | One row per | What it measured |
| --- | --- | --- |
| [`comparisons.tsv`](comparisons.tsv) | screened document and enum mode | `crozier compare` of crozier at main against the pair's tree: `match`, `differs` (with the differing files), `crozier-refuses`, `fern-refuses`, `fern-timeout`, or `not-measured-sibling-missing` |
| [`comparison-siblings.tsv`](comparison-siblings.tsv) | file read beside a document | a file the document's relative `$ref`s name, the immutable URL it comes from and its SHA-256 |
| [`causes.tsv`](causes.tsv) | gap (`gap_id`) | one attributed cause of a `differs` comparison: what the pair writes, what crozier writes, the cause in the document and crozier's source, each value's validity, the nearest departure and an assessment against the standing rulings |
| [`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv) | crozier refusal read | why crozier refuses a document the pair generates |
| [`golden-request-validation.tsv`](golden-request-validation.tsv) | gap (`gap_id`) | worked calls of a registered golden that a Prism 5.14.2 mock rejects under full request validation |
| [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) | gap (`gap_id`) | a registered golden's SDK failing at run time, run against crozier's and the pair's tree |
| [`example-combination-controls.tsv`](example-combination-controls.tsv) | control | before/after removal controls of the open example combinations, re-taken at closeout |
| [`fern-generations.tsv`](fern-generations.tsv) | Fern generation | every Fern generation the spike ran, and the two closeout ran for the reconstructed harbor controls, with its exit, UTC window, generation time and lock wait |
| [`registered-unmatched.tsv`](registered-unmatched.tsv) | file a registered golden lists `unmatched` | its cause and classification (manager ruling c19.0). It is the 2026-12-01 point-in-time record: both goldens now byte-match and list no `unmatched` file, and its two `fern-defect` rows are the catalogued departure `self-aliased-variant-value`, so the ledger derives each of its 61 rows as closed (`fixed`). The ledger script reads its rows, which stay as measured |
| [`unconfirmed.tsv`](unconfirmed.tsv) | request-validation gap (`gap_id`) | a row the closeout's sweep could not re-measure (`unconfirmed`) or measured only in part (`partial`), the commit its count was measured at and why; the ledger states it on the row |

`just recorded-comparisons [<sha256>...]` takes every comparison of `comparisons.tsv`
that a stored Fern tree backs again, or only the named documents', with no Fern run, and
fails naming each row whose result is no longer the recorded one. Run it after a
generator change; it needs this host's certified-tree store, so it is no required check
([#1147](https://github.com/nickderobertis/crozier/issues/1147)). It rewrites nothing: a
row whose result was meant to change is re-taken by hand.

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
`tests/support/worked_calls_validate.py`, the sdk_env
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

**`required` names an undeclared property** (14):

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
- `example-value:01a45aac0be5/required-undeclared-factorreturns` (`portfoliooptimizer.io`): the factor-exposures body requires `factorReturns`, which it never declares, so `factor_exposures(factors=[...], portfolios=[...])` cannot send it (manager ruling a10, 1 call)
- `example-value:01a45aac0be5/required-undeclared-benchmark-sharpe` (`portfoliooptimizer.io`): the `benchmarkValues` branch of the minimum-track-record-length body requires `benchmarkSharpeRatio` without declaring it, and the worked call picks that branch (manager ruling a10, 1 call)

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

### When a u1 row is fixed instead (user ruling c34.0)

The user ruled: *where there is an obvious clear fern bug, no other possible
interpretation like intended behavior, AND it is easy to fix, then go ahead and
fix and document/handle as a departure. otherwise, track as a known bug that is
currently matched*. Judge each case separately, against both tests:

1. **Unambiguous Fern bug.** Fern's output has no plausible reading as
   intended behaviour. A defect of the document (an undeclared `required`
   name, overlapping branches) or a feature Fern does not offer fails this.
2. **Small, local fix.** The fix touches only the rendering of the affected
   call. It does not change a signature, a model, or how a type is lowered.

When both hold, fix the case as a catalogued departure
([`docs/departures/`](../departures/README.md)), and change its ledger row from
matched to departed. Otherwise the row stays `user u1`, matched for now. Its
e2e pins stay as measured residuals, with a follow-up.

The worked-examples node (#1079, #1089, #1091) judged these collisions with u1
rows, and fixed none:

| Case | u1 rows | Bug test | Fix test | Outcome |
|---|---|---|---|---|
| Required cookie | `output:bb74a9e2/refresh-cookie-unexposed` | fails: Fern exposes no `in: cookie` parameter in any SDK, so this is a feature it does not offer | fails: needs a new argument or a `request_options` path, which changes a signature or the runtime | kept |
| Required header passed to the constructor | `output:b73096c45484/global-apikey-header-unset`, `output:adbf311837cc/global-ocs-apirequest-header-unset` | fails: Fern makes a header that only some operations declare optional, and its constructions pass only required arguments | fails: needs per-header requiredness in the IR and a wider departure, about 170 lines across three goldens | kept |
| Union: empty object matching every branch | `example-value:2e2e9a872f06/empty-lifetime-oneof`, `example-value:9c5b2b63a991/empty-alert-route-oneof` | fails: the document's `oneOf` branches are all optional, and Fern's minimal object is its usual value | fails: only a contrived value matches exactly one branch, and synthesizing it needs a whole-schema search | kept |
| Union: missing const-branch object | `example-value:2e988128433b/…`, `example-value:cea60d723dd9/fulfillment-option-missing-variant-object`, `example-value:6024a778ac86/ldap-required-undeclared-metadatafield` | fails: the branch requires a property only its parent declares, or none declares | fails: the branch's model has no field for it, so a fix changes model lowering | kept |
| Union: value matching two branches | `example-value:6024a778ac86/jwt-verifier-required-undeclared-type`, `example-value:cf7b3e6ef5a6/overlapping-oneof-compressed-full`, `example-value:flowdapt/config-body-oneof-ambiguous` | fails: the branches overlap in the document itself | fails: no natural value matches one branch alone | kept |

It judged the rejected calls of measured documents that no u1 row names by the
same two tests. These passed both, so they are departures, and no u1 golden
changes:

| Case | Ticket | Bug test | Fix test | Departure |
|---|---|---|---|---|
| A member mapped to a union (`POST /tickets`, `POST /pools/{poolId}/entries`) | #1089 | holds: no alternative accepts the value | holds: another member's value is valid, so only the choice of member changes | `exclusive-union-example-member` |
| A property the union's parent requires (`POST /rules`) | #1089 | holds: the call leaves out a required property | holds: the branch's model already has the field | `unsatisfied-body-example-arguments` |
| Branches requiring through `allOf` (`POST /ramps`) | #1089 | holds: the call meets no branch | holds: the method already has the arguments | `unsatisfied-body-example-arguments` |
| An unknown body of tagged members (`POST /dispatch`) | #1089 | holds: the placeholder meets every branch | holds: the tag alone meets exactly one | `unsatisfied-body-example-arguments` |
| A declared value two branches accept (`POST /boards`, `POST /boards/preview`) | #1079 | holds: the schema rejects the value, a defect whoever chose it ([`schema-rejected-declared-example`](../departures/evidence/schema-rejected-declared-example.md)) | holds: leaving out one optional property makes it valid | `unsatisfied-body-example-arguments` |

These failed a test, and stay pinned as measured residuals:

| Case | Bug test | Fix test |
|---|---|---|
| `GET /probe` (required cookie) | fails: Fern exposes no cookie parameter | fails: needs a new argument |
| `X-Book` on `/entries*` (required header) | fails: Fern makes a header only some operations declare optional | fails: needs per-header requiredness in the IR |
| `POST /orders` (`x-forwarded-for`), `POST /dispatches` (`route`) | holds | fails: the method has no such argument, so its signature changes |
| `POST /checkouts/{checkoutId}` (`locker`) | holds | fails: the branch's model has no such field, so its lowering changes |
| `POST /pets`, `/account`, `/accounts/{id}`, `/ledger`, `/ledgers/{id}`, `/glazes`, `/firings`, `POST /fleets/sensors` | fails: the document's branches overlap | fails: no natural value meets exactly one |
| `DELETE /tiles` (`criteria`) | fails: an empty object is a valid value that sends nothing | fails: the document defines no encoding for it |
| `POST /readings` (undeclared mapping target), marina's `Timestamp` type, `POST /oligos` | fails: the document is at fault | fails: no value is valid |

### Known Fern bugs matched with no ledger row

Manager rulings a9 and a10 log these as known Fern bugs that crozier
matches. They get no ledger row and no fix. Each instance was found by the
closeout sweep (crozier `e6dedc24d9`, the committed sweep with security
stripped, Prism 5.14.2), and each is given with its golden, its operation and
the call evidence. Calls count both modes.

**A `#` fragment in the path template (C(i), 149 calls).** AWS documents
write operation selectors into the path after a `#`. The generated SDK,
Fern's and crozier's alike, puts that text into the request path, so the
HTTP client treats it as a fragment and never sends it. Prism then answers
`Route not resolved, no path matched`. A hand-made `GET /` against such a
path gets 404.

- `amazonaws.com-cloudformation`, 132 calls, every `GET /#Action=…`
  operation (first: `GET /#Action=ActivateType`, call 1).
- `aws-importexport`, 12 calls, `GET`/`POST /#Operation=…&Action=…` (first:
  `GET /#Operation=CancelJob&Action=CancelJob`, call 1).
- `amazonaws.com-cloudfront`, 3 calls: `GET /2016-11-25/tagging#Resource`
  (call 25) and the two `POST …tagging#Operation=…&Resource`.
- `aws-mobileanalytics`, 2 calls: `POST /2014-06-05/events#x-amz-Client-Context`
  (call 1).

**A path value holding `/`, sent unencoded (C(ii), 120 calls).** The pair's
runtime `encode_path_param`, which crozier reproduces, leaves `/` unencoded.
A worked value containing one then splits into extra path segments, and no
template matches (`Route not resolved, no path matched`). In
osparc-simcore-webserver's own document, the unencoded value gets 404 and the
percent-encoded value 200. A minimal `items/a/b` gets 404, and `a%2Fb` gets
204.

| golden | calls | first call |
|---|---|---|
| `registered-literals-konfig-sdks-openapi-examples-63042193` | 58 | `GET /insights/pages/{project-slug}/summary`, call 11 |
| `registered-literals-crate-works-ro-crate-api-f2457da3` | 16 | `GET /entity/{id}`, call 3 |
| `osparc-simcore-webserver` | 13 | `GET /v0/catalog/services/{service_key}/{service_version}`, call 107 |
| `openepcis-dpp-ready` | 7 | `GET /v1/dpps/{dppId}`, call 1 |
| `zulip` | 6 | `GET /thumbnail/status/{realm_id_str}/{filename}`, call 58 |
| `vtex-marketplace-protocol` | 4 | `POST /{fulfillmentEndpoint}/pvt/orders`, call 9 (an encoded value routes, while `/https://…/pvt/orders` gets 404) |
| `wiim-httpapi` | 4 | `GET /EQGetLV2Band:{pluginURI}`, call 66 |
| `zulip-jentic`, `zulip-jentic-entry` | 3 each | `GET /thumbnail/status/{realm_id_str}/{filename}`, call 57 |
| `braintrust-dev` | 2 | `POST /v1/proxy/{path+}`, call 151 |
| `meow-sci-gatos-sim` | 2 | `POST /fs/{path}`, call 15 |
| `nimisampo` | 2 | `POST /{resultClass}/page/{uri}`, call 6 |

**Existing u1 causes at calls with no row (11 calls).** The cause is the same
as a u1 group above, but at an operation no row names:

- `huatuo-server` (4 calls, python-enums): `POST
  /v1/profiling/flamegraph/querier.v1.QuerierService/{LabelNames,LabelValues,ProfileTypes,SelectMergeStacktraces}`
  (calls 6–9). The body is a protobuf media type, not exposed (`Body
  parameter is required`).
- `get-a-room` (2): `POST /v1/rooms/{roomId}/attachments`, call 9. The
  required `X-Get-A-Room-Filename` and `X-Get-A-Room-Size` headers are not
  exposed.
- `registered-literals-touk-nussknacker-895f3518` (2): `POST
  /api/processes/{scenarioName}/{versionId}/activity/attachments`, call 37.
  The required `Content-Disposition` header is not exposed.
- `registered-literals-fossology-fossology-rest-dotnet-7da1db69` (2): `POST
  /users/tokens`, call 81. The `allOf` branch's required `username` and
  `password` are not exposed, the cause of
  `allof-branch-credentials-not-exposed`.
- `microcks.local` (1, python-enums): `GET /export`, call 13. The required
  `serviceIds` query parameter is typed optional and left out.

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

## Isolated reach of the two census rows (issues 1077 and 1078)

The two keys the table above left unpromoted for want of a selector now each have
one, and a handling region of their own that runs only for the behaviour:
`schema.x-fern-enum:described-member` with the described-member arm of
`src/openapi.rs::Schema::enum_member_description`, and `schema.$ref:nullable-sibling`
with the sibling arm of `src/ir.rs::is_optional`. Generated output is unchanged.
The census was recounted over the 436 registered sources, and reach read from the
golden-reach store measured at `30fd99ebb15d` (432 golden tests run, 4 carried,
from the `7ebfe02f8a74` base), whose functions equal the finished tree's.

| key | selector: sites in sources | handling site | golden tests executing it | outcome |
|---|---|---|---|---|
| `enum-value-description-extension-dropped` | 28 in 5 | `src/openapi.rs::Schema::enum_member_description[if let Some\(description\) = entry\.description\.as_deref\(\) \{]` | the same 5, each 1/1 | promoted to `golden`; the `compass-member-notes` cover is retired to [superseded fixtures](../fern-measurements/superseded-fixtures/README.md) |
| `ref-with-nullable-sibling-made-optional` | 238 in 20 | `src/ir.rs::is_optional[if schema\.reference\.is_some\(\) && !schema\.reference_nullable && schema\.nullable == Some\(true\) \{]` | 18 of the 20, each 5/5; none that does not declare it | not promoted: `cradl` (6 sites) and `spdustin-nws-api` (1) declare the shape only as an `anyOf`/`oneOf` member, which union lowering reads without passing through `is_optional`, so they execute 0/5. The node-local selector cannot tell a union member from a property, so the count and the reach disagree on those two sources and the row keeps its hand-written `required-marker-point` cover |

## Closeout at the finished tree (2026-12-10)

[The closeout of 2026-12-20](#closeout-over-the-finished-tree-2026-12-20)
supersedes this section's figures where the two differ, and settles every row
it lists as unconfirmed or partial.

The records were re-measured on one build: crozier `e6dedc24d9` (v0.0.185,
`cargo build --release`), against the certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0. `src/`, `templates/`, `assets/`, `crates/`,
`Cargo.toml` and `Cargo.lock` are unchanged from that commit to the closeout
tree, so the build measures the tree that lands. Only crozier's side was
regenerated. Every pair tree came from the certified-tree store, and no Fern
generation ran (`fern-generations.tsv` is unchanged).

**The bounded result.** Each measurement record (comparisons,
request-validation, runtime failures, example-combination controls,
registered-unmatched, registrations) was re-measured at `e6dedc24d9` row by
row, with these exceptions:

- one example-combination control, `after-mockserver`, whose input no longer
  exists;
- nine request-validation rows: six unconfirmed and three partial.

They are listed with the commit their count comes from
[below](#unconfirmed-at-the-finished-tree), and the ledger says so on each of
those rows. `causes.tsv` and `crozier-refusal-causes.tsv` are not
measurements of their own: each is read against the re-taken comparisons.
Where a figure here differs from an earlier section, this one supersedes it.

The commands below ran from the run's scratch directory (`$S`), with
`$S/bin/crozier` the release build of `e6dedc24d9` and `R` this checkout.
The helper scripts named there (`retake_comparisons.py`,
`finalize_comparisons.py`, `controls/build.py`, `rt/run.sh`, `rt/checks.py`,
`attribute.py`, `apply_counts.py`) are this run's own and are not committed.
What each does is stated beside it.

### Each record: command, result, rows changed

Rows changed are counted against `e6dedc24d9` (`git diff e6dedc24d9 --
<record>`).

- **[`comparisons.tsv`](comparisons.tsv)** (337 rows, 25 changed).
  `python3 $S/retake_comparisons.py $R $S/bin/crozier $S/cmp-run 6` re-ran
  each row whose document's bytes are in the witness-populations cache. The
  rows ran six at a time. Each runs from a scratch directory outside the
  checkout, under a `crozier.yml` naming the document, the row's
  `--enum-type`, `package-name: fern` and `project-name:
  default-package-name`. Its `reference.command` copies the stored pair tree
  (`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/<sha>/<mode>/tree`).
  - A compared row ran `crozier compare crozier.yml --diff-dir diffs --json
    report.json`.
  - A `fern-refuses` row ran `crozier generate --config crozier.yml`, with and
    without `--fern-strict`.
  - `python3 $S/finalize_comparisons.py $R $S/bin/crozier $S/cmp-run` then
    wrote each report's `exit_code`, files compared, files differing,
    departures applied and refusal message into the record's columns.
  - `run.exit` was 0, and every stored tree read pair 5.216.0/5.42.0.
  - Result: 311 `match`, 12 `fern-refuses`, 10 `crozier-refuses`
    (8 `unresolved-reference`, 2 `unparseable-document`) and 4
    `not-measured-sibling-missing`. None `differs`.
  - The 25 changed rows:
    - 14 rows moved from `differs` to `match`, through the departures listed
      under [the 16](#the-16-a18-rows): `13674fa8b33c`, `3e72b04d9e7d`,
      `61ee364c4204`, `4e828cf153c4`, `bddbfed903ec`, `d4160960180c` and
      `e69dca9a046e`, each in both modes.
    - The 4 rows of nocodb-meta/nocodb-data (`56bfc05b8704`, `83370e017e97`)
      changed refusal class, `unparseable-document` → `unresolved-reference`:
      crozier now reads past `info.version: null` and refuses at the
      dangling `#/components/responses/UnauthorizedV3`.
      [`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv) already
      states this.
    - 6 `crozier-refuses` rows changed only their message's wording:
      `4ca23f50f2e3`, `8b6ec3d44cfa` and `adfa0fdf98e2`, each in both modes.
    - 1 `not-measured-sibling-missing` row, `7aa3e80e307f` python-enums,
      changed counts only: 11 → 7 files differing.
  - Of the 12 `fern-refuses` rows, crozier also refuses 10 in both default and
    `--fern-strict` mode (exit 1). The sixth document, `ef93a2b8eeaa`, generates
    (exit 0) in both of its modes.
- **[`causes.tsv`](causes.tsv)** (204 rows, 0 changed) and
  **[`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv)** (7 rows,
  0 changed).
  - No command of their own: each cause was read against its re-taken
    comparison.
  - The causes of the 14 comparisons that now match are closed by those
    comparisons.
  - The 5 refusal causes whose documents still refuse read as recorded.
  - The 2 whose python-enums refusal is gone (`d0b3d3045ec6`,
    `ecbf8491bee6`) now match.
- **[`golden-request-validation.tsv`](golden-request-validation.tsv)**
  (145 rows, 53 changed).
  - The sweep: `PATH=<Prism 5.14.2 bin>:$PATH CROZIER_BIN=$S/bin/crozier uv
    run --locked --all-packages python tools/request-validation/sweep.py
    --goldens all --modes registered --mock-security stripped --output
    $S/sweep-out --mock-start-seconds 1800 --jobs 4`. It exited 3: "1010 of
    25067 documented calls were not measured (harness-error)".
  - The re-run: the same command with `--goldens <the 12 goldens Prism stopped
    answering on> --output $S/sweep-rerun --jobs 2`. It exited 3: "810 of
    1254 … not measured". Its records replace the first run's for those
    goldens.
  - Attribution: `python3 $S/attribute.py . $S/sweep-merged/calls.jsonl
    $S/attr2` labelled every rejected call with its gap or its class:
    1,025 rejected, 423 to a gap, 602 to a class, 0 unlabelled.
  - Counting: `python3 $S/apply_counts.py . $S/sweep-merged/calls.jsonl
    $S/attr2/gaps.tsv` wrote `finished_rejected` by
    [ruling a9's rule](#request-validation-at-the-finished-tree). It kept the
    recorded count of each row named
    [below](#unconfirmed-at-the-finished-tree).
  - The 53 changed rows, each listed with its start and finished cells
    [below](#request-validation-rows-changed):
    - 50 changed only `finished_rejected`: the 7 a18 `fern-defect` rows
      dropped to 0, 2 `unsatisfiable-schema` rows fell, and 41 u1 rows now
      carry the count ruling a9 gives them.
    - 3 portfoliooptimizer rows also changed `cause` and `classification`
      (manager ruling a10).
- **[`golden-runtime-failures.tsv`](golden-runtime-failures.tsv)** (7 rows,
  2 changed: the petstore and npq-registration `finished_tree` cells, which
  now quote the observed output). Each row's command and output on both
  trees are [below](#runtime-checks-on-both-trees).
- **[`example-combination-controls.tsv`](example-combination-controls.tsv)**
  (11 rows, 0 changed).
  - Rebuilding the documents: `python3 $S/controls/build.py $S/controls/docs`
    rebuilt the nine store-backed documents from committed sources. The three
    `after` documents lose every `example` at the combination's anchors, the
    two harbor reconstructions are rebuilt from the committed harbor
    diagnostic, and the four `before` documents are the committed sources.
    Each `sha256sum` equals its recorded digest.
  - Comparing them: for each one, `crozier compare crozier.yml --diff-dir diffs
    --json report.json` ran in python-enums, with the stored pair tree as the
    reference command. Each exited 0 with 0 differing files and the recorded
    count of files compared and departures applied:

    | control | files | departures |
    |---|---|---|
    | dashy-route-api (`after`, `before`) | 81 | 13 |
    | farmvibes-ai (`after`, `before`) | 55 | 24 |
    | the two harbor `after` controls | 39 | 17 |
    | `before-harbor` | 39 | 22 |
    | supabase-api-v1 (`after`, `before`) | 612 | 72 |

  - `before-mockserver` is the registered golden, which the weekly decision's
    `mockserver` gate passed.
  - `after-mockserver` is [unconfirmed](#unconfirmed-at-the-finished-tree).
- **[`registered-unmatched.tsv`](registered-unmatched.tsv)** (61 rows,
  0 changed). Both goldens are registered with `unmatched: &[]`
  (`crates/crozier-e2e/tests/e2e.rs`): komga's 16 files (2 `fern-defect`,
  14 `valid-difference-to-fix`) and webflow-v2's 45. Their byte-match gates
  passed in the weekly decision (`corpus komga` and `corpus webflow-v2`,
  comparisons 331 and 268 of 427). The ledger reads each file `fixed`.
- **[`registrations.tsv`](registrations.tsv)** (10 rows, 0 changed). For
  each key, `sha256sum` of the source `tests/fixtures/corpus-sources.tsv`
  names for its fixture equals the recorded digest: 10 of 10 `equal`.
- **[`unconfirmed.tsv`](unconfirmed.tsv)** (new, 9 rows): the request-validation
  rows below, which the ledger script qualifies.

### Rows by outcome, start and finished

Each record's rows counted by outcome at the start (`e6dedc24d9`) and on the
finished tree. A request-validation row's outcome is its `classification`
and whether its `finished_rejected` is 0. A runtime row's is whether its
`finished_tree` cell begins `passes`.

| record | outcome | start | finished |
|---|---|---|---|
| `comparisons.tsv` | crozier-refuses | 10 | 10 |
| `comparisons.tsv` | differs | 14 | 0 |
| `comparisons.tsv` | fern-refuses | 12 | 12 |
| `comparisons.tsv` | match | 297 | 311 |
| `comparisons.tsv` | not-measured-sibling-missing | 4 | 4 |
| `causes.tsv` | unclassified | 158 | 158 |
| `causes.tsv` | fern-defect | 9 | 9 |
| `causes.tsv` | fixed | 22 | 22 |
| `causes.tsv` | valid-difference-to-fix | 15 | 15 |
| `crozier-refusal-causes.tsv` | unclassified | 4 | 4 |
| `crozier-refusal-causes.tsv` | empty-sdk-refused | 3 | 3 |
| `golden-request-validation.tsv` | fern-defect (0) | 0 | 7 |
| `golden-request-validation.tsv` | fern-defect (>0) | 7 | 0 |
| `golden-request-validation.tsv` | fixed (0) | 21 | 21 |
| `golden-request-validation.tsv` | known-fern-matching-bug (0) | 10 | 1 |
| `golden-request-validation.tsv` | known-fern-matching-bug (>0) | 40 | 51 |
| `golden-request-validation.tsv` | unclassified (0) | 63 | 60 |
| `golden-request-validation.tsv` | unsatisfiable-schema (>0) | 4 | 5 |
| `golden-runtime-failures.tsv` | finished passes | 7 | 7 |
| `example-combination-controls.tsv` | exit 0, 0 differing | 11 | 11 |
| `registered-unmatched.tsv` | fern-defect | 2 | 2 |
| `registered-unmatched.tsv` | valid-difference-to-fix | 59 | 59 |
| `registrations.tsv` | present | 10 | 10 |

### Request-validation rows changed

Every row of [`golden-request-validation.tsv`](golden-request-validation.tsv)
whose cells differ from `e6dedc24d9` (`git diff e6dedc24d9 --
golden-request-validation.tsv`), 53 in all. Each finished count is the
committed sweep's rejected calls for the row's own cause, read from the merged
`calls.jsonl` by [ruling a9's rule](#request-validation-at-the-finished-tree):

- an a18 `fern-defect` row reads 0 because its departure removed the
  rejection;
- a u1 row reads the full count of its cause in the golden. It rose where that
  cause recurs at other operations or in both modes, and fell where the
  committed sweep counts per call rather than per operation.

Re-reading the attribution of the merged `calls.jsonl` gives every one of the
145 rows its committed `finished_rejected`, except the two `unconfirmed` rows
whose operation the sweep never drove (`a0bd29a9ae19`, 2, and `bb74a9e2`, 3),
which keep their recorded count. Neither is among the 53.

| gap | golden | classification (start → finished) | `finished_rejected` (start → finished) | other cells |
|---|---|---|---|---|
| `example-value:01a45aac0be5/overlapping-oneof-risk-free` | portfoliooptimizer.io | unclassified → unsatisfiable-schema | 0 → 2 | `cause` rewritten (manager ruling a10) |
| `example-value:01a45aac0be5/required-undeclared-benchmark-sharpe` | portfoliooptimizer.io | unclassified → known-fern-matching-bug | 0 → 1 | `cause` rewritten (manager ruling a10) |
| `example-value:01a45aac0be5/required-undeclared-factorreturns` | portfoliooptimizer.io | unclassified → known-fern-matching-bug | 0 → 1 | `cause` rewritten (manager ruling a10) |
| `example-value:1b408ec81711/policy-patch-placeholders` | qredence-fleet-rlm | known-fern-matching-bug | 3 → 1 | — |
| `example-value:2e2e9a872f06/empty-lifetime-oneof` | paloalto-remote-networks | known-fern-matching-bug | 6 → 2 | — |
| `example-value:2e988128433b/fulfillment-option-missing-variant-object` | registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-2e988128 | known-fern-matching-bug | 3 → 2 | — |
| `example-value:6024a778ac86/jwt-verifier-required-undeclared-type` | maif.local-otoroshi | known-fern-matching-bug | 6 → 2 | — |
| `example-value:6024a778ac86/ldap-required-undeclared-metadatafield` | maif.local-otoroshi | known-fern-matching-bug | 6 → 2 | — |
| `example-value:9c5b2b63a991/empty-alert-route-oneof` | registered-literals-blues-notehub-js-9c5b2b63 | known-fern-matching-bug | 3 → 2 | — |
| `example-value:b306bf445544/closed-allof-branches-and-url-placeholder` | registered-literals-atacan-assemblyai-b306bf44 | unsatisfiable-schema | 5 → 2 | — |
| `example-value:cea60d723dd9/fulfillment-option-missing-variant-object` | registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-cea60d72 | known-fern-matching-bug | 3 → 2 | — |
| `example-value:cf7b3e6ef5a6/overlapping-oneof-compressed-full` | openepcis-dpp-ready | known-fern-matching-bug | 3 → 1 | — |
| `example-value:e2f76bafaae4/command-inputs-required-missing` | raybot | unsatisfiable-schema | 3 → 1 | — |
| `example-value:flowdapt/config-body-oneof-ambiguous` | flowdapt | known-fern-matching-bug | 3 → 1 | — |
| `output:1001c992f9e5/undeclared-required-location-ids` | squareup.com | known-fern-matching-bug | 0 → 1 | — |
| `output:17325f8c34bf/content-type-header-param-dropped` | chaingateway-io | known-fern-matching-bug | 0 → 5 | — |
| `output:1c6d0a3178ca/lifted-required-request-timeout-header` | milvus-restful-v2-4 | known-fern-matching-bug | 0 → 2 | — |
| `output:36c6ed02169d/user-agent-header-unexposed` | subsloth | known-fern-matching-bug | 0 → 10 | — |
| `output:3a77d217bb1a/required-names-empty-undeclared-property` | ft-aslan-downite | known-fern-matching-bug | 1 → 2 | — |
| `output:3c3b1c22c737/binary-csv-body-not-exposed` | ecommerce-ai-skills-runtime | known-fern-matching-bug | 1 → 2 | — |
| `output:481043a3e30d/object-query-deepobject-encoding` | happy-hamster | fern-defect | 1 → 0 | — |
| `output:50b46856542f/get-body-dropped` | contribly-com | known-fern-matching-bug | 1 → 2 | — |
| `output:6024a778ac86/root-field-model-unwrapped` | maif.local-otoroshi | fern-defect | 8 → 0 | — |
| `output:614a2b05e652/required-names-undeclared-status` | registered-literals-konfig-dev-konfig-614a2b05 | known-fern-matching-bug | 1 → 2 | — |
| `output:63ba2735ef53/nonstandard-octet-stream-body-not-exposed` | registered-literals-hashgraph-guardian-63ba2735 | known-fern-matching-bug | 9 → 18 | — |
| `output:65a245723349/lifted-required-request-timeout-header` | milvus-restful-v2-3 | known-fern-matching-bug | 0 → 2 | — |
| `output:6a22f318010b/form-object-field-python-repr` | laposta | fern-defect | 1 → 0 | — |
| `output:7313a0c63d5f/content-type-header-unexposed` | vtex-pricing | known-fern-matching-bug | 0 → 1 | partial: a lower bound ([unconfirmed](#unconfirmed-at-the-finished-tree)) |
| `output:7313a0c63d5f/get-content-type-header-omitted` | vtex-pricing | known-fern-matching-bug | 0 → 3 | partial: a lower bound ([unconfirmed](#unconfirmed-at-the-finished-tree)) |
| `output:748ff9ba7fba/undeclared-root-required` | vtex-marketplace-protocol | known-fern-matching-bug | 0 → 4 | — |
| `output:79291d99cc1d/required-names-undeclared-properties` | registered-literals-apis-guru-openapi-directory-79291d99 | known-fern-matching-bug | 1 → 2 | — |
| `output:7d069e43ca10/required-names-undeclared-properties` | langchain-agent-protocol | known-fern-matching-bug | 1 → 2 | — |
| `output:7da1db69e60d/multipart-report-file-not-exposed` | registered-literals-fossology-fossology-rest-dotnet-7da1db69 | known-fern-matching-bug | 1 → 2 | — |
| `output:7ddfc4202f39/mixed-case-json-media-type-body-not-exposed` | registered-literals-core-ncsrd-katana-7ddfc420 | known-fern-matching-bug | 1 → 2 | — |
| `output:7ddfc4202f39/required-names-undeclared-tenantname` | registered-literals-core-ncsrd-katana-7ddfc420 | known-fern-matching-bug | 11 → 22 | — |
| `output:8833361ab842/text-body-not-exposed` | mnahkies-openapi-code-generator-e2e | known-fern-matching-bug | 1 → 2 | — |
| `output:895f35189bd7/text-plain-comment-body-unexposed` | registered-literals-touk-nussknacker-895f3518 | known-fern-matching-bug | 1 → 6 | — |
| `output:895f35189bd7/undeclared-required-processproperties` | registered-literals-touk-nussknacker-895f3518 | known-fern-matching-bug | 9 → 2 | — |
| `output:895f35189bd7/undeclared-required-scenarioproperties` | registered-literals-touk-nussknacker-895f3518 | known-fern-matching-bug | 6 → 4 | — |
| `output:8f76e024762c/string-body-not-exposed` | mockserver | known-fern-matching-bug | 2 → 4 | — |
| `output:99913b59c5d1/multipart-related-sent-as-form-data` | free5gc-pdu-session | fern-defect | 1 → 0 | — |
| `output:9c5b2b63a991/text-plain-body-not-exposed` | registered-literals-blues-notehub-js-9c5b2b63 | known-fern-matching-bug | 1 → 2 | — |
| `output:a96f8580c841/required-names-undeclared-status` | registered-literals-jentic-jentic-public-apis-a96f8580 | known-fern-matching-bug | 1 → 2 | — |
| `output:aca024baae23/multipart-related-sent-as-form-data` | free5gc-namf-communication | fern-defect | 1 → 0 | — |
| `output:adbf311837cc/global-ocs-apirequest-header-unset` | registered-literals-nextcloud-client-sdks-adbf3118 | known-fern-matching-bug | 0 → 226 | — |
| `output:b73096c45484/get-body-not-exposed` | registered-literals-seekstorm-seekstorm-b73096c4 | known-fern-matching-bug | 1 → 2 | — |
| `output:b73096c45484/global-apikey-header-unset` | registered-literals-seekstorm-seekstorm-b73096c4 | known-fern-matching-bug | 1 → 34 | — |
| `output:c5da87bb95be/adjacent-path-variables-ambiguous` | registered-literals-rd-alliance-metadata-catalog-v2-c5da87bb | known-fern-matching-bug | 3 → 2 | — |
| `output:c8b2a76e799e/xml-body-not-exposed` | amazonaws.com-cloudfront | known-fern-matching-bug | 7 → 9 | — |
| `output:d33548174dfc/lifted-required-notion-version-header` | notion-mcp-server | known-fern-matching-bug | 2 → 4 | — |
| `output:d8d536ea8dac/utc-datetime-serialized-shorter-than-minlength` | registered-literals-apis-guru-openapi-directory-d8d536ea | fern-defect | 20 → 0 | — |
| `output:d8d536ea8dac/utc-datetime-serialized-shorter-than-minlength-required` | registered-literals-apis-guru-openapi-directory-d8d536ea | fern-defect | 20 → 0 | — |
| `output:de4dc81fea08/text-body-not-exposed` | registered-literals-jhuapl-dtnma-dtnma-tools-de4dc81f | known-fern-matching-bug | 2 → 4 | — |

### Unconfirmed at the finished tree

These rows keep a count measured before the finished tree, as manager rulings
a1, a8 and a9 require. Each names the commit that count was measured at. The
headline counts 7 unconfirmed rows: `after-mockserver` and the six
request-validation rows marked `unconfirmed`. The three marked `partial` are
not in that count. A partial row's count is the finished tree's, over the calls that
reached a verdict. [`unconfirmed.tsv`](unconfirmed.tsv) holds the
request-validation rows. From it, `byte-match-ledger.py` writes this section
as each row's evidence and states the qualification in the row's subject.
Neither the row's state nor its ruling changes.

| record | row | extent | measured at | why | count kept |
|---|---|---|---|---|---|
| `example-combination-controls.tsv` | `after-mockserver` (document `c509381e19dc`) | unconfirmed | crozier `2cef5bd340` (2026-12-05) | its perturbed bytes and their base (`8f76e024762c`) are on no host path; the committed source with its remote-ref pin reversed hashes to `db67b21611bc` (rulings a1, a8). It backs no ledger row: `combo-media-example-on-ref-union-body` is `witness` on its independent proof | exit 0, 505 files, 0 differing, 42 departures |
| `golden-request-validation.tsv` | `example-value:a765cfec420d/custom-font-empty-body-minproperties`, `…/node-required-properties-missing`, `…/product-sku-required-properties-missing`, `…/publish-item-oneof-ambiguous` (webflow-v2) | unconfirmed | crozier `24a828bf98` (the 2026-12-06 re-take) | the client takes no `base_url` (a multi-URL environment), so all 252 calls are `sdk-error` (ruling a9) | 0 each |
| `golden-request-validation.tsv` | `example-value:a0bd29a9ae19/integer-enum-of-strings-unsatisfiable` | unconfirmed | crozier `24a828bf98` | `PUT /api/v1/tenant/{tenantId}/Pool/{poolName}` is a `harness-error` in both modes: Prism stopped answering, and the re-run reproduced it | 2 |
| `golden-request-validation.tsv` | `output:bb74a9e2/refresh-cookie-unexposed` (teldrive) | unconfirmed | crozier `2fe7643605` (the fix node, `worked_calls_validate.py`, jsonschema 4.26.0) | `POST /v1/auth/cookie/refresh` is a `harness-error` in both modes: Prism stopped answering before it | 3 |
| `golden-request-validation.tsv` | `example-value:25903f3bc462/empty-body-oneof-required` (langchain-agent-server) | partial | last whole measurement at crozier `24a828bf98` | 55 python-enums calls accepted; all 63 literals calls and 8 python-enums calls are `harness-error` | 0 |
| `golden-request-validation.tsv` | `output:7313a0c63d5f/content-type-header-unexposed`, `…/get-content-type-header-omitted` (vtex-pricing) | partial | last whole measurement at crozier `24a828bf98` | `GET /pricing/tables` and 9 other calls are `harness-error`, so each count is a lower bound | 1 and 3 |

resemble-ai has no gap row. Its 218 calls are in the not-measured table below.

### Runtime checks on both trees

`bash $S/rt/run.sh $R $S/bin/crozier` ran each row of
[`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) against two
trees, in the row's mode:

- **crozier's tree:** the golden's committed source, prepared by `python3
  tools/corpus/corpus_sources.py prepare --fixture <golden>` and generated by
  `crozier generate --no-config --spec <source> --output crozier
  --package-name fern --project-name default_package_name --enum-type
  <mode>`. All 7 generations exited 0.
- **the pair's tree:** the committed `tests/fixtures/<golden>/expected`,
  with its `expected-literals` overlay applied in literals mode.

Each side then ran `python $S/rt/checks.py <gap> src [<mock URL>]` from its
tree, under the checkout's venv (pydantic 2.14.0). The check is the row's
stated one: the import, parse or worked call the record names. Petstore's
check sent its call to a Prism 5.14.2 mock of the source with security
removed. Observed, verbatim from the logs:

| gap | golden (mode) | check | crozier `e6dedc24d9` | committed pair tree |
|---|---|---|---|---|
| `output:168b8aaa6948/client-package-shadows-client-module` | rapidata-identity (python-enums) | `from fern import FernApi` | passes: `from fern import FernApi` imports | fails: `ImportError: cannot import name 'FernApi' from 'fern'` |
| `output:c44f6890e394/circular-import-profit-and-loss-records` | apideck.com-accounting (python-enums) | `from fern.types import ProfitAndLossRecords` | passes: imports | fails: `ImportError: … cannot import name 'ProfitAndLossRecords' from partially initialized module 'fern.types.profit_and_loss_records' (most likely due to a circular import)` |
| `output:895f35189bd7/circular-import-map-typing-result` | nussknacker (literals) | `from fern.types import MapTypingResult` | passes: imports | fails: `ImportError: … cannot import name 'MapTypingResult' from partially initialized module 'fern.types.map_typing_result' (most likely due to a circular import)` |
| `output:57c5f7cf776d/typeadapter-not-fully-defined-documents` | cradl (python-enums) | `parse_obj_as(Documents, {"documents": []})` | passes: returns a `Documents` | fails: ``PydanticUserError: `TypeAdapter[<class 'fern.types.documents.Documents'>]` is not fully defined`` |
| `output:b31aecaefae2/model-not-fully-defined-query-request` | helixdb-http-api (python-enums) | `parse_obj_as(QueryRequest, {"request_type": "read", "query": {}})` | passes: reaches field validation (1 field error); `QueryRequest_Read` is fully defined | fails: ``PydanticUserError: `TypeAdapter[typing.Annotated[… QueryRequest_Read \| … QueryRequest_Write, …discriminator='request_type'…]]` is not fully defined`` |
| `output:754c42c97b30/enum-member-collision-created-at` | npq-registration (python-enums) | `import fern.types`, resolve every name of `__all__` | passes: imports, and all 77 names of its `__all__` resolve | fails: `TypeError: 'CREATED_AT' already defined as 'created_at'` |
| `example-value:e1a2480ffa44/pet-example-omits-required-photo-urls` | swagger-petstore (python-enums) | run `reference.md`'s `add_pet` worked example against the mock | passes: the worked example sends its request and returns a `Pet` | fails: `TypeError: Pet.__init__() missing 1 required keyword-only argument: 'photo_urls'` |

### Request validation at the finished tree

The committed sweep
([its command](#rebuilding-the-request-validation-sweep)) ran with
`CROZIER_BIN` at `e6dedc24d9`, `--mock-security stripped` and Prism 5.14.2.
It ran over all 436 goldens and both registered modes, and exited 3
(`harness-error` records present). The 12 goldens where Prism stopped
answering were swept again on their own. The re-run reproduced every crash,
and its records replace the first run's for those goldens. The merged result
is 25,067 calls: 22,564 `accepted`, 1,025 `rejected`, 1,008
`harness-error` and 470 `sdk-error`.

**Counting rule (manager ruling a9).** A gap's `finished_rejected` counts
the calls of its operation that are still rejected *for the gap's own
cause*. A `known Fern bug matched (user ruling u1)` row takes the full count
of its cause, wherever that cause appears in the golden. The other 602
rejected calls belong to no row. Each is attributed below to a class, and
each class is backed by a Prism probe built by hand: a security-stripped
copy of the document, or a minimal one, sent requests written by hand.
None of the 1,025 is left unattributed. 423 count toward a gap.

| class | calls | goldens (operations) | why, and the probe |
|---|---|---|---|
| `form-container-not-deserialized` | 93 | ft-aslan-downite (1), laposta (1), openparser-ocr (6), registered-literals-gravitlauncher-launcher-e883f698 (1), registered-literals-hashgraph-guardian-63ba2735 (1), registered-literals-malach-it-boruta-server-26683af5 (1), rgb-lightning-node (1), sftpgo (2), supabase-api-v1 (1), twilio.com-twilio_messaging_v1 (2), volview-backend-contract (1), zulip (17), zulip-jentic (14), zulip-jentic-entry (14) | Prism reads a form or query array as a string. `tags=a&tags=b`, `tags=a` and the JSON text `ids=[1,2]` each get 422 `must be array` |
| `form-scalar-matches-both-oneof-branches` | 4 | zulip (1), zulip-jentic (1), zulip-jentic-entry (1) | a form value is a string to Prism. `value=true` against a `boolean`/`string` `oneOf` gets 422 (both branches match), while `ff0000` gets 204 |
| `binary-body-read-as-text` | 107 | apache.org-qakka (1), loonfs (1), maif.local-otoroshi (4), otoroshi (100) | a non-JSON body is validated as text. An `application/octet-stream` `[1,2]` against an array schema gets 422 |
| `prefixitems-ignored` | 9 | marimo (1), marimo-client-class-name (1), marimo-plugins (6), short-io (1) | Prism's validator does not apply `prefixItems`, and rejects a valid tuple against the trailing `items` |
| `null-body-read-as-absent` | 4 | marimo-plugins (4) | a JSON `null` body is read as no body (`Body parameter is required`) |
| `multipart-related-not-parsed` | 2 | free5gc-namf-communication (1), free5gc-pdu-session (1) | Prism does not parse `multipart/related`, so the JSON part gets 422 `must be object` |
| `accept-header-parameter-checked` | 3 | komga (1), registered-literals-medizininformatik-initiative-dataportal-backend-4d419c8a (1) | a declared `Accept` parameter is validated against httpx's default. `Accept: */*` gets 422, while `application/json` gets 204 |
| `templates-matching-one-url` | 38 | registered-literals-hashgraph-guardian-63ba2735 (1), registered-literals-rd-alliance-metadata-catalog-v2-c5da87bb (9), vtex-marketplace-protocol (1), wiim-httpapi (4), zulip (2), zulip-jentic (2), zulip-jentic-entry (2) | Prism routes to the wrong template. In rd-alliance's own document, `/api2/datatype1` gets 422 `must have required property 'int'`, and an adjacent `{table}{int}` gets 422. In zulip's, `/users/iago@zulip.com` gets `user_id must be integer`, encoded or not. In vtex's, a valid cancel body gets 422 `reason` (from the sibling template) |
| `optional-exploded-object-query-absent` | 2 | happy-hamster (1) | an optional exploded object parameter left out is still required. A bare `/locations/search/x` gets 422 `coordinates` required |
| `styleless-object-query-read-by-name` | 8 | seldon-wrapper (4) | Prism accepts only `json=<JSON text>` for an object query parameter with no `style`. `reward=1.1` and `json[reward]=1.1` get 422, and `json={…}` gets 200. crozier's request is correct form/explode, departure [`empty-object-query-example`](../departures/evidence/empty-object-query-example.md) |
| `bracketed-query-name` | 4 | remeasured-arawa-workspace-0c8259f6 (2) | `uids[]` is matched to `uids%5b%5d`. Encoded or not, it gets 422 `required 'uids%5b%5d'` |
| `comma-in-path-value` | 2 | spdustin-nws-api (2) | a comma in a path value is split as an array |
| `nested-array-path-value` | 2 | gambitcomm.local-mimic (2) | a path parameter that is an array of arrays has no serialization Prism parses |
| `documented-fix-node-mock-artefact` | 6 | svix-webhooks (4), torrentarr (2) | the fix node's recorded mock artefacts (svix `event_types`, torrentarr `kind`) |
| `deprecation-warning-counted` | 3 | electric-sql (3) | a deprecated parameter gets 204 with a `Warning`-severity violation, which the sweep counts as a rejection |
| `driver-synthesized-placeholder-value` | 31 | registered-literals-amrc-factoryplus-documentation-be5e3789 (1), registered-literals-confluentinc-schema-registry-sdk-go-aa65c204 (14), registered-literals-webr0m-teldrive-nodejs-bb74a9e2 (1) | the call's value is the sweep driver's placeholder for a snippet argument, not a worked value |
| `fern-fragment-path` | 149 | amazonaws.com-cloudformation (132), amazonaws.com-cloudfront (3), aws-importexport (12), aws-mobileanalytics (1) | known Fern bug crozier matches ([below](#known-fern-bugs-matched-with-no-ledger-row)) |
| `fern-path-value-slash-unencoded` | 120 | braintrust-dev (1), meow-sci-gatos-sim (1), nimisampo (1), openepcis-dpp-ready (7), osparc-simcore-webserver (13), registered-literals-crate-works-ro-crate-api-f2457da3 (8), registered-literals-konfig-sdks-openapi-examples-63042193 (29), vtex-marketplace-protocol (2), wiim-httpapi (2), zulip (3), zulip-jentic (3), zulip-jentic-entry (3) | known Fern bug crozier matches ([below](#known-fern-bugs-matched-with-no-ledger-row)) |
| `u1-cause-no-row` | 11 | get-a-room (1), huatuo-server (4), microcks.local (1), registered-literals-fossology-fossology-rest-dotnet-7da1db69 (1), registered-literals-touk-nussknacker-895f3518 (1) | the cause of an existing u1 row, at a call no row names ([below](#known-fern-bugs-matched-with-no-ledger-row)) |
| `unsatisfiable-cause-no-row` | 4 | registered-literals-atacan-assemblyai-10ca68af (1), registered-literals-jentic-jentic-public-apis-2011299d (1) | AssemblyAI's contradictory `TranscriptParams`, in two copies of the document that have no row ([the contradictory schemas](../departures/evidence/invalid-example-values/README.md#the-contradictory-schemas)) |

The goldens (operations) column counts operations. `calls` counts both
modes.

**Calls not measured.** 1,478 calls over 32 goldens never reached a verdict
(`harness-error` or `sdk-error`), and none of them counts toward any row:

| golden | calls not measured | why |
|---|---|---|
| bungie.net | 134 | Prism never listened |
| crozier-sdk-extensions | 2 | the mock answers a server-sent-events call with `application/json` |
| ere-ps-app | 9 | the mock timed out |
| helios-verifiable-api | 12 | Prism exited before listening |
| langchain-agent-protocol | 1 | the mock answered with a protocol upgrade |
| langchain-agent-server | 71 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| loris-dataquery | 5 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| mockserver | 2 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| osparc-director-v2 | 4 | the worked call's base URL has no scheme |
| qredence-fleet-rlm | 1 | the mock answered with a bad `Content-Length` |
| registered-literals-apis-guru-openapi-directory-a0bd29a9 | 220 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| registered-literals-azure-samples-digitization-4f917fb1 | 16 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| registered-literals-blues-notehub-js-9c5b2b63 | 4 | the driver cannot synthesize an enum argument of a placeholder snippet |
| registered-literals-malach-it-boruta-server-26683af5 | 22 | the worked call names an absolute host the driver does not repoint |
| registered-literals-marcelo-earth-generative-manim-8e1e6b29 | 2 | the mock answers a server-sent-events call with `application/json` |
| registered-literals-pai-os-paios-413656b4 | 2 | the driver cannot synthesize an enum argument of a placeholder snippet |
| registered-literals-radio-aktywne-jasmine-bf07beed | 2 | the mock answered with a bad `Content-Length` |
| registered-literals-radio-aktywne-magnolia-f02e99f9 | 2 | the mock answered with a bad `Content-Length` |
| registered-literals-resemble-ai-resemble-mcp-48c5814b | 218 | the client takes no `base_url` (multi-URL environment), so the driver cannot point it at the mock (`sdk-error`) |
| registered-literals-siafoundation-walletd-f03d7dc2 | 2 | the driver cannot synthesize an enum argument of a placeholder snippet |
| registered-literals-truefoundry-trueforge-09fcb1c2 | 4 | the mock answers a server-sent-events call with `application/json` |
| registered-literals-truefoundry-trueforge-e259dee6 | 4 | the mock answers a server-sent-events call with `application/json` |
| registered-literals-webr0m-teldrive-nodejs-bb74a9e2 | 222 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it (216); the mock answered with a bad `Content-Length` (6) |
| registered-literals-zalando-incubator-agentic-identity-broker-c7fb9242 | 6 | the worked call names an absolute host the driver does not repoint |
| slurmdb-rest | 30 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| spdustin-nws-api | 73 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| spezillm-openai | 2 | the driver cannot synthesize an enum argument of a placeholder snippet |
| trpc-openapi-app-router | 140 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| truefoundry-trueforge | 2 | the mock answers a server-sent-events call with `application/json` |
| truefoundry-trueforge-5adde28 | 2 | the mock answers a server-sent-events call with `application/json` |
| vtex-pricing | 10 | Prism stopped answering mid-run (connection refused), and the re-run reproduced it |
| webflow-v2 | 252 | the client takes no `base_url` (multi-URL environment), so the driver cannot point it at the mock (`sdk-error`) |

**Each row's count after the re-take.** Of the record's 145 rows, 53
changed ([listed above](#each-record-command-result-rows-changed)). Every row
of the gap classes reads 0, the unconfirmed and partial ones
[above](#unconfirmed-at-the-finished-tree) apart: 60 unclassified, 21 `fixed` and
7 `fern-defect`. Every `known Fern bug matched (user ruling u1)` row reads
the full count of its cause. 51 are nonzero and one,
`allof-branch-credentials-not-exposed`, is 0 (fossology's `/users/tokens`
rejections are its own `u1-cause-no-row` calls). The largest are nextcloud
`adbf311837cc` (226), seekstorm `apikey` (34), katana `tenantname` (22),
hashgraph's octet-stream body (18), subsloth (10), cloudfront's XML bodies
(9) and nussknacker's `text/plain` comment (6). Manager ruling a10 moved
portfoliooptimizer's three rows:

- `overlapping-oneof-risk-free` is now `unsatisfiable-schema` (2), recorded
  under [the contradictory schemas](../departures/evidence/invalid-example-values/README.md#the-contradictory-schemas).
- `required-undeclared-factorreturns` and
  `required-undeclared-benchmark-sharpe` are now u1 (1 each).

Ruling a10 also asked that seldon's two `5126e1a45f30` rows become u1. **That
part was declined**, through the decline channel, with this evidence. The
generated SDK sends `GET /send-feedback?reward=1.1` and
`/route?binData=c3RyaW5n`, which was checked against a local server, and that
is the correct form/explode request. Prism accepts only `json=<JSON text>`
for an object query parameter with no `style`. So those rows read 0 and close
as departure `empty-object-query-example`, and the calls fall under
`styleless-object-query-read-by-name`.

### The 16 a18 rows

Every row closed as a `departure`. Its comparison now matches, and its
request-validation gap, where one exists, reads 0. The departure's evidence
file cites the gap.

| gap | departure |
|---|---|
| `example-value:bddbfed903ec/tuple-min-items-anyof-items` | [`schema-rejected-array-length-example`](../departures/evidence/schema-rejected-array-length-example.md) |
| `example-value:d4160960180c/declared-datetime-form-part-example` | [`declared-example-over-placeholder`](../departures/evidence/declared-example-over-placeholder.md) |
| `example-value:d4160960180c/required-file-part-docstring-argument` | [`multipart-object-required-file-example`](../departures/evidence/multipart-object-required-file-example.md) |
| `output:13674fa8b33c/nullable-member-discriminated-wrapper` | [`nested-discriminator-flat-wire`](../departures/evidence/nested-discriminator-flat-wire.md) |
| `output:3e72b04d9e7d/form-reference-documents-whole-request` | [`request-alias-reference-parameters`](../departures/evidence/request-alias-reference-parameters.md) |
| `output:61ee364c4204/form-reference-documents-whole-request` | [`request-alias-reference-parameters`](../departures/evidence/request-alias-reference-parameters.md) |
| `output:481043a3e30d/object-query-deepobject-encoding` | [`object-query-parameter-form-style`](../departures/evidence/object-query-parameter-form-style.md) |
| `output:4e828cf153c4/all-dangling-mapping-item-union` | [`dangling-mapping-variant-fields`](../departures/evidence/dangling-mapping-variant-fields.md) |
| `output:4e828cf153c4/dangling-mapping-inline-property-union-unexplained` | [`dangling-mapping-variant-fields`](../departures/evidence/dangling-mapping-variant-fields.md) |
| `output:6024a778ac86/root-field-model-unwrapped` | [`root-field-model-wire-object`](../departures/evidence/root-field-model-wire-object.md) |
| `output:6a22f318010b/form-object-field-python-repr` | [`form-object-field-exploded`](../departures/evidence/form-object-field-exploded.md) |
| `output:99913b59c5d1/multipart-related-sent-as-form-data` | [`multipart-related-content-type`](../departures/evidence/multipart-related-content-type.md) |
| `output:aca024baae23/multipart-related-sent-as-form-data` | [`multipart-related-content-type`](../departures/evidence/multipart-related-content-type.md) |
| `output:d8d536ea8dac/utc-datetime-serialized-shorter-than-minlength` | [`length-bounded-datetime-query-offset`](../departures/evidence/length-bounded-datetime-query-offset.md) |
| `output:d8d536ea8dac/utc-datetime-serialized-shorter-than-minlength-required` | [`length-bounded-datetime-query-offset`](../departures/evidence/length-bounded-datetime-query-offset.md) |
| `output:e69dca9a046e/allof-inline-required-override` | [`inline-allof-required-override`](../departures/evidence/inline-allof-required-override.md) |

The sweep's facts behind them:

- happy-hamster `GET /locations` is accepted in both modes.
- maif's `POST /api/import` and `/api/otoroshi.json` are accepted
  (python-enums only).
- `d8d536ea8dac`'s 158 + 158 calls are all accepted.
- laposta `POST /campaign` (one call per mode, `list_ids`) and free5gc (one
  per mode, `must be object`) are rejected only for the mock classes
  `form-container-not-deserialized` and `multipart-related-not-parsed`.

### The 15 a19 rows

Ten are `witness` (#1073 settled them, and this tree re-derives them):

- `combo-allof-nullable-member`, `combo-map-of-nullable-values`,
  `combo-property-ref-to-nullable-target` and
  `combo-property-ref-to-read-only-target` are witnessed on golden reach.
- `combo-annotated-ref-property-example`,
  `combo-media-example-on-inline-allof-body`,
  `combo-media-example-on-ref-allof-body`,
  `combo-media-example-on-ref-union-body`,
  `combo-paginated-grouped-operation` and
  `combo-param-example-beside-ref-schema` are witnessed on an independent
  proof in `combination-cooccurrence.tsv`.

The five still open are `residual-ruled`, each re-attributed. Its ruling
opens with the attribution, and the ledger script refuses an open
combination without one:

| combination | attribution |
|---|---|
| `combo-anyof-schema-example` | `no feature-specific region:` the only arm that reads both features is a general union-example match |
| `combo-body-property-named-as-header-param` | `needs a new-spec search` |
| `combo-success-anyof-nullable` | `needs a new-spec search` |
| `combo-success-oneof-nullable` | `needs a new-spec search` |
| `combo-errors-shared-ref` | `entailment: co-occurrence only` |

### Ledger before and after

[`docs/byte-match-ledger.tsv`](../byte-match-ledger.tsv) was regenerated by
its script and has 1,721 rows. "Plan base" is `83fe79097b` (1,720 rows);
"start" is `e6dedc24d9`, after #1071–#1073.

| state | plan base | start | closeout |
|---|---|---|---|
| `fixed` | 637 | 637 | 632 |
| `departure` | 31 | 31 | 49 |
| `witness` | 628 | 638 | 638 |
| `no-change-owed` | 96 | 96 | 97 |
| `exhausted` | 142 | 142 | 142 |
| `stale` | 43 | 43 | 43 |
| `residual-ruled` | 86 | 76 | 62 |
| `residual-awaiting-ruling` | 57 | 58 | 58 |

By kind and state:

| kind | state | plan base | start | closeout |
|---|---|---|---|---|
| `example-value` | `fixed` | 324 | 324 | 321 |
| `example-value` | `departure` | 10 | 10 | 13 |
| `example-value` | `no-change-owed` | 9 | 9 | 10 |
| `example-value` | `residual-ruled` | 12 | 12 | 11 |
| `output` | `fixed` | 196 | 196 | 194 |
| `output` | `departure` | 21 | 21 | 36 |
| `output` | `no-change-owed` | 4 | 4 | 4 |
| `output` | `residual-ruled` | 59 | 59 | 46 |
| `output` | `residual-awaiting-ruling` | 3 | 3 | 3 |
| `combination` | `witness` | 70 | 80 | 80 |
| `combination` | `no-change-owed` | 13 | 13 | 13 |
| `combination` | `residual-ruled` | 15 | 5 | 5 |
| `combination` | `residual-awaiting-ruling` | 27 | 27 | 27 |
| `feature` | `witness` | 558 | 558 | 558 |
| `feature` | `no-change-owed` | 70 | 70 | 70 |
| `feature` | `exhausted` | 142 | 142 | 142 |
| `feature` | `residual-awaiting-ruling` | 27 | 28 | 28 |
| `rescreen` | `fixed` | 114 | 114 | 114 |
| `ticket` | `fixed` | 3 | 3 | 3 |
| `ticket` | `stale` | 43 | 43 | 43 |
| all | all | 1720 | 1721 | 1721 |

The moves from start to closeout:

- 16 a18 rows go from `residual-ruled` to `departure`.
- seldon's 2 rows go from `fixed` to `departure`.
- portfoliooptimizer's overlapping `oneOf` goes from `fixed` to
  `no-change-owed`, and its other 2 rows from `fixed` to u1
  `residual-ruled`.

**Rows outside the plan keep their state and ruling.** Comparing every row
at `e6dedc24d9` with the closeout ledger on `state` and `ruling`:

- 1,719 gap ids are in both.
- 21 changed state. They are exactly the 16 a18 rows, seldon's 2 and
  portfoliooptimizer's 3 above.
- 5 changed only their ruling. They are exactly the five open a19
  combinations, re-attributed [below](#the-15-a19-rows).
- The other 1,693 rows have the same state and ruling. All 50 rows ruled
  `user u1:` at `e6dedc24d9` are among them, and stay matched.
- Two gap ids were renamed with the refusal class their comparison now
  reads, `output:56bfc05b8704/crozier-refuses-unparseable-document` and
  `output:83370e017e97/…` → `…/crozier-refuses-unresolved-reference`. Each
  keeps its state (`residual-ruled`) and its empty-sdk-refused ruling.

Of the 1,693 unchanged rows, 33 differ in other columns:

- 9 now carry the [unconfirmed qualification](#unconfirmed-at-the-finished-tree)
  in their subject and evidence.
- 17 `fixed` causes now cite `comparisons.tsv`, whose row now matches,
  instead of `causes.tsv`.
- 7 restate a re-taken measurement in their subject: two
  `unsatisfiable-schema` request-validation counts (`b306bf445544`,
  `e2f76bafaae4`), two runtime cells (petstore and npq-registration) and
  three refusal messages (`4ca23f50f2e3`, `8b6ec3d44cfa` and
  `adfa0fdf98e2`).

Every residual ruling now opens with one of the six permitted attributions.
The 58 `residual-awaiting-ruling` rows are 40 spec-pool and 18
population-candidate rows, each awaiting the user's ruling.
`byte_match_ledger_test.py` holds the ledger to the script's output.

### The combined tree

The closeout tree was proved after its records were committed. Each check
below ran on that tree, and none of them changed it.

- **Weekly comparison.** `weekly.py apply` and `decide` ran on a fresh copy
  of the cached closeout bundle. The bundle's files equal the tree's, and its
  base was repointed to the closeout commit.
  - `apply` laid 1,440 items at the certified pair and regenerated the
    departures ledger and the invalid-example inventory in 4,212 s.
  - `decide` passed all 427 gates: 0 failing and 0 not checked. Among them
    are the `komga` and `webflow-v2` byte-match comparisons, and the
    whole-suite gate, where 1,386 tests passed and 616 were skipped.
  - The decision reads `diff` only for what the bundle carries, not for any
    comparison: CalorieNinjas' known Fern failure, the unsettled
    `heap-exhausted` refusal, and three corpus specs the bundle never
    fetched.
- **Census tests.** The `surface-census:test-census` suite passed: 834
  tests and their subtests, `byte_match_ledger_test.py` among them. The
  host's load (about 75) pushed the full run past its time limit at 551
  passed. The 283 tests it had not reached were then run on their own, and
  all passed.
- **Coverage headline.** `tools/surface-census/restate-coverage.py` reports
  no drift (exit 0), and
  `tools/witness-search/witness-populations-record.py --check` passes.

### Ticket evidence

- **#84, #85 and #86**: their fixtures (`recursive-types`,
  `nested-core-imports`, `malformed-property-schema`) are registered goldens
  that byte-match in the golden suite.
- **#91**: its repro shapes were re-run on the finished binary: a shared
  parameter `$ref`, a shared `requestBody` `$ref`, and `oneOf`, `anyOf` and
  empty-object bodies. It generates 44 files, with a method for each of
  `shared_param`, `shared_body`, `one_of_body`, `any_of_body` and
  `empty_body`.
- **#78**: `x-crozier-ignore`/`x-fern-ignore` with the dual-header policy
  (`src/openapi.rs`, #80).
- **#188**: the census selectors `operation.tags:multiple`,
  `operation.operationId:duplicate` and `openapi.paths:normalized-collision`
  are present, and their three rows are golden
  (`docs/openapi-surface/document-paths.md`).
- **#993**: no identity carries an `<owner>--<repo>/` prefix in any of the
  five population or outstanding-candidate indexes, re-counted on this tree
  (0, 0, 0, 0, 0; the record [above](#issue-993) has 15, 15, 13, 15, 0).
- **#1025**: `sdk_env_aliased_discriminated_unions_parse_under_both_pydantic_majors`
  (`crates/crozier-e2e/tests/e2e/naming_acceptance.rs`).

### Left out of this plan

- #786, #787 and #788: the measuring process.
- #459 and #476: dev-loop speed and the local coverage gate.
- #817, #822 and #1019–#1022: CI time and profiling.
- #83: Overlays.
- The remainder of #148, which needs a new-spec search.
- #60: Swagger 2.0, out of scope by standing ruling.
- The 11 population-screen documents of #1039.
- Every item that needs a new specification. There are 61, each a ledger row:
  - **Ruled `needs a new-spec search`** (3 combinations):
    `combo-body-property-named-as-header-param`,
    `combo-success-anyof-nullable` and `combo-success-oneof-nullable`.
  - **Awaiting the user's answer on the 40-hour spec-pool re-download**
    (manager ruling a0, 40 rows).
    - 28 features: `additional-properties-schema@hoist_union_variant`,
      `allof-extends-oneof-object-refused`, `allof@add_object`,
      `allof@field_type_ref`, `allof@prop_type_ref`,
      `anyof-array-variant-inline-enum-item@hoist_union_variant`,
      `anyof-map-variant-anyof-value@hoist_union_variant`,
      `component-same-primitive-union`, `enum@example_member`,
      `format-int64@bounded_example_literal`, `nullable-query-array-items`,
      `oneof-anyof-variant@field_type_ref`,
      `oneof-anyof-variant@prop_type_ref`,
      `oneof-discriminated-union@nested_array_element`,
      `oneof@build_endpoint`, `oneof@hoist_error_body_types`,
      `property-oneof-residual@untagged_inline_discriminator`,
      `property-oneof-sole-string-enum-member@supplement`,
      `ref-pointer-undeclared-component-head@discriminated_union`,
      `ref-pointer-undeclared-component-head@resolve_schema_pointer`,
      `remote-document-local-pointer-resolved-against-root`,
      `remote-ref-at-use-site-inlined`, `schema-example-null@supplement`,
      `schema-example-outside-enum@example_matches_type_through`,
      `schema-name-builtin-complex`, `security-scheme-header-extension-named`,
      `type-single@base_type_ref` and
      `undiscriminated-ref-oneof-sibling-properties-dropped`.
    - 9 combinations: `combo-allof-unresolved-nested-pointer`,
      `combo-anyof-beside-properties`, `combo-array-defs-pointer`,
      `combo-map-unresolved-nested-pointer`,
      `combo-nullable-allof-parent-own-property`,
      `combo-path-param-ref-pattern`, `combo-property-defs-pointer`,
      `combo-property-unresolved-nested-pointer` and
      `combo-tag-only-operation-id`.
    - 3 outputs, each a comparison whose relative `$ref` sibling was never
      acquired: `3a8dc3a8efd7`, `7aa3e80e307f` and `9b189eab08ff`
      (`/not-measured-sibling-file-missing`).
  - **Awaiting the user's decision to fund the certified generation of the
    population screen's unsettled candidates** (manager ruling a17,
    18 combinations, each `@unsettled-candidates`):
    `combo-allof-unresolved-nested-pointer`,
    `combo-array-unresolved-nested-pointer`,
    `combo-body-property-named-as-path-param`,
    `combo-header-array-accepted-placements`, `combo-header-string-default`,
    `combo-map-beside-oneof`, `combo-nullable-allof-parent-own-property`,
    `combo-property-anyof-composed-sibling`,
    `combo-property-unresolved-nested-pointer`,
    `combo-query-param-inline-object`,
    `combo-request-unresolved-nested-pointer`,
    `combo-required-query-array-enum-items`,
    `combo-response-unresolved-nested-pointer`,
    `combo-success-anyof-nullable`, `combo-success-oneof-nullable`,
    `combo-tag-only-operation-id`, `combo-unrequired-tag-anyof-reference` and
    `combo-unrequired-tag-oneof-reference`.

## Closeout over the finished tree (2026-12-20)

Measured on crozier `134f33a893` (v0.0.188, `cargo build --release`) against
the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0. It delivers
#1049. Where a figure differs from an earlier section, this one supersedes it.

One change landed after that build: `src/departures/worked_arguments.rs`, the
rule `crozier compare` recognises two worked calls by (manager ruling a47). It
changes no generated file. The build before it and the build after it generated
the same bytes for all 436 registered goldens in every registered mode and for
`30d1f6be63dd` and `e69dca9a046e` in both modes: 632 trees, 116,152 files, 0
different. The sweep ran on the first build, and the comparisons and controls
on the second.

**What was not re-measured.** The 7 rows of
[`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) stand exactly as
measured at `e6dedc24d9`. A command guard on the measuring host refused the
re-take. Only the user can clear that guard, and the manager ruled the check
was not to be run (ruling a48). No ledger row was marked complete on the
strength of those rows being current.

### Ledger before and after (2026-12-20)

[`docs/byte-match-ledger.tsv`](../byte-match-ledger.tsv) has the same 1,721 gap
ids at `134f33a893` and here.

| state | before | after |
|---|---|---|
| `fixed` | 632 | 629 |
| `departure` | 49 | 49 |
| `witness` | 638 | 638 |
| `no-change-owed` | 97 | 97 |
| `exhausted` | 142 | 142 |
| `stale` | 43 | 43 |
| `residual-ruled` | 62 | 65 |
| `residual-awaiting-ruling` | 58 | 58 |

Ten rows changed, three of them in state. No row moved to a complete state.

| row | state | cause of the change |
|---|---|---|
| `example-value:a765cfec420d/node-required-properties-missing` (webflow-v2) | `fixed` → `residual-ruled` | 4 calls rejected: the document's node `oneOf` has overlapping branches (u1) |
| `example-value:a765cfec420d/product-sku-required-properties-missing` (webflow-v2) | `fixed` → `residual-ruled` | 2 calls rejected: the document requires `name` and `slug` and declares neither (u1) |
| `example-value:a765cfec420d/publish-item-oneof-ambiguous` (webflow-v2) | `fixed` → `residual-ruled` | 2 calls rejected: the document's two `oneOf` branches overlap (u1) |
| `example-value:a765cfec420d/custom-font-empty-body-minproperties` (webflow-v2) | `fixed` | measured for the first time on a finished tree: accepted in both modes |
| `example-value:25903f3bc462/empty-body-oneof-required` (langchain-agent-server) | `fixed` | no longer partial: measured whole, 0 rejected |
| `example-value:a0bd29a9ae19/integer-enum-of-strings-unsatisfiable` | `no-change-owed` | no longer unconfirmed: count 2 → 6 |
| `example-value:a0bd29a9ae19/integer-enum-of-labelled-strings` | `no-change-owed` | both modes measured: count 2 → 4 |
| `output:7313a0c63d5f/content-type-header-unexposed` (vtex-pricing) | `residual-ruled` | no longer partial: count 1 → 4 |
| `output:7313a0c63d5f/get-content-type-header-omitted` (vtex-pricing) | `residual-ruled` | no longer partial: count 3 → 7 |
| `output:bb74a9e2/refresh-cookie-unexposed` (teldrive) | `residual-ruled` | no longer unconfirmed: the same count, 3, measured on this tree |

**Why the three webflow-v2 rows read `fixed`.** Their calls never reached the
mock: the client takes no `base_url`, so all 252 raised before sending and the
rows read 0. That state rested on no measurement. The worked calls are the
pair's own and the golden byte-matches, so each rejection is the document's
defect, not the generator's. The manager ruled them u1, as ruling a10 did for
portfoliooptimizer's rows of the same shapes.

**Could the same cause hide another row?** No. Each golden with a call the
sweep did not measure was checked against its gap rows. The only rows whose own
calls were among them are the ten above and teldrive's
`example-value:bb74a9e2/uploadid-uuid-placeholder`. That row stays 0: its call
is rejected for the sweep driver's own placeholder, not a worked value.
resemble-ai, the other golden whose
client takes no `base_url`, has no gap row, and all 218 of its calls are
accepted once its client reaches the mock.

### Provenance of the sweep (2026-12-20)

One run of [the published command](#rebuilding-the-request-validation-sweep)
with `--mock-start-seconds 1800 --jobs 4` and `CROZIER_BIN` at the release
build, 2026-12-20T13:30:35Z to 14:03:15Z. It exited 3 (completed, with
`harness-error` records). `run.json` reads: `contract_version` 2,
`prism_version` 5.14.2, `prism_package` `@stoplight/prism-cli@5.14.2`,
`crozier_version` `crozier 0.0.188`, `invocation` goldens `all`, modes
`registered`, mock_security `stripped`, with 436 documents. Its `summary.tsv`
total:

| | calls | accepted | rejected | sdk_errors | harness_errors | accepted_with_warnings |
|---|---|---|---|---|---|---|
| the sweep | 25,067 | 22,573 | 1,020 | 470 | 1,001 | 3 |
| with the 12 goldens below re-driven | 25,067 | 23,696 | 1,060 | 0 | 308 | 3 |

Prism 5.14.2 dies on some requests, and every later call of that golden and mode
is then a `harness-error`. Two clients cannot be pointed at it at all. So 12
goldens were driven again on the same build and the same mock, one call at a
time with the mock restarted whenever it died, and those records replace the
sweep's for those goldens. No verdict the sweep had reached changed. Three things
differ from the sweep:

- **A client with no `base_url`** (webflow-v2, resemble-ai) gets
  `environment=<its Environment class>(<each URL>="<mock URL>")` in the worked
  call's constructor instead of `base_url="<mock URL>"`. Nothing else in the
  call changes. The committed sweep cannot do this yet.
- **A mock that dies answering.** For 15 calls Prism's log reads `The request
  passed the validation rules` and then it dies building its response. The
  request was accepted, and those calls are counted as accepted above.
- **A mock that dies validating** has given no verdict, and the call stays a
  `harness-error`.

**Re-taken by the committed sweep (2026-12-21).** The hand re-drive is now the
sweep's own (contract version 3, #1132): it points a client with no `base_url`
at the mock through its environment class, does not follow a redirect the mock
answers, fills a placeholder's enum argument, restarts a mock that leaves a
request unanswered, and has the offline full-schema validator
(`tests/support/worked_calls_validate.py`) judge each request Prism did not
answer; each record's `judged_by` names its judge. One run of
[the published command](#rebuilding-the-request-validation-sweep) with
`--goldens` the 28 goldens of [the no-verdict table](#the-308-calls-re-taken-2026-12-21),
`--modes registered --mock-security stripped --mock-start-seconds 1800 --jobs 4`
and `CROZIER_BIN` at the release build of crozier `0ced7012ae` (v0.0.190; its
`src/` and `templates/` are `f662ece2ab`'s), 2026-12-21T12:04:51Z to 12:37:09Z.
It exited 0. `run.json` reads: `contract_version` 3, `prism_version` 5.14.2,
`prism_package` `@stoplight/prism-cli@5.14.2`, `crozier_version`
`crozier 0.0.190`, `invocation` those 28 goldens, modes `registered`,
mock_security `stripped`, with 28 documents and 140 mock starts. Its
`summary.tsv` total, and the whole sweep with its records for those goldens:

| | calls | accepted | rejected | sdk_errors | harness_errors | accepted_with_warnings |
|---|---|---|---|---|---|---|
| the re-take (28 goldens) | 2,704 | 2,619 | 85 | 0 | 0 | 0 |
| the sweep, those goldens re-taken | 25,067 | 23,952 | 1,112 | 0 | 0 | 3 |

2,442 of the re-take's calls are judged by Prism and 262 offline: every call of
bungie.net (134; Prism did not listen within 1,800 s) and helios-verifiable-api
(12; Prism exited before listening), and 116 Prism left unanswered. Outside
the 308, the re-take changed two verdicts: teldrive's `POST
/v1/auth/cookie/refresh`, once accepted by a Prism that does not read cookies,
is now unanswered by it and rejected offline in each mode, for the cause of
`output:bb74a9e2/refresh-cookie-unexposed`, which already counted it. Every
other rejection in the 28 goldens is the one the record already counts: 33
calls.

### The rejected calls (2026-12-20)

All 1,060 are attributed: 446 count toward a gap row and 614 fall to a class
that [the previous closeout](#request-validation-at-the-finished-tree) defines,
with its probe. Counts follow ruling a9. These classes changed, and every other
class keeps the count and goldens it has there:

| class | before | after | why |
|---|---|---|---|
| `deprecation-warning-counted` | 3 | 0 | contract version 2 records them as `accepted-with-warnings` (#1088) |
| `styleless-object-query-read-by-name` | 8 | 6 | one seldon-wrapper operation is now accepted in both modes. Its worked calls did not change, and the record already notes that the mock's verdicts vary there |
| `comma-in-path-value` | 2 | 6 | spdustin-nws-api (3 operations) measured beyond the first crash |
| `driver-synthesized-placeholder-value` | 31 | 34 | teldrive (2 operations, both modes) measured beyond the first crash |
| `optional-exploded-object-query-absent` | 2 | 12 | webflow-v2's 5 `analyze/reports` operations, both modes, measured for the first time |

Of the record's 145 rows, 10 changed. Nine changed `finished_rejected`: the
seven in the ledger table above, and two that only correct an error. The
previous closeout swapped katana's two counts:
`output:7ddfc4202f39/mixed-case-json-media-type-body-not-exposed` is 22 and
`output:7ddfc4202f39/required-names-undeclared-tenantname` is 2. The tenth,
teldrive's `refresh-cookie-unexposed`, changed only its `cause`. Prism does not
validate cookies, so its count is `worked_calls_validate.py`'s (jsonschema
4.26.0, pydantic 2.14.1) on this build: 3 worked calls rejected in each mode.

**The 308 calls with no verdict.** None is a call a gap row counts.

| golden | calls | why |
|---|---|---|
| bungie.net | 134 | Prism did not start listening within 1,800 s |
| trpc-openapi-app-router | 50 | Prism dies validating: `deepObject.js`, `Cannot read properties of undefined (reading 'type')` |
| registered-literals-malach-it-boruta-server-26683af5 | 22 | the worked call names an absolute host the driver does not repoint |
| registered-literals-azure-samples-digitization-4f917fb1 | 16 | Prism dies routing: `Malformed path ''` |
| helios-verifiable-api | 12 | Prism exits before listening |
| registered-literals-webr0m-teldrive-nodejs-bb74a9e2 | 12 | `HEAD` calls: the mock's reply has a bad `Content-Length`. Its log says each request passed |
| registered-literals-apis-guru-openapi-directory-a0bd29a9 | 10 | Prism dies validating: `simple.js`, `Cannot read properties of undefined (reading 'split')` |
| registered-literals-truefoundry-trueforge-09fcb1c2, registered-literals-truefoundry-trueforge-e259dee6 | 4 each | the mock answers a server-sent-events call with `application/json` |
| crozier-sdk-extensions, registered-literals-marcelo-earth-generative-manim-8e1e6b29, truefoundry-trueforge, truefoundry-trueforge-5adde28 | 2 each | the mock answers a server-sent-events call with `application/json` |
| registered-literals-zalando-incubator-agentic-identity-broker-c7fb9242 | 6 | the worked call names an absolute host the driver does not repoint |
| osparc-director-v2 | 4 | the worked call's base URL has no scheme |
| registered-literals-blues-notehub-js-9c5b2b63 | 4 | the driver cannot synthesize an enum argument of a placeholder snippet |
| spdustin-nws-api | 4 | Prism dies validating: `simple.js`, `Cannot read properties of undefined (reading 'split')` |
| registered-literals-pai-os-paios-413656b4, registered-literals-siafoundation-walletd-f03d7dc2, spezillm-openai | 2 each | the driver cannot synthesize an enum argument of a placeholder snippet |
| registered-literals-radio-aktywne-jasmine-bf07beed, registered-literals-radio-aktywne-magnolia-f02e99f9 | 2 each | the mock's reply has a bad `Content-Length` |
| qredence-fleet-rlm | 1 | the mock's reply has a bad `Content-Length` |
| ere-ps-app | 2 | the mock timed out |
| mockserver | 2 | `PUT /mockserver/contractTest`: the mock stops answering |
| langchain-agent-protocol | 1 | the mock answered with a protocol upgrade |
| loris-dataquery | 1 | Prism dies validating: `delimited.js`, a delimited style on a parameter that is no array |
| slurmdb-rest | 1 | Prism dies validating: `label.js`, a label-style parameter without its `.` prefix |

### The 308 calls re-taken (2026-12-21)

[The committed sweep's re-take](#provenance-of-the-sweep-2026-12-20) gives every
one of the 308 a verdict: **258 `accepted`** (202 judged offline, 56 by Prism)
and **50 `rejected`** (offline), with no `accepted-with-warnings`, `sdk-error`
or `harness-error`. The 308 are identified per golden as the table above
counts them, and each count matches it: the calls `main`'s sweep (`f662ece2ab`)
records as `harness-error` where nothing crashed (re-run over those 17 goldens,
with crozier built from the same `src/`), every call where no mock started, the calls the re-take's
Prism left unanswered where it crashed, teldrive's 12 `HEAD` calls, and
mockserver's `PUT /mockserver/contractTest`.

| golden | calls | verdict | judge | what the sweep now does |
|---|---|---|---|---|
| bungie.net | 134 | accepted | offline | drives the calls unsent, as no mock listens |
| trpc-openapi-app-router | 50 | **rejected** | offline | restarts the mock each time it dies (48 restarts); new row `example-value:3d78deb7f904/json-content-query-parameter-name` |
| registered-literals-malach-it-boruta-server-26683af5 | 22 | accepted | Prism | does not follow the mock's redirect to another host |
| registered-literals-azure-samples-digitization-4f917fb1 | 16 | accepted | offline | restarts the mock (`Malformed path ''`) |
| helios-verifiable-api | 12 | accepted | offline | drives the calls unsent, as no mock starts |
| registered-literals-webr0m-teldrive-nodejs-bb74a9e2 | 12 | accepted | offline | judges the `HEAD` requests offline (bad `Content-Length`) |
| registered-literals-apis-guru-openapi-directory-a0bd29a9 | 10 | accepted | offline | restarts the mock (`simple.js`) |
| registered-literals-truefoundry-trueforge-09fcb1c2, registered-literals-truefoundry-trueforge-e259dee6 | 4 each | accepted | Prism | keeps Prism's verdict on a stream it answered as JSON |
| crozier-sdk-extensions, registered-literals-marcelo-earth-generative-manim-8e1e6b29, truefoundry-trueforge, truefoundry-trueforge-5adde28 | 2 each | accepted | Prism | the same |
| registered-literals-zalando-incubator-agentic-identity-broker-c7fb9242 | 6 | accepted | Prism | does not follow the redirect |
| osparc-director-v2 | 4 | accepted | Prism | gives the client its `base_url` (the live driver's text match took `product_api_base_url=` for it) |
| registered-literals-blues-notehub-js-9c5b2b63, registered-literals-siafoundation-walletd-f03d7dc2 | 4, 2 | accepted | Prism | fills the placeholder's enum (`Literal`) argument with its first member |
| registered-literals-pai-os-paios-413656b4, spezillm-openai | 2 each | accepted | offline | fills the enum argument; Prism then left the request unanswered |
| spdustin-nws-api | 4 | accepted | offline | restarts the mock (`simple.js`) |
| registered-literals-radio-aktywne-jasmine-bf07beed, registered-literals-radio-aktywne-magnolia-f02e99f9 | 2 each | accepted | offline | judges the request offline (bad `Content-Length`) |
| ere-ps-app | 2 | accepted | offline | restarts the mock it timed out on |
| mockserver | 2 | accepted | Prism | none needed: this run's mock answered `PUT /mockserver/contractTest` |
| qredence-fleet-rlm | 1 | accepted | offline | judges the request offline (bad `Content-Length`) |
| langchain-agent-protocol | 1 | accepted | offline | judges the request offline (protocol upgrade) |
| loris-dataquery, slurmdb-rest | 1 each | accepted | offline | restarts the mock (`delimited.js`, `label.js`) |

**The 50 new rejections.** Every query operation of trpc-openapi-app-router
declares `input` with `content: application/json` (an object schema). Both
SDKs type it `str`, and the worked call passes the parameter's own name,
`input="input"`, which is not the JSON object its `content` declares
(`query parameter 'input'=['input']: value: ['input'] is not of type
'object'`). crozier's call equals the pair's, and the golden byte-matches, so
`same_as_pair` is yes. It is the query-parameter twin of the departure
[`content-parameter-json-example`](../departures/evidence/content-parameter-json-example.md),
which corrects only path parameters. The probe is that departure's own, the
validator over a JSON-`content` parameter passed its name. The re-take changes
no generated output, so the row is for now a known Fern bug crozier matches
(user ruling u1), with all 50 calls. Manager ruling a5 fixes it in this plan:
the node `query-content-parameter-json-example` extends the departure to query
parameters and closes the row as that departure. The ledger gains that one row, 1,721 → 1,722 gap ids,
and `residual-ruled` 65 → 66. Of the sweep's 1,112 rejected calls, 498 count
toward a gap row (the 446 before, these 50, and teldrive's 2 cookie calls) and
614 fall to a class, as before.

**Closed (2026-12-22).** The node `query-content-parameter-json-example`
extended the departure to required query parameters whose JSON `content`
schema is an object or an array, so trpc-openapi-app-router's calls pass
JSON (`input='{"name":"string"}'`), and the three zulip goldens'
`matches_narrow` calls pass their media examples (`msg_ids="[31,32]"`). The
offline judge reads a JSON-content query parameter's one value as its
serialized text, as it reads a path parameter's. Its re-take of the golden
(`--goldens trpc-openapi-app-router`, the invocation above) accepts all 140
calls in both modes, the 50 included, so the row reads `departure`
(`content-parameter-json-example`), and `residual-ruled` is back to 65.

No call is left without a judge. A call that sends no request (a placeholder
argument nothing synthesizes) would stay a `harness-error` saying so, and so
would a request whose schema the offline validator cannot fetch. The re-take
met neither.

### The ten rows the previous closeout left open

All ten are settled by a measurement on this tree, so
[`unconfirmed.tsv`](unconfirmed.tsv) lists none.

| row | measurement |
|---|---|
| control `after-mockserver` | its document was rebuilt byte for byte (`c509381e19dc`) from the committed source; `crozier compare` exits 0 with 505 files, 0 differing and 43 departures. The unperturbed document mismatches the same tree in 2 files |
| webflow-v2, 4 rows | 252 calls driven: custom-font 0 rejected, node 4, product/sku 2, publish-item 2 |
| `a0bd29a9ae19/integer-enum-of-strings-unsatisfiable` | 6 rejected: `PUT` and `PATCH …/Pool/{poolName}` and `PUT …/PoolGroup/{poolGroupName}`, both modes |
| `bb74a9e2/refresh-cookie-unexposed` | 3 worked calls rejected per mode, `required cookie parameter 'teldrive_refresh' is not sent` |
| `25903f3bc462/empty-body-oneof-required` | 126 calls driven, 0 rejected |
| `7313a0c63d5f`, 2 rows | 14 calls driven, 11 rejected for a missing `Content-Type` header: 4 and 7 |

### The other records (2026-12-20)

- **[`comparisons.tsv`](comparisons.tsv)** (337 rows, 312 changed, all only in
  `departures_applied`). All 311 `match` rows match again. The other 26 rows
  keep their outcome: 12 `fern-refuses`, 10 `crozier-refuses` and 4
  `not-measured-sibling-missing`. Every compared tree gains the object path
  encoder's departure (#1083), and 15 rows gain more. Before the recogniser
  fix, `30d1f6be63dd` and `e69dca9a046e` mismatched in both modes although
  their output was the corrected one. Both now match in both modes.
- **[`example-combination-controls.tsv`](example-combination-controls.tsv)**
  (11 rows, all changed). All 11 exit 0 with 0 differing files, each with that
  one more departure. `after-mockserver`'s note now says how to rebuild it.
- **[`registered-unmatched.tsv`](registered-unmatched.tsv)** (0 changed). The
  komga and webflow-v2 byte-match tests pass.
- **[`registrations.tsv`](registrations.tsv)** (0 changed). 10 of 10 source
  digests are equal.
- **[`causes.tsv`](causes.tsv)** and
  **[`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv)** (0 changed) are
  read against the comparisons, whose outcomes did not change.

### Tickets of this plan the ledger carries evidence for

#1025 is the only one with a ledger row of its own (`ticket:1025`). The rest
reach the ledger through the records it derives from:

| ticket | evidence |
|---|---|
| #1049 | this re-measurement and the regenerated ledger |
| #1080 | `escaped-type-shadowing-field`, applied where `ebe5c74e8888` matches |
| #1082 | `multipart-datetime-part-text`, applied where `d4160960180c` matches |
| #1083 | `object-path-parameter-simple-style`, applied in 312 comparisons |
| #1091 | `required-query-array-example`, applied where `3e72b04d9e7d` and `61ee364c4204` match |
| #1092 | `allof-required-body-argument` (`9aa05adffa32`, `e69dca9a046e`, and `58d3c068292d` in literals) and `required-body-fallback-argument` (`0d01bc9165a0`, `629017c503bd`) |
| #1093 | `object-path-parameter-docstring-example`, applied where `30d1f6be63dd` matches |
| #1063 | the counts come from the committed sweep |
| #1081, #1087, #1088 | the sweep behind those counts: whole client call paths, owned mock processes, warnings apart from rejections |

#1086 and #1089 changed goldens but no document the ledger compares. Their
departures are in `tests/fixtures/departures-ledger.tsv`. The plan's other
tickets (census, coverage, other validator work, worked-example bookkeeping
already in the previous ledger, and CI) change how things are measured or were
already recorded, and no ledger row rests on them here.

## Spec-pool witness search (2026-12-21 to 2026-12-23)

**Closeout.** The spec-pool witness search changes no generated output itself: no commit
of its own touches crozier's `src/`, so its own work moves no comparison and no golden
runtime check, and [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) is unchanged
by it. Its measurements below were taken at `f662ece2ab`. The one golden it registers,
`zoernert-vsi` (corpus row 7309), was measured there too: its
`zoernert_vsi_matches_fern_output` byte-matches both enum modes with `unmatched: &[]`.

Its branch then merged `main` at `83cee9c049` (merge `6831412c50`), which carries two
sibling fix nodes' generator changes: the `allof` group (#1160, `3cdf4ae598`,
[report](../spec-pool-fixes/allof/README.md)) and the `naming-remote` group (#1162,
`880142c625`, [report](../spec-pool-fixes/naming-remote.md)). Those change the output of
the eight document hashes those groups' causes name, so their comparisons were re-taken
at `eb7440e512`, a commit carrying both fixes
([below](#reconciled-at-the-merged-head-2026-12-23)). The goldens' runtime checks those
fixes can affect belong to their own nodes, whose reports record them.

What it adds to these records is new measurement, every comparison a `crozier compare` at
`f662ece2ab` against the document's tree in the certified-tree store:

- **[`comparisons.tsv`](comparisons.tsv)** gains 58 rows over 29 documents:
  - **2 byte-match.** `eddb41c2a6e6` is not registrable (its only grant is jentic's, under
    rulings a4 and a5). `e0e156fdcc73` is zoernert/vsi, registered as corpus row 7309.
  - **18 differ.** Every differing file is attributed in [`causes.tsv`](causes.tsv)
    (manager ruling a6):
    - 15 executors of the schema continuation's targets
      ([record](../openapi-surface/witness-search-fixture-only-schemas-continuation/README.md#spec-pool-pass-2026-12-21));
    - OmniTrustILM's `144ccbe10cca`, the generating executor of the first fixture-only
      search's `undiscriminated-ref-oneof-sibling-properties-dropped`
      ([record](../openapi-surface/witness-search-fixture-only-schemas/README.md#spec-pool-pass-2026-12-21));
    - two revisions of `Stodulski/vibe`, the admissible declarers of
      `schema-name-builtin-complex`
      ([record](../openapi-surface/witness-search-clients-extensions/README.md#spec-pool-pass-2026-12-22)).
  - **9 are `fern-refuses` with `refusal_class` `both-refuse:<class>`.** These are the
    combination population screen's certified-screen-pending candidates that Fern refuses
    at the pair and crozier refuses, in default and `--fern-strict` mode, for the matching
    reason (manager ruling a10). They settle as `both-refuse` in the population screen's
    `settlement.tsv` and derive no gap.
- **[`causes.tsv`](causes.tsv)** gains 86 rows: 51 root causes over 19 documents, one row
  per document and cause, with the same slug wherever one cause hits several documents.
  One of the 19 is control-derived rather than a real-world document:
  `output:61fc2aaff7e8/path-param-ref-schema-example-dropped-without-pattern`, from the
  paired removal over `spdustin-nws-api`
  ([record](../openapi-surface/witness-search-operation-combinations-parameters/README.md#spec-pool-pass-2026-12-22),
  manager ruling a34). Each cause is classified `awaiting-fix-decision` (ruling a11), and
  the fix nodes the manager split from this search own them (rulings a22 and a70).
- **[`registrations.tsv`](registrations.tsv)** gains three rows:
  - `component-same-primitive-union`, credited to corpus row 7305 `spdustin-nws-api`. A
    census of every committed corpus source over the key's selector
    (`components.schemas:same-primitive-union`) finds it declared by three: an
    openapi-generator sample and an openapi-generator test resource, which the
    eligibility rule refuses, and `spdustin-nws-api`. Its `ISO8601Interval` component is
    a `oneOf` of two `string` patterns, which its committed golden names after the last
    alternative, `ISO8601IntervalTwo` in `types/iso8601interval_two.py`.
    `spdustin_nws_api_matches_fern_output` byte-matches it with `unmatched: &[]`.
  - `combo-path-param-ref-pattern`, credited to the same row (ruling a34).
  - `combo-property-unresolved-nested-pointer`, credited to the new corpus row 7309
    `zoernert-vsi`.

Seven combination keys stay `search-incomplete` in the population screen's
[verdict table](../openapi-surface/witness-search-combination-populations/README.md#verdicts), and the
ledger rules each one by the reason that table gives:

- `combo-tag-only-operation-id` keeps one pending document that differs:
  wiremock's `bbci.co.uk-swagger.json` (`4ca23f50f2e3`). crozier refuses it as
  `unparseable-document`, and the ledger already carries that refusal as
  `output:4ca23f50f2e3/crozier-refuses-unparseable-document`, ruled under design-review
  ruling empty-sdk-refused. That ruled refusal is what keeps the key open; this search
  owes no generator gap for it (manager ruling a79).
- The six others are each past ruling a17's 5% bound of permanently unfetchable
  candidates, so they await a ruling on that bound.

The search's Fern-only refusals stay in its own records rather than here, because a
`fern-refuses` row would carry ruling a19's text (ruling a9). They are the three of the
`allof` `prop_type_ref` executors (continuation `screens.tsv`), the eight Persona versions
(the parameter, security and extension continuation), and chapdel/documentation (the
population screen's `settlement.tsv` detail).

### Reconciled at the merged head (2026-12-23)

Manager ruling a83 (on rulings a22 and a71/a72): this node reconciles only the 12 causes
`main` already carries, and the other causes stay `awaiting-fix-decision`, each owned by
its fix node (`spec-pool-fixes-union-nullable`, `spec-pool-fixes-multipart-misc`,
`spec-pool-fixes-examples`, and `spec-pool-fixes-search-causes` for
`path-param-ref-schema-example-dropped-without-pattern` and
`anonymous-operations-make-header-key-optional`). `gaps-closeout` re-measures and
re-labels those once they merge.

Each run is `crozier compare crozier.yml --json report.json --diff-dir diffs` (release
build of `eb7440e512`) of one document in one mode against its tree in the
certified-tree store, with the corpus naming (`package-name: fern`, `project-name:
default_package_name`) and `reference.command` copying the stored tree. The documents
came from the pool archive ([`docs/spec-pool.md`](../spec-pool.md)), except freee
`8f4005a727bd`, which was fetched once from
`freee/freee-mcp@687c1673e29a807db8fe88ac4106ccd0967e407b:openapi/sm-api-schema.json` and
checked against its SHA-256. No Fern ran.

| Document | Mode | Compared | Differing | Only pair | Only crozier | Departures | At `f662ece2ab` (differing+one-sided) |
|---|---|---|---|---|---|---|---|
| freee `08b02606a14c` | literals | 324 | 14 | 0 | 2 | 135 | 40 |
| freee `08b02606a14c` | python-enums | 325 | 14 | 0 | 2 | 134 | 40 |
| freee `8f4005a727bd` | literals | 315 | 14 | 0 | 2 | 135 | 40 |
| freee `8f4005a727bd` | python-enums | 316 | 14 | 0 | 2 | 134 | 40 |
| Waves `09465bcdf6ce` | literals | 343 | 7 | 0 | 0 | 64 | 12 |
| Waves `09465bcdf6ce` | python-enums | 344 | 7 | 0 | 0 | 63 | 12 |
| PeerTube `97ef59ca8e5b` | literals | 478 | 32 | 0 | 2 | 157 | 36 |
| PeerTube `97ef59ca8e5b` | python-enums | 479 | 32 | 0 | 2 | 156 | 36 |
| PeerTube `1d8adb143207` | literals | 478 | 32 | 0 | 2 | 150 | 36 |
| PeerTube `1d8adb143207` | python-enums | 479 | 32 | 0 | 2 | 149 | 36 |
| OpenMeter `e38935942578` | literals | 482 | 7 | 0 | 0 | 127 | 8 |
| OpenMeter `e38935942578` | python-enums | 483 | 7 | 0 | 0 | 132 | 8 |
| OpenMeter `ec733eac0c7c` | literals | 517 | 7 | 0 | 0 | 127 | 8 |
| OpenMeter `ec733eac0c7c` | python-enums | 518 | 7 | 0 | 0 | 132 | 8 |
| lqepoch `de9197232b2e` | literals | 179 | 2 | 0 | 0 | 21 | 39 |
| lqepoch `de9197232b2e` | python-enums | 180 | 2 | 0 | 0 | 20 | 40 |

A cause is reclassified only where none of the run's changed lines (`-`/`+` lines of the
normalized diff) names what the cause changes. Each cause was matched against its own
identifiers: `BadRequestError`/`ApiError`/`bad_request_error` (Waves error body);
`add_video_channel`, `display_name`, `is_local`, `updated_at`, `owner_account` (PeerTube
read-only fields); `CustomPlanInput` (OpenMeter); the freee tag clients and
`create_business`/`cancel_business`, `create_cost_budget`/the `cost_budgets` client,
`create_delivery`/`create_sale`/`update_sale` and their reordered fields, and
`business:`/`tax_division`/`segment_tag`; the lqepoch descriptions, `Schemas*` names,
property-pointer types and `BAR1M` members. For all 19 rows the count is 0 in every mode
the row was seen in, and no file only one side writes belongs to them. Three files the
causes name still differ, and in each case the changed lines belong to another group:
- freee's `cost_budget_detail.py` changes only `charge_employee` (union-nullable's
  `nullable-sole-allof-ref-property-hoisted`);
- lqepoch's `positive_decimal_string.py` carries the pair's docstring on both sides and
  differs only by alias-versus-subclass lowering (union-nullable's
  `allof-scalar-ref-anyof-pattern-member-subclassed`);
- the Waves clients and PeerTube's other clients change lines the examples,
  multipart-misc and union-nullable rows name.

The classifications in [`causes.tsv`](causes.tsv) that follow from these runs:

- **17 rows `fixed`**:
  - `single-ref-allof-error-body-not-unified` (Waves);
  - `allof-parent-readonly-body-fields-kept` (both PeerTube hashes);
  - `sole-inline-allof-member-description-over-own` (both OpenMeter hashes);
  - for both freee hashes: `allof-required-only-object-member-drops-body`,
    `allof-body-overridden-parent-field-order`,
    `required-allof-ref-to-nullable-component-not-optional` and
    `union-variant-flattened-allof-ignores-member-required-promotion`;
  - for lqepoch: `allof-scalar-ref-annotation-description-source`,
    `remote-component-name-collision-not-prefixed`,
    `remote-property-pointer-parameter-not-named-type` and
    `enum-member-name-digit-token-dot-split`.
- **2 rows `known-fern-matching-bug`**: `allof-object-ref-with-union-ref-body-unresolved`
  for both freee hashes. crozier now matches Fern's omission of a union parent's fields
  from a composed body. Under the user's Fern-defect rule that is a known Fern bug matched
  for now, not an easy fix ([`docs/matching.md`](../matching.md), "Bodies composing a union
  parent").

**Cortexware agent-trace (`fa08d30f1984`), manager ruling a85.** The operations-extensions
continuation selected this document for `nullable-query-array-items`. On 2026-12-01 it
differed from the pair, and its three causes were handed off with no row here. The
certified-tree store held no tree for it, so Fern generated both modes once at the pair,
under the host's generation lock, through `fern-references.py`'s `run_fern`, which
published them into the store (`sp-cortexware-*` in
[`fern-generations.tsv`](fern-generations.tsv)). These are this node's last Fern
generations. The two comparisons at `eb7440e512` differ in two files in each mode:
`reference.md` and `src/fern/opentelemetry/client.py`. The only changed lines are the pair's
`status={}` in the worked span, so one cause remains:
`output:fa08d30f1984/empty-object-example-omitted` (both modes), classified
`awaiting-fix-decision` and owned by `spec-pool-fixes-search-causes`. The other two handed-off
causes (`query-union-member-nullability`, `inherited-example-field-order`) no longer differ.
Every executor of `nullable-query-array-items` that generates differs from the pair, so its
row is set to `residual-awaiting-ruling` under ruling a9 through
[`../byte-match-ledger-decisions.tsv`](../byte-match-ledger-decisions.tsv). The script derives
that state only from a `census.tsv`, and this search keeps a `candidates.tsv` instead.

That leaves 68 rows `awaiting-fix-decision`, all owned by the fix nodes named above.

**Fern generations (manager ruling c78.1).** This search ran 74 Fern generations at the
pair, each a `sp-*` row in [`fern-generations.tsv`](fern-generations.tsv): 48 wrote a tree
into the certified-tree store and 26 were refused (16 Persona versions, three schema
candidates, two BBC iPlayer copies). It reused one stored tree, `f1daeff82cea`, published
on 2026-11-23, and that is not a run. Each row's evidence is what survives of the run.
Its committed log, under the search's `screens/`, `persona/` or `spec-pool-pass/`, gives
the refusal. For a tree, its store entry's `exit-code` gives the exit and its publish
time gives the window's end. Where the driver timed the run (the spdustin controls), that
time is used. Otherwise a window starts at the publish of the same invocation's previous
run, so it is an upper bound that includes lock acquisition. A value no surviving record
holds reads `not retained`. The count is the rows this branch adds against its merge-base
with `main`:

```text
git diff "$(git merge-base HEAD origin/main)" HEAD -- docs/byte-match-ledger-measurements/fern-generations.tsv \
  | grep -c '^+sp-'
```

## Sibling-file comparisons and runtime checks (2026-12-21)

Re-taken on crozier `8495974e86` (v0.0.190, `cargo build --release`), against
the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0. `8495974e86`
carries the generator fixes of `fe95393400`. Where a figure differs from an
earlier section, this one supersedes it. One later commit, `31883965cb`, only
retypes the new departure rule's internals. It changes no generated byte. The
two matching comparisons were re-taken on a build of it and read the same
(147 files and 42 files, 0 differing, 35 and 13 departures).

**Re-taken:**

- the four `not-measured-sibling-missing` rows of
  [`comparisons.tsv`](comparisons.tsv);
- the causes those comparisons found (five rows added to
  [`causes.tsv`](causes.tsv));
- one refusal (a row added to
  [`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv));
- the three Fern generations behind them (rows `sib-*` of
  [`fern-generations.tsv`](fern-generations.tsv));
- all seven `finished_tree` cells of
  [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv);
- Insight's row of the population settlement
  (`docs/openapi-surface/witness-search-combination-populations/settlement.tsv`),
  which the ledger script holds to the comparisons;
- [`docs/byte-match-ledger.tsv`](../byte-match-ledger.tsv), regenerated with
  `python3 tools/surface-census/byte-match-ledger.py`.

**Not re-taken:** every other comparison, and the request-validation sweep with
its records (`golden-request-validation.tsv`, the calls with no verdict). Those
belong to the sibling node `request-validation-verdicts`.

### The sibling files

Each was fetched from the document's own repository with the GitHub contents
API. Only the files the document's relative `$ref`s name were fetched, and
none of them names a further file.

| document | its relative `$ref`s | sibling fetched |
|---|---|---|
| `3a8dc3a8efd7` cloudfoundry/app-autoscaler `openapi/custom-metrics-api.openapi.yaml` | `./shared_definitions.yaml#/schemas/GUID`, `./shared_definitions.yaml#/responses/Error` | `openapi/shared_definitions.yaml` at `311fe6e3b01ffb61380041dded0215dbc192345d`, the document's own commit. The document fetched there hashes to the recorded SHA-256 |
| `7aa3e80e307f` KORTxyz/ogcapi-gpkg `src/openapi.yaml` | none that is read: the only one, `'style.yaml'`, is inside a YAML comment (`# style: allOf: …`) | none. Neither Fern nor crozier reads a commented line, and no `style.yaml` exists at `94b48d9400e77bc6db147a358d176707f6548e1d`, so the stored pair tree was already whole and only the compare was re-taken |
| `9b189eab08ff` imokokok/Insight `public/openapi.yaml` (screened with no commit) | `./rwa-assessment.schema.json` | `public/rwa-assessment.schema.json` at `4ab60a0dea4ccf2549437273cfe1c4f63ec549c2` (2026-11-02T09:34:57Z), git blob `b165d6dfa637` |

**Why that Insight commit.** The screen fetched Insight's document on
2026-11-13. Its git blob, `a8336af006f6`, hashes to the recorded SHA-256
`9b189eab08ff…`. Of the 89 commits that touch `public/openapi.yaml`, that blob
first appears at `cd2ac5bdbcc3` (2026-10-26), and `b63a77b19676` (2026-11-02)
replaces it. So `4ab60a0d`, the parent of `b63a77b19676`, is the commit nearest
the fetch that holds the document's exact bytes. The sibling's blob is the same
at every commit holding the document: it changed at `c8f02ff8f9b5`
(2026-09-20) and next at `e68689930c7e` (2026-12-11). So the sibling matches the
screened document.

### The pair trees

`run_fern` (`tools/fern-goldens/fern-references.py`) generated the
sibling-complete trees one at a time, inside one hold of the host's Fern
generation lock: three generations, all exit 0, each tree's
`.fern/metadata.json` reading `cliVersion` 5.216.0 and `generatorVersion`
5.42.0. Each document sat beside its sibling, so `copy_relative_siblings`
copied it and left nothing unresolved.

The certified-tree store keeps the first entry published for a key. It already
held entries that Fern had generated without those siblings:
`3a8dc3a8efd7/python_enums` and both of `9b189eab08ff`'s modes. In Insight's
case Fern logs an undefined reference and still exits 0. Under manager ruling
a3, each of the three was moved aside before its generation, by a rename inside
the same lock hold, to
`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0.stale-unresolved-siblings/<sha256>/<mode>/`.
The new trees then published in their place.

Insight's pair tree is still the certified pair's empty SDK (35 files in
python-enums, 34 in literals): no resource package and no `types/`. Fern fails
to parse the document at its own dangling `#/components/responses/ValidationError`,
which nine 400 responses name, with the sibling present.

### The comparisons

Each row ran `crozier compare crozier.yml --diff-dir diffs --json report.json`
from a scratch directory outside the checkout, as the 2026-12-10 closeout did.
Each `crozier.yml` named the document (beside its sibling), the row's
`enum-type`, `package-name: fern` and `project-name: default-package-name`, and
had a `reference.command` copying the stored pair tree without `__pycache__`.
The report's `crozier_version` read 0.0.190.

| row | before `fe95393400` | finished tree |
|---|---|---|
| `3a8dc3a8efd7` python-enums | exit 3: 42 files, 5 differing (`reference.md`, `src/fern/__init__.py`, `custom_metrics_api_v1/client.py`, `custom_metrics_api_v1/raw_client.py`, `types/__init__.py`), 2 only in the pair (`types/error_response.py`, `types/guid.py`) | exit 0, `match`: 42 files, 0 differing, 13 departures |
| `7aa3e80e307f` python-enums | exit 3: 147 files, 7 differing (`README.md`, `reference.md`, `src/fern/__init__.py`, `features/client.py`, `types/geospatial_data.py`, `types/geospatial_data_properties_schema.py`, `types/tile_set.py`) | exit 0, `match`: 147 files, 0 differing, 35 departures |
| `9b189eab08ff` literals | exit 3, crozier refuses | exit 3, `crozier-refuses` (`unresolved-reference` at `paths//safety/base-lending-guard/get/responses/400`) |
| `9b189eab08ff` python-enums | exit 3, crozier refuses | exit 3, `crozier-refuses` (the same) |

**Insight's refusal** is the user's `empty-sdk-refused` ruling (2026-11-01):
crozier refuses, in both modes, a document the pair turns into an empty SDK.
The evidence is recorded beside it in
[`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv) (classification
`empty-sdk-refused`). It is the same shape as the `8b6ec3d44cfa` and
`adfa0fdf98e2` rows: an undeclared component response.

### The causes

The five causes of the two `differs` comparisons are in
[`causes.tsv`](causes.tsv). Each is closed by the generator change of
`fe95393400` or by a catalogued departure, and each is held whole against a
Fern measurement under
[`docs/fern-measurements/sibling-comparisons/`](../fern-measurements/sibling-comparisons/)
by `crates/crozier-e2e/tests/e2e/sibling_comparisons.rs`.

| gap | classification | closed by |
|---|---|---|
| `output:3a8dc3a8efd7/sibling-container-pointer-named-type` | `valid-difference-to-fix` | `src/refs.rs`: a pointer into one container of a local sibling file imports its schema under the last segment (`Guid`, `ErrorResponse`) |
| `output:7aa3e80e307f/resources-tag-root-import-slot` | `valid-difference-to-fix` | `src/emit.rs`: a `resources` tag's root re-export takes the pair's slot after `.errors` |
| `output:7aa3e80e307f/annotated-one-member-union-undocumented` | `valid-difference-to-fix` | `src/ir.rs`: an annotation over a one-member union documents nothing in the direct `allOf` form too |
| `output:7aa3e80e307f/annotated-properties-ref-copy-documented` | `valid-difference-to-fix` | `src/ir.rs`: an annotation beside an in-place copy of a whole component documents the field and the copy |
| `output:7aa3e80e307f/nullable-object-variant-example-empty` | `fern-defect` | departure [`nullable-object-variant-example`](../departures/evidence/nullable-object-variant-example.md), under the user's rule: the pair's Markdown example is not Python, and its docstring sends a Point with no coordinates |

**What else the change reaches.** Every compared golden's document was
generated with crozier `f662ece2ab` and with `fe95393400`, and the trees were
compared byte for byte. That covers 1,640 generations: 436 registered goldens
in all 628 registered modes, the `cases.tsv` measurements, the hand-written and
authored probes, and the probes. Only the three new measurement cases written
for these shapes differ. So no existing golden's output moved. The new
departure's rule acts only where a union wrapper holds a nullable object in an
optional `value`. Every golden whose committed tree holds such a wrapper (15
fixtures, `worked-examples/nullable-tagged-members` and the new case) is
compared by 18 e2e tests, and all 18 pass with their committed ledger pins.

### Runtime checks (2026-12-21)

Each row of [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) was
re-taken by the procedure of
[the runtime checks on both trees](#runtime-checks-on-both-trees), on crozier
`8495974e86`'s side only. The pair's side is its committed tree, which this
node did not change. The steps were:

1. Prepare the golden's committed source (`tools/corpus/corpus_sources.py`
   `prepare`).
2. Generate with `crozier generate --no-config --spec <source> --output <tree>
   --package-name fern --project-name default_package_name --enum-type <mode>`.
   All 7 generations exited 0.
3. Run the row's stated check from the tree with `src` on `PYTHONPATH`, under
   the checkout's venv (Python 3.14.7, pydantic 2.14.0).

Petstore's check sent its worked call to a Prism 5.14.2 mock of the source with
its security removed (one change, `prepare_mock_document`'s `stripped`). No
command guard refused any step.

Observed, verbatim:

| gap | golden (mode) | crozier `8495974e86` |
|---|---|---|
| `output:168b8aaa6948/client-package-shadows-client-module` | rapidata-identity (python-enums) | exit 0: passes: `from fern import FernApi` imports FernApi |
| `output:c44f6890e394/circular-import-profit-and-loss-records` | apideck.com-accounting (python-enums) | exit 0: passes: `from fern.types import ProfitAndLossRecords` imports Union |
| `output:895f35189bd7/circular-import-map-typing-result` | nussknacker (literals) | exit 0: passes: `from fern.types import MapTypingResult` imports `typing.Dict[str, typing.Annotated[… TypingResult_Unknown, FieldInfo(… discriminator='type')]]` |
| `output:57c5f7cf776d/typeadapter-not-fully-defined-documents` | cradl (python-enums) | exit 0: passes: `parse_obj_as(Documents, {"documents": []})` returns Documents `consent_id=None documents=[] next_token=None dataset_id=None sort_by=None order=None` |
| `output:b31aecaefae2/model-not-fully-defined-query-request` | helixdb-http-api (python-enums) | exit 0: passes: reaches field validation (1 field error); QueryRequest_Read fully defined: True |
| `output:754c42c97b30/enum-member-collision-created-at` | npq-registration (python-enums) | exit 0: passes: `import fern.types` imports, and all 77 names of its `__all__` resolve |
| `example-value:e1a2480ffa44/pet-example-omits-required-photo-urls` | swagger-petstore (python-enums) | exit 0: passes: the add_pet worked example sends its request and returns a Pet |

### Ledger before and after (2026-12-21)

| state | before | after |
|---|---|---|
| `fixed` | 629 | 633 |
| `departure` | 49 | 50 |
| `witness` | 638 | 638 |
| `no-change-owed` | 97 | 97 |
| `exhausted` | 142 | 142 |
| `stale` | 43 | 43 |
| `residual-ruled` | 65 | 66 |
| `residual-awaiting-ruling` | 58 | 55 |

The ledger now holds 1,724 rows, up from 1,721. The three
`not-measured-sibling-file-missing` rows are gone, because no comparison reads
`not-measured-sibling-missing` any more. Six rows take their place:

- `3a8dc3a8efd7`'s cause, `fixed`;
- four of `7aa3e80e307f`'s causes, three `fixed` and one `departure`;
- `output:9b189eab08ff/crozier-refuses-unresolved-reference`, `residual-ruled`
  under `empty-sdk-refused`.

No other row changed state. The seven runtime rows stay `fixed`, each now
citing this tree's result.

### Re-taken after merging main (2026-12-22)

Main at `83cee9c049` was merged into this node's branch. It brought generator
changes: the spec-pool allOf merging fixes (#1160) and the naming and
remote-reference fixes (#1162). So this node's finished generator is no longer
`8495974e86`'s. Everything the 2026-12-21 closeout measured with crozier was
re-taken on crozier `6e74e39eed` (v0.0.192, `cargo build --release`), the
merge plus a suite-case re-pin that changes no source. The 2026-12-21 Fern
generations were not repeated. Their stored pair trees still hold the certified
pair's output (`.fern/metadata.json`: `cliVersion` 5.216.0, `generatorVersion`
5.42.0; `exit-code` 0).

**Re-taken at `6e74e39eed`:**

- the four former `not-measured-sibling-missing` rows of
  [`comparisons.tsv`](comparisons.tsv). Each document was fetched again at its
  recorded commit and hashes to its recorded SHA-256. Insight's two files are
  git blobs `a8336af006f6` and `b165d6dfa637`, as recorded. The compares ran
  the way the 2026-12-21 compares ran:

  | row | exit | outcome |
  |---|---|---|
  | `3a8dc3a8efd7` python-enums | 0 | `match`: 42 files, 0 differing, 13 departures |
  | `7aa3e80e307f` python-enums | 0 | `match`: 147 files, 0 differing, 35 departures |
  | `9b189eab08ff` literals | 3 | `crozier-refuses` (`unresolved-reference` at `paths//safety/base-lending-guard/get/responses/400`) |
  | `9b189eab08ff` python-enums | 3 | `crozier-refuses` (the same) |

  No outcome changed, so [`causes.tsv`](causes.tsv) and
  [`crozier-refusal-causes.tsv`](crozier-refusal-causes.tsv) needed no new
  row;
- all seven `finished_tree` cells of
  [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv), by the
  procedure of [Runtime checks (2026-12-21)](#runtime-checks-2026-12-21):
  Python 3.14.7 and pydantic 2.14.0. All 7 generations exited 0, and every
  check exited 0 and passed. The six import and parse checks read the same as on
  2026-12-21. Petstore's worked call, run from crozier's `reference.md`, passed
  a Prism 5.14.2 mock's request validation and got a 200. No command guard
  refused any step;
- [`docs/byte-match-ledger.tsv`](../byte-match-ledger.tsv), regenerated with
  `python3 tools/surface-census/byte-match-ledger.py`. No row whose id ends
  `not-measured-sibling-file-missing` remains.

## Unreachable candidates and the shape search (2026-12-24)

Six combination keys stayed `search-incomplete` because more than 5% of their candidates
answered HTTP 404. Which of those were verified gone, what the search for new candidates
asked, and each key's verdict are in the population record
([unreachable candidates and the shape search](../openapi-surface/witness-search-combination-populations/README.md#unreachable-candidates-and-the-shape-search)).
The new candidates that declare a key's whole trigger under an admissible licence were
generated with the certified pair in both enum modes, one run at a time under the host's
generation lock ([`fern-generations.tsv`](fern-generations.tsv)), and compared with crozier
at `4301700a14` ([`comparisons.tsv`](comparisons.tsv)):

| Document | Key | Outcome |
|---|---|---|
| `Comfy-Org/docs` `ed10abea862c` | `combo-anyof-beside-properties` | byte-matches in both modes; registered as corpus row 7310 `comfy-org-kling-lip-sync` |
| `Roblox/creator-docs` `c2f4ca712127` | `combo-nullable-allof-parent-own-property` | differed in five files in both modes; byte-matches at `4301700a14`; registered as corpus row 7311 `roblox-toolbox-service` |
| `konfig-dev/konfig` `60b59b31da8c` | `combo-anyof-beside-properties` | both refuse it (`discriminant-value-unsuitable`), in default and `--fern-strict` mode |
| `langgenius/dify-docs` `d5004b348600`, `1740625524b8`, `41d4d6a0da83` | `combo-anyof-beside-properties` | both refuse each (`enum-value-unnameable`), in default and `--fern-strict` mode |
| `caido/doc-developer` `783d757f382d` | `combo-success-oneof-nullable` | both refuse it (`type-not-defined`), in default and `--fern-strict` mode |

The Roblox, Dify and Caido documents were first screened `rejected-licence`: the licence reading
knew CC-BY by its name and not by its standard legal text, which opens `Attribution 4.0
International`. `witness_screen.py` now recognises that text, and still refuses its NonCommercial
sibling. Of every candidate rejected for its repository's licence file, in any key, Caido's was the
only other the correction admits.

Roblox's difference has one cause,
`output:c2f4ca712127/nullable-inline-union-error-body-not-optional` in
[`causes.tsv`](causes.tsv): an error body that is an inline `oneOf` marked `nullable: true`
makes the exception's body optional at the pair, and crozier read no `nullable` there. It is
fixed in `error_body_type` (`src/ir.rs`), and
`a_nullable_inline_union_error_body_is_optional_in_both_enum_modes` drives it over an
authored document. The pair was measured on `oneOf`; crozier applies the same rule to an
`anyOf` body, which no screened document writes.

### Re-compared at the merged head (2026-12-25)

After `main` at `d1435e1093` (every spec-pool fix) was merged in `93a8b5ed00`, each document
above, and the two the earlier search had left pending for these keys, was run again with a
release build of that commit (0.0.200) against the same stored pair trees. No Fern ran.

| Document | Mode | `crozier compare` exit | Compared | Differing | One-sided | Departures |
|---|---|---:|---:|---:|---:|---:|
| `Comfy-Org/docs` `ed10abea862c` | python-enums | 0 | 51 | 0 | 0 | 13 |
| `Comfy-Org/docs` `ed10abea862c` | literals | 0 | 50 | 0 | 0 | 14 |
| `Roblox/creator-docs` `c2f4ca712127` | python-enums | 0 | 107 | 0 | 0 | 14 |
| `Roblox/creator-docs` `c2f4ca712127` | literals | 0 | 106 | 0 | 0 | 15 |

The seven the pair refuses (`konfig` `60b59b31da8c`, Dify's three, Caido `783d757f382d`,
`zaghaghi/openapi-tui` `353c161d005f` and `box/box-openapi` `0f8794edec1c`) are refused by
crozier in both modes, default and `--fern-strict`, for the class each row already records. No
outcome changed, so the one cause stays `fixed` and no new cause was found.

### Measured execution of the two witnesses

`just census-repin` ran each witness's golden test alone, instrumented, at `700d4fdc24`:

- **`comfy-org-kling-lip-sync`** executes both features at one schema.
  `Builder::add_union_sibling_property_types` returns before its loop unless a schema writes a
  union beside a non-empty `properties`; the golden runs 63 of its 75 regions, the loop over the
  sibling properties included, and `KlingLipSyncInputObject` is the only schema of the document
  with a `oneOf` or `anyOf`. It does **not** reach the exclusive arm the region row names
  (`Builder::discriminated_union`, `if !schema.properties.is_empty()`): its six members repeat
  their `mode` tags (`text2video` twice, `audio2video` four times), so the pair and crozier both
  write a plain union. The region row therefore stays `gap` with that arm unreached. Removing the
  sibling `properties` leaves the generated SDK unchanged; removing the `anyOf` changes the model.
- **`roblox-toolbox-service`** executes every feature over its `allOf` children of nullable
  parents. `Doc::nullable_parent` (`src/document_refusals/examples.rs`), which resolves an `allOf`
  `$ref` and reads the parent's `nullable`, runs all 16 of its regions, reached from
  `Doc::nullable_parent_example`, which asks it only of a child that adds properties (50 of 56).
  The restated property itself goes through `merge_restated_parent_properties` (33 of 156) and
  `shared_parent_property` (18 of 86), and the child through `Builder::add_object` (546 of 901).
  No generator arm joins the features — removing any one of them changes the output only as it does
  alone — so its region row stays `gap`, as row 7309's does.

Both goldens were post-processed from the stored pair trees with the steps
`generate-fern-fixture.sh` applies, so no document was generated twice; the same steps over
row 7309's stored tree reproduce its committed golden byte for byte.

## Closeout of the spec-pool fixes (2026-12-27)

Every fix of the spec-pool run is merged. This closeout registers the goldens those fixes
left to it, re-takes the comparisons and the runtime checks, and brings every record to what
they show. **No row is awaiting a fix decision any more, and no known difference from the
pair is left without a fix, a catalogued departure or a matched-known-bug record.** Where a
figure differs from an earlier section, this one supersedes it. No Fern ran.

crozier is `6e50678773` (0.0.201, `cargo build --release --locked -p crozier`): `main` at
`680538e8fa` merged into this branch, plus one generator fix found here, `8126c78365`
([below](#the-regression-this-re-measure-found)).

**Not re-taken:** the request-validation sweep and its records.
[`registered-unmatched.tsv`](registered-unmatched.tsv) is unchanged: it is the historical
record.

### Goldens registered (2026-12-27)

Both were built from the certified trees with the steps `generate-fern-fixture.sh` applies
after Fern, and both byte-match in both enum modes with `unmatched: &[]`.

| corpus row | golden | document | why |
|---|---|---|---|
| 7312 | `omnitrust-authority-v2` | `OmniTrustILM/go-sdk` `144ccbe10cca` (Apache-2.0) | the inheritance spelling of `self-aliased-variant-value` (manager rulings A and a58) |
| 7313 | `mcuapi` | `AugustoMarcelo/mcuapi` `57bc04923378` (MIT) | the witness of the `allof` arm `prop_type_ref` (manager ruling a126) |

### Comparisons (2026-12-27)

All 411 rows of [`comparisons.tsv`](comparisons.tsv) were re-taken: `crozier compare` for the
371 with a stored pair tree, each from its own scratch directory with the corpus naming and a
`reference.command` copying the stored tree; `crozier generate`, in default and
`--fern-strict` mode, for the 40 the pair refuses. Each document was checked against its
recorded SHA-256, and each stored tree's `.fern/metadata.json` read 5.216.0 / 5.42.0.

| outcome | before | after |
|---|---:|---:|
| `match` | 321 | 359 |
| `differs` | 38 | 0 |
| `crozier-refuses` | 12 | 12 |
| `fern-refuses` | 40 | 40 |

- **`match`**: 0 files differ and none is one-sided, apart from the catalogued departures each
  row counts.
- **`crozier-refuses`** (six documents, both modes) keep the user's `empty-sdk-refused` ruling
  of 2026-11-01: `4ca23f50f2e3` (`unparseable-document`), and `56bfc05b8704`, `83370e017e97`,
  `8b6ec3d44cfa`, `9b189eab08ff` and `adfa0fdf98e2` (`unresolved-reference`). `9b189eab08ff` is
  also the one sibling-file document that does not match.
- **`fern-refuses`**: 14 documents (28 rows) read `both-refuse:<class>` (manager ruling a10),
  and crozier still refuses each for that class in both strictness modes. Of the six documents
  (12 rows) of manager ruling a19, crozier now refuses five in both strictness modes, and
  generates `ef93a2b8eeaa` through the departure `colliding-component-own-class`.
- **The one control-derived cause**, `path-param-ref-schema-example-dropped-without-pattern`,
  has no row, because its document is a derived control (`61fc2aaff7e8`, manager ruling a34).
  Compared with its stored pair trees at the same crozier, it matches in both modes: 217 files
  under `python-enums` and 216 under `literals`, none differing.

### The regression this re-measure found

The first re-take, on `main` at `29d8cdd0b8`, found one document that used to match and no
longer did: `wibus-wee/cradle-app`'s OpenAI simulator (`f6ee743e78f9`) differed in
`reference.md` in both modes, where crozier passed `model="gpt-5.1"` and the pair `model=None`.
#1159 (`5901aed4a6`) brought it in: a `$ref`'d union was worked by a member's example even
where the union admits `null`. `8126c78365` fixes it (`first_referenced_member_example`,
`src/ir.rs`), and `spec_pool_examples::a_nullable_union_is_not_worked_by_its_member_s_example`
holds it. The cause is
`example-value:f6ee743e78f9/nullable-union-member-example-used`. Every row was then taken
again on the fixed generator, and those are the figures above (manager ruling a128).

### Causes (2026-12-27)

Each of the 298 rows of [`causes.tsv`](causes.tsv) now carries a classification, and the ledger
script refuses one its comparison contradicts. A cause whose document matches must read
`catalogued-departure` where a departure's evidence names it, and `fixed` where none does; a
matched known Fern bug keeps its own label.

| classification before | after | rows |
|---|---|---:|
| none given | `fixed` | 145 |
| none given | `catalogued-departure` | 13 |
| `awaiting-fix-decision` | `fixed` | 55 |
| `awaiting-fix-decision` | `catalogued-departure` | 8 |
| `awaiting-fix-decision` | `known-fern-matching-bug` | 5 |
| `valid-difference-to-fix` | `fixed` | 19 |
| `fern-defect` | `catalogued-departure` | 10 |
| `fixed` | `catalogued-departure` | 1 |
| unchanged (`fixed` 39, `known-fern-matching-bug` 2) | the same | 41 |
| new (the regression above) | `fixed` | 1 |

That is 259 `fixed`, 32 `catalogued-departure` and 7 `known-fern-matching-bug`. The seven are
known Fern bugs crozier matches under the user's Fern-defect rule, each explained in
[`docs/matching.md`](../matching.md): `allof-object-ref-with-union-ref-body-unresolved` (both
freee documents), `multipart-allof-ref-parent-body-fields-dropped` (both PeerTube documents),
`oneof-branch-allof-ref-parent-properties-not-merged` (hearthchain),
`own-property-overridden-by-allof-oneof-branch-merge` (lqepoch) and
`query-array-items-ref-to-parameter-object` (Waves).

### Feature rows settled (2026-12-27)

Six feature rows waited on the same fixes (manager ruling a9). Rulings a126 to a130 settle them:

| row | state | what settles it |
|---|---|---|
| `allof@prop_type_ref` | `witness` | corpus row 7313 `mcuapi`. The census repin reads the arm as reached by it, so the hand-written fixture `kiln-variant-trigger` is [superseded](../fern-measurements/superseded-fixtures/README.md) |
| `undiscriminated-ref-oneof-sibling-properties-dropped` | `witness` | corpus row 5515, already registered. Removing the `oneOf` from its `Pet` moves `types/pet.py` in both modes |
| `schema-name-builtin-complex` | `witness` | corpus row 4016, already registered. Renaming its `complex` component moves `types/complex_.py` and three more files in both modes |
| `nullable-query-array-items` | `departure` | `nullable-items-docs`. Two registered goldens declare the shape, and the ledger pins the departure's lines in each mode: 33 for corpus row 5600 (Unicourt) and 8 for row 5624 (Workera Langfuse). crozier's signatures drop the items' nullability as the pair's do, and those `reference.md` lines are the only effect: removing `nullable` from Unicourt's 33 sites moves no file crozier writes |
| `remote-document-local-pointer-resolved-against-root` | `exhausted` | see below |
| `remote-ref-at-use-site-inlined` | `exhausted` | see below |

**The two remote-document rows** (manager ruling a129). Their search settled every candidate
([record](../openapi-surface/witness-search-fixture-only-schemas-continuation/README.md#closeout-2026-12-27)),
and one document executes them: `lqepoch/market-data-platform` (`de9197232b2e`). It matches the
pair in both modes over its commit-pinned URLs, but it cannot be a registered golden. A golden
is replayed offline, `corpus_sources.py prepare` rewrites each pinned URL to a committed local
copy, and crozier then takes its sibling-file path, which is not these features. Both keep
durable tests that fetch over loopback HTTP:

- `remote_model_components_match_the_certified_fern_tree` compares both modes of the
  `library-records` documents against the pair's committed trees: a remote document's local
  pointer resolves in that document, and a response that references it keeps its name;
- `spec_pool_naming_remote::a_fetched_component_the_root_also_declares_is_prefixed_with_its_pointer_segment`
  holds `de9197232b2e`'s shape, where the fetched document and the root declare the same names.

### Runtime checks (2026-12-27)

All seven rows of [`golden-runtime-failures.tsv`](golden-runtime-failures.tsv) were re-taken by
the procedure of [the runtime checks on both trees](#runtime-checks-on-both-trees), on Python
3.14.7 and pydantic 2.14.0, with a Prism 5.14.2 mock for the petstore call. All seven
generations exited 0. Every check passes on crozier's tree and fails on the pair's committed
tree. Observed:

| gap | golden (mode) | crozier `6e50678773` | committed pair tree |
|---|---|---|---|
| `output:168b8aaa6948/client-package-shadows-client-module` | rapidata-identity (python-enums) | exit 0: `from fern import FernApi` imports | exit 1: `ImportError: cannot import name 'FernApi' from 'fern'` |
| `output:c44f6890e394/circular-import-profit-and-loss-records` | apideck.com-accounting (python-enums) | exit 0: `from fern.types import ProfitAndLossRecords` imports | exit 1: `ImportError`, a circular import |
| `output:895f35189bd7/circular-import-map-typing-result` | nussknacker (literals) | exit 0: `from fern.types import MapTypingResult` imports | exit 1: `ImportError`, a circular import |
| `output:57c5f7cf776d/typeadapter-not-fully-defined-documents` | cradl (python-enums) | exit 0: `parse_obj_as(Documents, {"documents": []})` returns a `Documents` | exit 1: `PydanticUserError`, class not fully defined |
| `output:b31aecaefae2/model-not-fully-defined-query-request` | helixdb-http-api (python-enums) | exit 0: reaches field validation (1 field error), and `QueryRequest_Read` is fully defined | exit 1: `PydanticUserError`, class not fully defined |
| `output:754c42c97b30/enum-member-collision-created-at` | npq-registration (python-enums) | exit 0: `import fern.types` imports, and all 77 names of its `__all__` resolve | exit 1: `TypeError: 'CREATED_AT' already defined as 'created_at'` |
| `example-value:e1a2480ffa44/pet-example-omits-required-photo-urls` | swagger-petstore (python-enums) | exit 0: the add_pet worked example sends its request and returns a `Pet` | exit 1: `TypeError: Pet.__init__() missing 1 required keyword-only argument: 'photo_urls'` |

### Ledger before and after (2026-12-27)

| state | before | after |
|---|---:|---:|
| `fixed` | 651 | 707 |
| `departure` | 51 | 60 |
| `witness` | 645 | 648 |
| `no-change-owed` | 97 | 97 |
| `exhausted` | 166 | 168 |
| `stale` | 43 | 43 |
| `residual-ruled` | 68 | 89 |
| `residual-awaiting-ruling` | 90 | 0 |

The ledger holds 1,812 rows, up from 1,811. The one new row is the regression's cause, `fixed`.

No row awaits a ruling any more. The last 16 are searches, not differences, and are now
`residual-ruled` (manager ruling a132):

- **15 `…@unsettled-candidates` rows** count pending candidates never generated at the pair:
  3,306 distinct documents, 3,584 across the 15 keys. The user decided "don't rerun fern on
  everything, we'll save that for the version upgrade after we close all gaps at current
  version", so their Fern runs wait for that upgrade. They are untested, not known mismatches.
  Ruling a17's older figure of about 1,576 documents predates the re-downloaded pool.
- **`combo-tag-only-operation-id`** has seven pending candidates. Six are refused by Fern and
  crozier alike, and the seventh, `4ca23f50f2e3`, is refused by crozier under the user's
  `empty-sdk-refused` ruling. No generator gap is left, and the combination stays unproven: it
  has no witness. The generator rules a key this way only where nothing else keeps it open
  (manager ruling a133).

## Request bodies sent (2026-12-29)

The downloaded-spec screen of 2026-12-28 ran Fern once per mode on each accepted spec and
attributed each difference to a cause. This closes the 17 causes in which a method did not
take or send a declared request body as Fern does, and two more they had hidden
(`mapped-base-body-drops-client`, manager ruling a3, and `mapped-base-wrapper-import-order`,
ruling a4). No Fern ran on a downloaded spec: each of the 17 specs was compared with its
stored tree, in each mode that has one, by the steps `just recorded-comparisons` takes.

Six match and are goldens, corpus rows 7445 to 7450, and `7e9b9ca9` and `64cea23f` match as
well. Nine keep differences whose causes other tasks of the run own; each row of
[`comparisons.tsv`](comparisons.tsv) that `differs` names them and the task. crozier first
refused two of the 17, `d4c7707c`, whose `content` map holds a scalar entry, and `64cea23f`,
a JSON document that opens with a byte order mark; their rows were taken again once
`accept-refused-specs` removed both refusals.

Eighteen of the nineteen causes are `fixed`. `multipart-mixed-body-and-response` is a known
Fern bug crozier matches: the form it sends is empty
([`docs/matching.md`](../matching.md)).

The departure `nullable-path-parameter-required` is retired (manager ruling a2): the pair
types a path parameter whose own schema admits null as `Optional`, and crozier now does too.
It explained nine lines of the corax document (`420b57f808e9`) in each mode, so those two
rows' `departures_applied` falls by nine, 200 to 191 under `literals` and 199 to 190 under
`python-enums`; no other departure's count moved there, and both rows still match.

## Names, imports and docstrings of the downloaded specs (2026-12-29)

29 of the downloaded specs that Fern accepts showed one of 26 causes in the names of
methods, modules and types, in imports and forward references, or in docstrings and XML
test code. crozier follows the pair on all 26; none needed a departure. Each has a `fixed`
row in [`causes.tsv`](causes.tsv) for every spec showing it, naming the function that holds
the rule and the golden or test that holds the fix.

[`comparisons.tsv`](comparisons.tsv) holds the 57 comparisons (`screens` reads
`spec-pool-catalog`): both enum modes of each spec, and `python-enums` alone for
`d4c7707cabc0`, whose only stored tree that is. No Fern ran for them. The `d4c7707cabc0`
row is shared with [the request bodies](#request-bodies-sent-2026-12-29).

| outcome | rows | specs |
|---|---:|---:|
| `match` | 26 | 13 |
| `differs` | 31 | 16 |

- **`differs`**: no remaining difference comes from one of the 26 causes. `detail` names the
  causes that do remain and the task of the same plan that owns each.
- **Four specs crozier first refused**: `d4c7707cabc0`, `df255fe0279b`, `5180900048ee` and
  `e5649051f012` were recorded `crozier-refuses` until `accept-refused-specs` removed the
  refusals, and their rows were taken again then (manager ruling a7). 8, 10, 5 and 3 files
  differed, as many as when each was compared through a copy edited past its refusal; the
  request-body fixes have since taken `d4c7707cabc0` to 7.
- **`pair_tree`** reads `spec-pool archive (fern-trees-2026-12-28)` for two specs, whose
  trees are in `~/.cache/crozier/spec-pool/fern-trees-2026-12-28/`. `just
  recorded-comparisons` does not cover those rows: `8cdea0ebfb25` and `e5649051f012` name
  files above their own directory, which its scratch layout cannot place.

**A known Fern bug found while measuring the names.** A definition of a sibling file whose
prefixed name a root component already has replaces that component, whose own fields are lost.
No downloaded spec shows it; the small document `plans/replaced.yml` does, and crozier matches
it (`sibling-file-definition-replaces-root-component`).

**The golden not registered.** `naftiko/sandboxes` (`90b6059c0f63`) was to be a golden, but its
publisher withdrew the repository after it was fetched, so its grant can no longer be checked
(manager ruling a6). It was chosen for two pairs of features, `schema.enum:letter-run-member`
with `schema.example` and with `schema.example=string`, which its enum value `N_A` seemed to
hold. The repaired rule reads no letter run in `N_A`, and the census follows it, so the spec
holds neither pair. Of the downloaded specs only `a10e693ef8b3` does, which crozier refuses
(`example-type-mismatch`), so no golden can hold them. Corpus row 7590 stays unused.

## Tagged unions of the downloaded specs (2026-12-29)

21 of the downloaded specs that Fern accepts showed one of 18 causes in their tagged
unions: which members a union has, which fields each inherits, and which property tells
them apart. crozier follows the pair on 17. Each has a row in [`causes.tsv`](causes.tsv)
for every spec showing it, naming the function that holds the rule and the golden or test
that holds the fix.

[`comparisons.tsv`](comparisons.tsv) holds the 42 comparisons (`screens` reads
`spec-pool-catalog`, and `spec-pool` for `7e9b9ca95d8f` and `c5c97a55b982`), both enum modes
of each spec. No Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 22 | 11 |
| `differs` | 20 | 10 |

They were re-taken once `request-bodies-sent` and `accept-refused-specs` had landed on the
same tree: `7e9b9ca95d8f` and `606b061fc2bc` match since the first, `df6c6f510199` and
`e75ccb5595a3`, which crozier had refused, since the second.

- **`differs`**: no remaining difference comes from one of the 18 causes. `detail` names the
  causes that do remain and the task of the same plan that owns each.
- **`pair_tree`** reads `spec-pool archive (fern-trees-2026-12-28)` for `8cdea0ebfb25` alone,
  as in the [section above](#names-imports-and-docstrings-of-the-downloaded-specs-2026-12-29).

**Two known Fern bugs, matched** (`residual-ruled`, user ruling u1).
`union-allof-members-alike-by-own-properties` drops a union member that differs from another
only in the parent it extends, and with it that parent's fields.
`webhook-payload-ref-is-no-standalone-use` strips the tag from a model a webhook sends as its
whole payload, so a receiver cannot read the tag.

**The cause crozier departs from.** `inheritance-union-self-aliased-variant` is the defect
[`self-aliased-variant-value`](../departures/evidence/self-aliased-variant-value.md) already
corrects, on a subtype that adds a description (manager ruling a13). `3e1fa612fe81` still
differs: the rule does not explain the pair's one-line `update_forward_refs` call yet
(`comparison-rules`), nor the worked example built from the variant (`example-calls`).

**A base's null-only tag.** Fern strips the tag from a base only variants extend whatever it
declares, a null-only enum included: the certified pair generated the document of
`document_refusals::tests::variant_discriminants_are_the_inline_tags_the_model_strips`
(SHA-256 `a9102788018d0215df30b16755724f49eb29dcbe83f5c79d467f65a884427937`, `python-enums`) with no `kind` on `Base`, where crozier had
refused it as `generator-lint-failure`.

**Registered goldens.** `0afb563ce365`, `5c8ae19740fd`, `606b061fc2bc`, `af510721179c` and
`ea0843a3f46e` are corpus rows 7505 to 7509.

## Worked example calls of the downloaded specs (2026-12-30)

25 of the downloaded specs that Fern accepts showed one of 23 causes in the worked calls of
docstrings, `README.md` and `reference.md`. crozier follows the pair on the worked call of each but
one: `form-required-nullable-none` extends the departure
[`docstring-required-nullable-none`](../departures/evidence/docstring-required-nullable-none.md)
to form bodies. Each has a row in [`causes.tsv`](causes.tsv) for every spec showing it, naming
the function that holds the rule and the golden or test that holds the fix. Two of the causes
belong to other tasks, which left their worked call to this one:
`multipart-mixed-body-and-response` and `inheritance-union-self-aliased-variant`.

[`comparisons.tsv`](comparisons.tsv) holds the 52 comparisons of these specs and `5180900048ee`, both
enum modes of each, re-taken once the tasks before this one had landed on the same tree. No Fern
ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 26 | 13 |
| `differs` | 26 | 13 |

- **`differs`**: no remaining difference comes from one of the 23 causes. `detail` names the
  causes that do remain and the task of the same plan that owns each.
- **`e5477342e0d2`** was refused when these causes closed, because two arguments of one method took one
  name (`form-field-query-name-collision`). [That cause is closed](#call-details-of-the-downloaded-specs-2026-12-30),
  so crozier generates from it and its rows are ordinary comparisons.
- **`5180900048ee`** was listed for `required-nullable-enum-example-none` by the search that grouped the
  differences, but it has no required nullable property and its stored trees pass no `None`. It has no
  row for that cause.

**A known Fern bug matched.** The pair types a numeric `const` that declares no `type` as `str`
(`bfe837d92b21`: `version: {const: 1}`), so no call its signature admits satisfies the schema. crozier
matches the type and now the call, `version="version"`, and the ledger row reads `residual-ruled`
(user ruling u1).

**One Fern run (2026-12-30).** The pair was run once, in `python-enums`, on a small document of these
shapes and their neighbours; the ones it settled are in `tests/support/spec_pool_example_calls/calls.yml`.
It showed that a multipart upload answering text or a file has no worked call whatever its parts: an
array of integers, declaring `application/octet-stream`, `image/png` or nothing; a string; or a lone
title. It also showed three neighbours of the causes, which crozier now follows: the fallback passes
`None` for a required nullable field of a union's variant in `reference.md` (in the docstring the pair
leaves it out, and crozier passes it by the same departure); an optional header beside a required object
query parameter is left out though it declares an example; and so is an optional array whose integer
item declares a string.

**A second (2026-12-30)**, on three `multipart/mixed` batches whose schema is a string, settled why
`fbb9c3dc4e8a` has no worked call: its answer streams. Answering JSON or nothing, the pair works the
call, though the request example is the batch's text.

**Four more (2026-12-30)** settled why `e75ccb5595a3`, a multipart upload answering `image/png`, has a
worked call where the other uploads answering a file or text have none: its operation declares
`x-codeSamples`. Of 79 operations in the first three, none of which declares samples, the pair works
no call; they vary the declared errors and their bodies, the request and response examples, the
document's authentication, and the media types beside the answer's. In the fourth, an upload with
samples is worked and its twin without them is not, for a form that names its parts, one that is a
union and a `multipart/mixed` string, answering a file or text, with or without a declared error, under
`x-codeSamples` or `x-code-samples`.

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
- **Who judges.** Prism judges each request it answered. A request it left
  unanswered (it died, or its reply was no HTTP response), or every request of
  a golden whose mock could not be served, is judged from the recorded request
  by the offline full-schema validator `tests/support/worked_calls_validate.py`
  against the committed source. `judged_by` names the judge (`prism`,
  `offline-full-schema`, or `none` for an error outcome). After a request left
  unanswered the sweep restarts the mock for the calls after it; `run.json`
  counts each golden's `mock_starts` and gives its `mock_failure`. A call that
  sends no request, or one the validator cannot read the schema of, stays a
  `harness-error` whose `error` says why.
- **What it writes.** `calls.jsonl`; `summary.tsv`, the counts of those records
  per golden and mode with a `total` row; `rejections.tsv`, the rejected calls
  per golden and operation in `golden-request-validation.tsv`'s columns, where
  `calls` and `finished_rejected` are counts of those records and the
  attribution columns read `-`; and `run.json`, with the Prism version and each
  source document's SHA-256. Two runs over the same goldens write the same
  `calls.jsonl`.

Rows of `golden-request-validation.tsv` are still attributed by reading the
document; the sweep supplies their counts. The sections dated before
2026-12-10 were taken with an earlier uncommitted harness; the two closeouts since
used this command, the latest with the
[per-call re-drive it describes](#provenance-of-the-sweep-2026-12-20), which
the command itself has done since contract version 3.
`--mock-start-seconds` raises the bound on one Prism
start (default 400; ere-ps-app needed 1,800), and `--jobs` sweeps several
goldens at once.

## Unions in parameters, errors and events (2026-12-29)

The downloaded-spec screen of 2026-12-28 attributed 18 causes to the unions, enums and
annotated references of query parameters, error bodies, response items and event streams.
crozier follows the pair on all 18. Each of the 19 rows of [`causes.tsv`](causes.tsv) (one
cause shows in two specs) names the function that holds the rule and the golden or test
that holds the fix. `string-union-with-binary-member-is-bytes` is a known Fern bug, matched
for now; the other 17 are `fixed`.

[`comparisons.tsv`](comparisons.tsv) holds the 35 comparisons of the 18 specs (`screens`
reads `spec-pool-catalog`): both enum modes, and `python-enums` alone for `a703a4803c71`,
whose only stored tree that is. No Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 16 | 7 in both modes, and `9cadf958d4d8` and `a703a4803c71` in `python-enums` |
| `differs` | 19 | 9 in both modes, and `9cadf958d4d8` in `literals` |

No remaining difference comes from one of the 18 causes: `detail` names each cause left and
the task that owns it. Six of the specs matching in both modes are goldens, corpus rows 7525
to 7530; the seventh, `685e06b8a994`, is another version of the Dub API of row 7530.

## Typed request bodies of the downloaded specs (2026-12-30)

The downloaded-spec screen of 2026-12-28 attributed 17 causes to the types, arguments and
worked examples of request bodies. crozier follows the pair on all 17. Each row of
[`causes.tsv`](causes.tsv) names the function that holds the rule and the test or golden
that holds it. `inline-body-allof-ref-union-lends-branches` is a known Fern bug, matched for
now ([`docs/matching.md`](../matching.md)); the other 16 are `fixed`, and
`inheritance-union-component-body` already was, by `request-bodies-sent` (#1235).

[`comparisons.tsv`](comparisons.tsv) holds the 41 comparisons of the 21 specs that show one
of them: both enum modes, and `python-enums` alone for `d4c7707cabc0`, whose only stored tree
that is. Each was compared with its stored tree; no Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 29 | 14 in both modes, and `d4c7707cabc0` in `python-enums` |
| `differs` | 12 | 6 in both modes |

No remaining difference comes from one of the 17 causes: `detail` names each cause left and
the task that owns it. Five of the matching specs are goldens, corpus rows 7465 to 7469. A
sixth, `7d563b9a8294`, is not one: its only grant limits what a copy may be used for,
which [`docs/corpus-licensing.md`](../corpus-licensing.md) refuses, so only its hash, its
source and its two results are recorded here.

## Example values of the downloaded specs (2026-12-30)

20 of the downloaded specs that Fern accepts showed one of 17 causes in how a declared example
becomes a Python value: a number given for a string, an empty list or map, a union, a nested
model, or an untyped value. crozier follows the pair on all 17, and none is a Fern bug or a
departure. Each has a row in [`causes.tsv`](causes.tsv) for every spec showing it, naming the
function that holds the rule and the test or golden that holds the fix.

[`comparisons.tsv`](comparisons.tsv) holds the 40 comparisons of these specs, both enum modes of
each. No Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 20 | 10 |
| `differs` | 20 | 10 |

No remaining difference comes from one of the 17 causes: `detail` names each cause left and the task
of the same plan that owns it. Five of the matching specs are goldens, corpus rows 7565 to 7569.

Two causes sit under a difference another task owns, so the spec's own comparison cannot show the
repair yet. Each was shown on a copy of the document rewritten to avoid the other cause:

- **`list-example-union-first-member-unknown-required`** (`bcb5d0964539`): the item's members declare
  `type: object`, which leaves the item untyped (`array-component-inline-union-typed-object-members`).
  With that `type` removed from the three members, all 183 files match the stored tree.
- **`number-example-for-string-field`** (`ff09ec0fa152`): the address holding `postal_code` is an array
  item crozier declares a model for (`annotated-sole-ref-array-item`). With the annotations beside
  each item's lone `$ref` removed, the three worked calls of `reference.md` and the docstrings pass
  `postal_code="78756-3717"`, as the stored tree does.

Two neighbours of the causes were settled by goldens already committed:

- An empty map never takes the property's own example, as an empty list does: SumUp's
  `affiliate.tags: {}` is worked `{"key": "value"}`, though `tags` declares two entries.
- An empty object leaves out an optional model that requires nothing (`mosip-esignet`'s
  `claims.id_token`).

## Call details of the downloaded specs (2026-12-30)

The downloaded-spec screen of 2026-12-28 attributed 29 causes to what surrounds a request
body: its content type, its form parts, the names its fields share with the path and the
query, and the values its worked call passes. crozier follows the pair on 28 of them, and
departs on `query-date-array-one-or-many-scalar-serializer`
([`date-array-query-serialization`](../departures/evidence/date-array-query-serialization.md)).
Each row of [`causes.tsv`](causes.tsv) names the function that holds the rule and the test
or golden that holds it. Two are known Fern bugs, matched for now: `followed-bare-required-member-in-body` and
`multipart-list-of-binary-component`.

[`comparisons.tsv`](comparisons.tsv) holds the 57 comparisons of the 29 specs that show one
of them: both enum modes, and `python-enums` alone for `d89d1fee8bb1`, whose only stored tree
that is. Each was compared with its stored tree; no Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 26 | 13 in both modes |
| `differs` | 31 | 15 in both modes, and `d89d1fee8bb1` in `python-enums` |

No remaining difference comes from one of the 29 causes: `detail` names each cause left and
the task that owns it. Nine of the matching specs are goldens, corpus rows 7485 to 7493.

## Comparison rules of the downloaded specs (2026-12-31)

31 of the causes the downloaded-spec screen of 2026-12-28 found are places where crozier's
output was already the wanted one and the pair's was not, and `crozier compare` did not say
so. No generated output changed for any of them. Each has a row in
[`causes.tsv`](causes.tsv) for every spec showing it, classified `catalogued-departure`, which
names the recogniser and the golden or journey that holds it.

29 widen a departure the catalog already held; its evidence note names the spec. One of those,
`closed-empty-object-example-rule-imprecise`, narrows it: the rule had excused
`request={}` for an open object. Two are new entries:

- [`range-success-binary-response`](../departures/evidence/range-success-binary-response.md): a
  file answered only under `2XX`, which the pair's method throws away. The screen's trial edit
  matched the pair; crozier keeps streaming the file.
- [`none-variant-snippet-name`](../departures/evidence/none-variant-snippet-name.md): a snippet
  that imports a class the package does not define.

[`comparisons.tsv`](comparisons.tsv) holds the 65 comparisons of the 33 specs that show one of
them: both enum modes, and `python-enums` alone for `d89d1fee8bb1`, whose only stored tree that
is. Each was compared with its stored tree; no Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 53 | 26 in both modes, and `d89d1fee8bb1` in `python-enums` |
| `differs` | 12 | 6 in both modes |

No remaining difference comes from one of the 31 causes: `detail` names each cause left and the
task of the same plan that owns it. Eleven of the matching specs are goldens, corpus rows 7645 to
7655.

## Merged schemas of the downloaded specs (2026-12-31)

The downloaded-spec screen of 2026-12-28 attributed 22 causes to how a component built with
`allOf` gets its fields: which parent supplies a property, what a restated property becomes,
and which descriptions carry over. crozier follows the pair on all 22. Each of the 27 rows of
[`causes.tsv`](causes.tsv) (one per cause and spec) names the function that holds the rule and
the test or golden that holds it. Three causes are known Fern bugs, matched for now
([`docs/matching.md`](../matching.md)): `allof-union-branch-parent-lent-without-override`,
`allof-inline-typed-mapped-oneof-lends-nothing` and `allof-inline-mapped-base-lends-nothing`.
The other 19 are `fixed`.

[`comparisons.tsv`](comparisons.tsv) holds the 44 comparisons of the 22 specs that show one of
them, each in both enum modes against its stored tree; no Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 22 | 11 |
| `differs` | 22 | 11 |

No remaining difference comes from one of the 22 causes: `detail` names each cause left and
the task that owns it. A 23rd spec, `5031c30df4f7`, matches too since the worked call leaves
out a `null` its component's example holds, and its two rows are re-taken.

Seven of the matching specs are goldens, corpus rows 7605 to 7611. `d5dc51667d15` byte-matches
and is not one: it is a 3GPP specification whose own text reserves all rights, which the
repository that carries it cannot grant ([`docs/corpus-licensing.md`](../corpus-licensing.md)),
so only its hash, its source and its two results are recorded here.
`crates/crozier-e2e/tests/e2e/merged_schemas.yml` shows every cause in one document written
for them; it compares clean with the pair's own output in both enum modes (two Fern
generations of that document, 2026-12-31).

## Property types of the downloaded specs (2026-12-31)

The downloaded-spec screen of 2026-12-28 attributed 26 causes to what a property, a list
item, a map value or a response is typed, and to when each is nullable or named. Two more
came with specs other tasks compared: `inline-described-sole-ref-union-property`
(`91686c623af0`) and `unrecognized-type-description-dropped` (`064bf83d832f`). crozier
follows the pair on all 28, and each is `fixed`. Each of the 32 rows of
[`causes.tsv`](causes.tsv) (one per cause and spec) names the function that holds the rule
and the test that holds it.

[`comparisons.tsv`](comparisons.tsv) holds the 58 comparisons of the 29 specs that show one
of them, each in both enum modes; no Fern ran for them.

| outcome | rows | specs |
|---|---:|---:|
| `match` | 34 | 17 |
| `differs` | 22 | 11 |
| `crozier-refuses` | 2 | 1 |

No remaining difference comes from one of the 28 causes: `detail` names each cause left and
the task that owns it. The refusal is `e5477342e0d2`, whose generated client repeats an
argument name (`form-field-query-name-collision`, request-call-details).

The description a required property of an unrecognized type loses is no departure. The
document below writes one required, one optional and one nullable property of such a type:
the pair documents the last two and not the first, as it does for a required property that
names no type at all, a rule crozier already followed.

Ten of the matching specs are goldens, corpus rows 7625 to 7634.
`crates/crozier-e2e/tests/e2e/property_types.yml` shows every cause in one document written
for them; it compares clean with the pair's own output in both enum modes (Fern generations
of that document, 2026-12-31).

**Two differences no downloaded spec shows (2026-12-31).** Following up a header measured for
request-call-details, the pair was run on
`crates/crozier-e2e/tests/e2e/spec_pool_echoed_streams.yml` (two Fern generations) and on an earlier
draft of it (one). A `stream-condition` operation whose body and response are one component sends its
content type under every security (`stream-condition-echo-content-type`), and the component an
always-streamed operation takes and yields keeps its model (`streamed-echo-model-dropped`). crozier
follows both, and the document compares clean in both enum modes.

## Re-taken with every repair together (2026-12-31)

The six sections above, from the typed request bodies on, each count what the comparisons read
when that task finished, with the differences other tasks owned still in them. One tree now holds all
six, and the 40 rows (20 specs, both enum modes) that still read `differs` were re-taken on it:
every one is `match`. `comparisons.tsv` holds those results, and none of its rows reads `differs`.
No Fern ran for them.

**A rule that hid its reason (2026-12-31).** `read-only-request-example-field` excused an argument
whose name is read-only on any schema, and so explained a list `id` that Waves (`09465bcdf6ce`) and
hearthchain (`4fbb31b4d457`) take as an optional query parameter. crozier leaves that list out by
the minimal-call ruling, so `minimal-worked-call-optional-parameter` now explains it, and the
read-only rule asks the class the argument is passed to. The four rows were re-taken: each still
reads `match`, with the same number of departures.
