# `minimal-worked-call-optional-parameter`

**Kind:** `usefulness`, granted by design-review ruling 4 (`minimal-worked-call`,
decided 2026-11-01): a worked call is a minimal call carrying the required
parameters only, so crozier leaves every optional parameter out of it, even one
with a declared example.

The ruling's sentence also says "match the certified pair", and on these two
shapes the certified output contradicts its minimal call: it passes the optional
argument. The standing rule is that contradictory evidence is recorded and the
ruling followed, so crozier keeps the minimal call and this departure records the
difference.

## The value the API's author declared

| Document | Parameter | Shape | Declared |
|---|---|---|---|
| `Kong/developer.konghq.com` analytics-dashboards v2 (`d58ac8e1`) | `sort`, optional query | `allOf: [$ref SortQuery, {description}]` | `SortQuery.example: created_at desc` |
| `crate-works/ro-crate-api` (`f2457da3`) | `entityType`, optional query | `{type: array, items: {$ref EntityType}}` | parameter `example: ["http://pcdm.org/models#Collection"]` |

## Both outputs

The certified pair, Fern CLI 5.163.1 with fern-python-sdk 5.41.3, in both enum modes:

```python
client.dashboards.list(
    page_size=10,
    page_number=1,
    sort="created_at desc",
)
client.entities.list_entities(
    member_of="https://catalog.paradisec.org.au/repository/NT1",
    entity_type=["http://pcdm.org/models#Collection"],
)
```

crozier:

```python
client.dashboards.list(
    page_size=10,
    page_number=1,
)
client.entities.list_entities(
    member_of="https://catalog.paradisec.org.au/repository/NT1",
)
```

The `page_size` and `page_number` examples on the first call are the existing R11
behaviour for an optional scalar with a plain example, which this departure does
not change. Those lines match the certified pair, so the call is minimal for
these two shapes only.

## Running it

`python3 docs/departures/evidence/minimal-worked-call-optional-parameter.py` reads
each committed document and certified golden, generates with crozier, and checks
that the certified docstring passes the argument, crozier's does not, and both
signatures give the argument a default, so the minimal call binds:

```text
registered-literals-kong-developer-konghq-com-d58ac8e1: certified passes sort="created_at desc", crozier leaves sort out; both calls bind
registered-literals-crate-works-ro-crate-api-f2457da3: certified passes entity_type=["http://pcdm.org/models#Collection"], crozier leaves entity_type out; both calls bind
```

## What stays unexplained

`a_minimal_call_excuses_only_the_declared_omitted_arguments` in
`src/departures/declared_values.rs` holds the rule to the declared value and these
shapes: another value, another argument, an array with inline items, a required
parameter, and an unexplained argument beside an excused one all still fail.

## An optional `anyOf` query parameter

Hookdeck's `GET /issues` declares optional `id`, `issue_trigger_id` and
`merged_with` as `anyOf: [string with an example, array]`. The certified pair
passes them, a scalar in the docstring and a one-item list in `reference.md`;
ruling 4's principle leaves them out, so crozier writes the empty call
(`anyof-array-parameter-example`, recorded `ruling-applied:minimal-worked-call`).

## An alias component and a `oneOf` led by a `$ref`

The spec-pool witness search (manager ruling a22) found two more spellings of
the same shape at the current certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0, in both enum modes:

| Document | Parameter | Shape | The pair passes |
|---|---|---|---|
| `wavesplatform/Waves` `node/src/main/resources/swagger-ui/openapi.yaml` (`09465bcdf6ce`) | `asset`, optional query | `$ref AssetId`, `AssetId: allOf: [$ref Hash]` | `Hash`'s example |
| hearthchain `node-jvm/node/src/main/resources/api-docs/openapi.yaml` (`4fbb31b4d457`) | `asset`, `after`, optional query | `$ref AssetId`; `$ref TransactionId`, `TransactionId: allOf: [$ref Hash]` beside an example of its own | `Hash`'s example for both, never `TransactionId`'s |
| `pocketnetteam/bastyon-video` and peertube 3.3.0 `openapi.yaml` (`97ef59ca8e5b`, `1d8adb143207`) | `categoryOneOf`, `licenceOneOf`, `languageOneOf`, optional query | `oneOf: [$ref VideoCategorySet, array of it]` | the referenced member's scalar example |

crozier leaves each out, as ruling 4 rules. The recogniser follows a `$ref` into
an alias chain to its root's example, and takes a `oneOf` or `anyOf`'s first
`$ref` member's scalar example; `compare_explains_the_pair_s_calls_by_their_departures_and_nothing_else`
in `crates/crozier-e2e/tests/e2e/spec_pool_examples.rs` drives both through
`crozier compare`, and a value other than the declared one still fails. The
pair's own trees for both spellings, an alias of an alias beside its own example
included, are the measured document
[`spec-pool-departures`](../../fern-measurements/worked-examples/spec-pool-departures/openapi.yml),
whose omissions `tests/fixtures/departures-ledger.tsv` pins.

The measured gaps these two spellings close, each explained in both enum modes by
the closeout re-measure of 2026-12-27
(`docs/byte-match-ledger-measurements/comparisons.tsv`, 0 files differing):

| gap | document | lines of this departure, per mode |
|---|---|---|
| `output:4fbb31b4d457/optional-param-ref-to-allof-alias-minimal-call-unrecognised` | hearthchain/node-jvm (`4fbb31b4d457`) | 6, and 3 for the list below |
| `output:09465bcdf6ce/optional-param-ref-to-allof-alias-minimal-call-unrecognised` | wavesplatform/Waves (`09465bcdf6ce`) | 3, and 3 for the list below |
| `output:97ef59ca8e5b/query-oneof-first-ref-member-example` | pocketnetteam/bastyon-video (`97ef59ca8e5b`) | 33 |
| `output:1d8adb143207/query-oneof-first-ref-member-example` | WebFuzzing/EvoMaster's PeerTube copy (`1d8adb143207`) | 33 |

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.

## An example an `allOf` member annotates

A shift-planning document (sha256 prefix `356c4f64`) types the optional query parameters
`user_id` and `group_ids[]` by components whose `allOf` holds an inline member giving
the example. The stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk
5.42.0) passes `user_id="user1"` and `group_ids=["group1"]` (`group_ids_array=` in
Markdown, a name the method does not have); crozier leaves both out by the ruling above.

The journey
`comparison_rules::a_minimal_call_leaves_out_an_example_an_all_of_member_annotates`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:356c4f642257/minimal-call-annotated-member-example`.

## A list of an aliased component

The same two documents give `GET /assets/balance/{address}` an optional query list `id` whose
items are `$ref AssetId`, `AssetId: {title, allOf: [$ref Hash]}`. In both enum modes the pair
passes `id=["<Hash's example>"]` in `reference.md` and in both docstrings of
`src/fern/assets/client.py`; crozier leaves `id` out by the ruling above. Until 2026-12-31 the
comparison explained those three lines by another departure, `read-only-request-example-field`,
which read any argument named like a read-only property as one. That rule now reads the class the
argument is passed to, and this one follows an item's alias chain to its root's example.

The journey `comparison_rules::a_minimal_call_leaves_out_a_list_of_an_aliased_component` holds
it, with the alias's own example as the near miss it reports. The
[measurement record](../../byte-match-ledger-measurements/causes.tsv) holds the gaps as
`output:09465bcdf6ce/optional-array-param-alias-item-minimal-call-unrecognised` and
`output:4fbb31b4d457/optional-array-param-alias-item-minimal-call-unrecognised`.
