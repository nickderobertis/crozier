# Operation combination bounded search

This search reads registered source bytes, the pinned APIs.guru archive,
exact-byte documents recovered from the retained response cache, and the
handed-off population. A positive selector is a candidate, never branch proof.
No live code search was used. Missing earlier acquired documents and unfinished
arm-specific comparisons remain outstanding, so no fallback is exhausted.

The archive revision is `f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49`.
Its downloaded archive digest is
`7a0bdff93afc94d373c7e596d24739cc8aff7d93c4e8b75a82e9c0cf7e0606a1`;
all 4,138 source digests match the existing acquisition manifest. The shared
cache publishes it atomically under the archive lock. The archive format
differs from the earlier acquisition record; document digests are the authority.

The three JSONL files preserve every fresh source census result (including
zero declarations), with source SHA-256 and per-combination selector counts.
The population index retains all 9,024 recorded identities. The candidate
ledger names every unresolved candidate and all handed-off documents per
combination; other negative declarations are checkable in the exact-byte
JSONL source census, joined by SHA-256 to population.tsv. Anonymous bytes are explicitly ineligible for corpus
registration. Each newly admitted and registered handed-off document has a measured
verdict for each combination, in [handed-off-verdicts.tsv](handed-off-verdicts.tsv).
Neither missing documents nor declarations count as matches.

The search bound was one pinned archive acquisition, retained local exact-byte
recovery, and the recorded instrumented control experiments. A candidate with
source bytes but no completed arm-specific certified comparison remains open.
The retained raw JSONL files were produced with the existing
`tools/witness-search/witness-search-local-census.py`, one worker, using the
selectors in `contract.tsv`; all recovered bytes were SHA-256 verified first.

## Populations measured

| Census | Documents read |
|---|---:|
| `census.jsonl` | 4474 |
| `earlier-census.jsonl` | 552 |
| `handed-off-census.jsonl` | 25 |

`handed-off-census.jsonl` is the census taken before the merged base registered the
rest of the handed-off population; [Handed-off verdicts](#handed-off-verdicts) supersedes
it for all 104 documents.

## Verdicts

An `interaction-proven` row retains its search history here; its proof is its
exclusive region and the registered golden run its audit row names, so it has no
outstanding candidate. Every other row is search-incomplete.
The complete outstanding list for each row is in
[outstanding-candidates.tsv](outstanding-candidates.tsv), with every affected combination explicitly listed and one reason per
candidate. It is also the open-row list for the completion report.

| Combination | State | Candidates | Outstanding |
|---|---|---:|---:|
| `combo-basic-auth-document-requirement` | `interaction-proven` | 3041 | 0 |
| `combo-basic-auth-operation-requirement` | `interaction-proven` | 3244 | 0 |
| `combo-body-property-named-as-header-param` | `search-incomplete` | 2960 | 2826 |
| `combo-body-property-named-as-path-param` | `interaction-proven` | 3535 | 0 |
| `combo-document-operation-security` | `interaction-proven` | 3165 | 0 |
| `combo-document-security-security-empty` | `interaction-proven` | 3059 | 0 |
| `combo-echo-body-effective-anonymous` | `search-incomplete` | 3123 | 2992 |
| `combo-echo-body-effective-non-oauth-required` | `search-incomplete` | 3094 | 2970 |
| `combo-echo-body-effective-oauth2` | `search-incomplete` | 3248 | 3117 |
| `combo-error-multiple-media` | `interaction-proven` | 3084 | 0 |
| `combo-error-object` | `interaction-proven` | 3344 | 0 |
| `combo-errors-shared-ref` | `search-incomplete` | 3568 | 3482 |
| `combo-form-urlencoded-beside-json-body` | `interaction-proven` | 3004 | 0 |
| `combo-form-urlencoded-body-with-params` | `interaction-proven` | 3129 | 0 |
| `combo-form-urlencoded-union-body` | `interaction-proven` | 2973 | 0 |
| `combo-header-param-ref-string-enum` | `interaction-proven` | 2975 | 0 |
| `combo-inline-body-read-only-property` | `interaction-proven` | 2990 | 0 |
| `combo-multipart-beside-json-body` | `interaction-proven` | 2993 | 0 |
| `combo-multipart-body-with-params` | `interaction-proven` | 3186 | 0 |
| `combo-oas31-grouped-response` | `search-incomplete` | 3288 | 3205 |
| `combo-oas31-root-response` | `search-incomplete` | 3030 | 2913 |
| `combo-octet-stream-body-header-param` | `interaction-proven` | 2977 | 0 |
| `combo-optional-ref-map-body` | `interaction-proven` | 3019 | 0 |
| `combo-optional-ref-union-body` | `interaction-proven` | 2979 | 0 |
| `combo-paginated-grouped-operation` | `search-incomplete` | 2974 | 2842 |
| `combo-params-beside-inline-anyof-body` | `interaction-proven` | 3041 | 0 |
| `combo-params-beside-inline-oneof-body` | `interaction-proven` | 3058 | 0 |
| `combo-path-param-ref-string-enum` | `interaction-proven` | 3010 | 0 |
| `combo-query-param-anyof` | `interaction-proven` | 3050 | 0 |
| `combo-query-param-array-inline-enum-items` | `interaction-proven` | 3171 | 0 |
| `combo-query-param-array-ref-enum-items` | `interaction-proven` | 3066 | 0 |
| `combo-query-param-inline-object` | `interaction-proven` | 3007 | 0 |
| `combo-query-param-oneof` | `interaction-proven` | 3007 | 0 |
| `combo-query-param-ref-date-time` | `interaction-proven` | 2965 | 0 |
| `combo-query-param-ref-object` | `interaction-proven` | 3009 | 0 |
| `combo-query-param-ref-string-enum` | `interaction-proven` | 3189 | 0 |
| `combo-streaming-method-name` | `interaction-proven` | 2984 | 0 |
| `combo-success-anyof-nullable` | `search-incomplete` | 2979 | 61 |
| `combo-success-json-beside-binary-schema` | `interaction-proven` | 3009 | 0 |
| `combo-success-json-beside-download` | `interaction-proven` | 2998 | 0 |
| `combo-success-oneof-nullable` | `search-incomplete` | 2963 | 61 |
| `combo-success-statuses-mixed-media` | `interaction-proven` | 3139 | 0 |
| `combo-success-text-beside-download` | `interaction-proven` | 2969 | 0 |

## Handed-off verdicts

[handed-off-verdicts.tsv](handed-off-verdicts.tsv) has one row for each combination
on each of the 96 documents the handed-off record lists as `registered`, which are
exactly its newly admitted documents. All 96 have committed source bytes, so none is
withheld or awaiting acquisition. Each row records the census declarations in those
exact bytes (the pinned SHA-256 is checked first), the document's golden test, its
unmatched files, and how many regions of the combination's declared interaction arm
that test's instrumented run executed.

| Verdict | State | Meaning |
|---|---|---|
| `not-declared` | decided | The exact bytes do not declare the combination. |
| `declared-arm-not-executed` | decided | The document declares it, and its run never executes the arm. |
| `witness` | decided | The document declares it and its run executes the exclusive arm. |
| `declared-no-exclusive-arm` | outstanding | The document declares it, but crozier has no exclusive region to screen. |
| `declared-pooled-arm-executed` | outstanding | The document declares it and its run executes a region pooled with other cases. |

The verdicts on the five combinations that rested on a hand-written fixture at this
node's base:

| Combination | `not-declared` | `declared-arm-not-executed` | `witness` | `declared-no-exclusive-arm` | `declared-pooled-arm-executed` |
|---|---:|---:|---:|---:|---:|
| `combo-body-property-named-as-header-param` | 104 | 0 | 0 | 0 | 0 |
| `combo-body-property-named-as-path-param` | 91 | 7 | 6 | 0 | 0 |
| `combo-inline-body-read-only-property` | 101 | 0 | 3 | 0 | 0 |
| `combo-success-anyof-nullable` | 101 | 3 | 0 | 0 | 0 |
| `combo-success-oneof-nullable` | 103 | 1 | 0 | 0 | 0 |

`combo-inline-body-read-only-property` is proven by this screen: the split read-only
arm runs on `registered-literals-apis-guru-openapi-directory-cdcf7865` (osf.io), whose
`POST /preprints/` inline body declares read-only `id` and `links`, and its hand-written
cover is retired. The other four stay open, with their hand-written fixtures still
byte-matched but not counted as proof. Their declarers here are decided negatively, and
their outstanding candidates are the documents whose bytes or arm comparison this bound
did not reach. The `exhausted` verdict the
[earlier continuation record](../witness-search-fixture-only-bodies-paths-continuation/README.md#verdicts)
gives them is historical: it read only that record's two narrower populations.

## Renewed screen outcomes

Each of the four fixtures' covers cites this table: this search found no registrable
real witness among the populations it finished, and its outstanding candidates remain.

| Combination | Outcome | Note |
|---|---|---|
| `combo-body-property-named-as-header-param` | `none-registrable` | No handed-off document declares it, and no registered region implies a header collision. |
| `combo-body-property-named-as-path-param` | `none-registrable` | Its handed-off and registered declarers never execute the arm. |
| `combo-success-anyof-nullable` | `none-registrable` | Its handed-off and registered declarers never execute the dropped-null region. |
| `combo-success-oneof-nullable` | `none-registrable` | Its handed-off and registered declarers never execute the dropped-null region. |

`tools/surface-census/handed-off-combination-verdicts.py write` restates the table, the
census cells, the outstanding index and the verdict table above from `just census-repin`'s
views. Its `check` mode, in the census suite, recomputes everything except the arm counts
from committed bytes; those are measured, and record the reach store's commit `23d492a3281c`.

## Nullable success-union screen (issue #954)

On 2026-11-26 every outstanding candidate of `combo-success-anyof-nullable` (2,845)
and `combo-success-oneof-nullable` (2,829) was screened, and each census cell now
states its outcome under `2026-11-26 screen (#954)`. No Fern ran for this screen:
the complete trigger of the interaction branch held for no candidate. In order:

1. **The population screen**, offline. A fresh `population_screen.py screen
   --workers 8` over this tree reproduced
   [`screen.tsv`](../witness-search-combination-populations/screen.tsv) byte for
   byte. That screen applies the census's real-source eligibility rule (#953:
   `tooling_resource_path`, `rejected-authored`), each key's trigger and the
   corpus licence reading, under which an aggregation's grant is no publisher
   grant. A candidate the screen holds took its verdict from there. 52
   identities whose bytes no population held were fetched at their recorded
   commit through the shared raw-response cache, and 2 more answered 404.
   Thirteen more were recorded with a tree-download `<owner>--<repo>/` prefix on
   their path. Read without it, each one's SHA-256 is the recorded one. Each such
   document was then screened the same way: eligibility by its repository path,
   the trigger, then `info.license`, or the repository's licence where it
   declares none (read through `tools/witness-search/rate_limit_guard.py`).
2. **The interaction branch**, with instrumented crozier, for the 82 documents
   that passed. The branch is `src/ir.rs::nullable_success_union`'s keyword
   arm, the dropped-`null` union. It runs only when an *inline* success schema
   holds a `type: null` member beside two or more others, or beside one that is
   itself a union or a string enum. A `$ref` member beside `null` collapses
   earlier, as an optional. The declaration-level trigger does not imply it.
   That is why the 40 and 14 certified-screen byte matches never executed it
   ([record](../witness-search-combinations-schemas/README.md)). Over each
   document's exact bytes alone, 53 runs execute none of either arm's regions.
   The other 29 are refused under registered refusal classes
   (`enum-name-unsuitable` 13, `request-property-camelcase-collision` 3,
   `service-auth-undefined` 3, `endpoint-auth-undefined` 2,
   `generator-lint-failure` 2 and `path-parameter-unreferenced` 2, and one each
   of `default-not-valid-for-type`, `object-extends-non-object`,
   `unresolved-reference` and `unsupported-openapi-version`). The same measurement over the hand-written
   `beacon-signal-results` executes 2 regions of each arm. Over registered
   `registered-literals-msgbyte-tianji-1843a239`, whose `GET /page/{slug}` wraps
   a union in `anyOf: [..., null]`, it executes none.

So no candidate reaches the comparison stage, and no Fern generation is owed. 61
candidates per key stay outstanding, each named in
[`outstanding-candidates.tsv`](outstanding-candidates.tsv). Their bytes cannot be
read: 43 are recorded only by a digest, with no repository, path or commit; 17
answer 404 at their recorded commit; and one is a non-public input. Both rows stay
open, and `beacon-signal-results` stays their unproven hand-written cover.

## Census encoding

`census.tsv.gz` retains the fixture-only search census columns, sorted by all
column values, with UTF-8 and LF records. It uses gzip level 9, timestamp 0,
and an empty original filename. The census suite requires that header and that its
decompressed content is sorted and serialized canonically; the compressed bytes
themselves are the compressor's, so they are not compared. The plain
[outstanding index](outstanding-candidates.tsv) lists every affected combination
for each candidate and the reason its screening is unfinished.

## Interaction-region review

[interaction-region-review.tsv](interaction-region-review.tsv) lists every open
row, its current site declaration, and every registered golden declarer selected
from the fresh source census. A declaration alone is not an interaction witness.
The refreshed reach store contains all 319 registered golden tests. The
[path/body-name arm screen](registered-arm-screen.tsv) checks all 30 registered
declarers against that store; none executes its exclusive arm. The store records
commit `daa26ba3013e2c6158e22a63a857ed65d0c8871e`. The refresh started from
the complete saved base, but the tool selected full measurement because its
change attribution considered the new `Document::tree` test helper reachable
from golden tests. No declaration was promoted from a pooled hit.
The nullable-response declarations pool the two union keywords. The historical co-occurrence
audit identifies the pooled operands or absence of a conjunctive condition for
each other row. These stay open until an exclusive arm and a matching real
witness settle them.

Ten completed, from-scratch control experiments are in `controls/`, each with
three documents and a version-1 region report naming all handlers and both
directions of the failed union. Their real-generator replay asserts the
inequality and the exact report; it does not relax the independent-row union
assertion. The paginated-group experiment is no longer among them: its grouped
controls wrote `x-fern-sdk-group-name` without the method name a group needs to
take effect, and with it written the union holds, so that row is proven
independent in [`combination-independence.toml`](../combination-independence.toml)
and its report is retired. Regenerate the remaining reports from the current source with:

```sh
CROZIER_UPDATE_COMBINATION_CONTROLS=1 \
just nx run surface-reach:test-handwritten-reach --skipNxCache \
  --args="-q -k test_open_control_union_reports"
```

The test takes the host-wide instrumented-measurement lock itself and queues for
it. Do not wrap the command in `flock` on that lock: the test would wait forever
on its own ancestor.

The enum-array experiment first encountered a refused header control, including
a retry with an explicit array example. That initial batch did not run the
combined document. The later cookie-location experiment did run all three
documents and found 44 both-only and 22 single-union-only regions. The certified
pair also refused the header document, so that screen establishes no refusal
parity gap. Its document and Contract A result are in
[the measurement](../../fern-measurements/operation-independence/header-array-enum-second/README.md).

## Registered arm screen

Each `interaction-proven` row below was screened over every golden-only registered
declarer the reach ledger names, with the instrumented crozier, on 2026-11-06 (the
inline read-only row on 2026-11-07, over the merged base's registrations). Its
witness has an empty `unmatched` list, and its scoped golden test byte-matches.

| Combination | Declarers screened | Executed the arm | Witness |
|---|---:|---:|---|
| `combo-document-operation-security` | 47 | 13 | `ahasend-api` |
| `combo-document-security-security-empty` | 21 | 18 | `billie` |
| `combo-error-object` | 29 | 28 | `apideck.com-proxy` |
| `combo-form-urlencoded-union-body` | 1 | 1 | `grantly` |
| `combo-header-param-ref-string-enum` | 1 | 1 | `ecommerce-ai-skills-runtime` |
| `combo-path-param-ref-string-enum` | 7 | 7 | `apicurio.local-registry` |
| `combo-query-param-ref-date-time` | 1 | 1 | `openepcis-dpp-ready` |
| `combo-query-param-ref-object` | 16 | 2 | `seldon-wrapper` |
| `combo-inline-body-read-only-property` | 4 | 4 | `registered-literals-apis-guru-openapi-directory-cdcf7865` |
| `combo-streaming-method-name` | 3 | 3 | `truefoundry-trueforge` |
| `combo-success-json-beside-binary-schema` | 3 | 3 | `apicurio.local-registry` |
| `combo-success-json-beside-download` | 2 | 2 | `osparc-simcore-webserver` |
| `combo-success-text-beside-download` | 3 | 3 | `chat-rest-api` |

The three `combo-echo-body-effective-*` rows were screened then too, and ran their arms on all
16 (`anonymous`), 14 (`non-oauth-required`) and 6 (`oauth2`) declarers. Those arms belonged to a
content-type rule crozier no longer has, so the keys rest on
[independent handling](../combination-independence.toml) instead.

The same screen ran the three arms below and none executed, so they were removed
and those rows stay open: a required inline query object over its 3 declarers (none
declares the parameter required), and each keyword's dropped-`null` response over its 1
and 3 declarers. A declared-`false` referenced map or union body over 10 and 4 declarers
did not execute either: each declares `required` nowhere or `true`, which is what the
selector's `!requestBody.required` measures.

## Adyen interaction proof

`combo-query-param-ref-string-enum` uses the dedicated true-return region in
`src/ir.rs::build_endpoint` after resolving the query parameter's reference and
testing the target's string enum. The controls exclude an ordinary referenced
query, an enum reference in a header, and an inline query enum. The registered
Adyen source also executes the region. Its corpus journey compares both
`python_enums` and the newly generated `expected-literals/` overlay.

The default golden and literals overlay were freshly generated through the
standard corpus recipes at the certified pair. The default-mode shared cache
entry was additionally checked against the exact source SHA-256, its successful
exit record, and a real `crozier compare`;
[adyen-capital-comparison.json](adyen-capital-comparison.json) records that
comparison. Its source is
`03969223d168d12c64c77dae327ea08a0c914a3104a77caf3ccb968ee61af0d7`.
The reference tree is reused unchanged; no raw cache tree was reconstructed
from normalized goldens or overlays.
