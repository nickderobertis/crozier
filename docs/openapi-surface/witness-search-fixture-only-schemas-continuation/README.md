# Bounded continuation of the schema witness search

Base: `3c405b50a4b82c6d6ad8002bb4d6161e1996cf10`. [`targets.tsv`](targets.tsv)
freezes the 116 targets the ledger names there: 48 feature/supplement rows and
68 distinct arm covers in the schemas region. Duplicate covers of one arm count
once. The remote-document supplement is covered by the existing loopback journey.
The search began at an earlier base with 124 targets; the 8 that main settled
before this base left the list, each named in [`settled-at-base.tsv`](settled-at-base.tsv)
with what settled it, and their sections below say so.
This continuation makes no new GitHub code search and changes no generated output.

## Populations screened

1. The [previous search](../witness-search-fixture-only-schemas/README.md)'s named,
   ungenerated candidates: [`previously-unscreened.tsv`](previously-unscreened.tsv)
   plus [`arm-unscreened.tsv`](arm-unscreened.tsv). Historical timeouts and refusals
   are unscreened, rather than current certified-pair refusals (manager ruling 275).
   The two files retain all 15,553 candidate-target entries and their immutable
   revisions and digests, representing 2,459 distinct byte strings.
2. Exactly the 78 [newly admitted documents](../../fern-measurements/handed-off/README.md#newly-admitted-documents)
   this base lists. [`newly-admitted.tsv`](newly-admitted.tsv) lists the committed
   sources, smallest first, each SHA-256 verified against the handed-off pin. Seven
   were screened at the earlier base; the other 71 arrived with the merge of this base.
   All 78 are registered corpus rows, so their certified goldens already exist and no
   Fern generation was spent on them.
   [`selector-prefilters.tsv`](selector-prefilters.tsv) records native census counts,
   including zeroes, for every target key.
   [`newly-admitted-shape-screen.tsv`](newly-admitted-shape-screen.tsv) records every
   target/document decision, 9,048 of them, and the reason. A broad selector is only a
   necessary condition: a witness must also meet the complete trigger and be
   output-sensitive, meaning that removing the trigger moves crozier's output.
   [`removal-sensitivity.json`](removal-sensitivity.json) records each removal run.
   An arm target is decided by the measured reach ledger, which reads every registered golden.

Ranking covers the 1,026 retained byte strings only. The 1,433 without retained
bytes are named individually in [`retained-availability.tsv`](retained-availability.tsv),
with the reason **not ranked: bytes not retained locally, fetch needed**; the 43
historical registered source paths that moved are not chased. This is manager
ruling 278, rather than a claim that the missing documents are larger.
Previously measured documents in the handed-off record are not rescreened
(ruling 275). Every remaining target takes at most three smallest admissible
retained candidates, round-robin by round then key and arm; shared byte strings
reuse one certified generation. [`selection.tsv`](selection.tsv) fixes that order.
The mutable remote reference in the STAC source is corpus-refused without
fetching its mutable dependency (ruling 280).

## Certified comparisons

The certified pair is read from `assets/scaffolding/metadata.json`: CLI 5.163.1
and Python generator 5.41.3. Every new generation uses
`tools/fern-goldens/generate-fern-fixture.sh schemas-continuation-screen 5.41.3 <spec>`
under the shared Fern lock, one at a time, with temporary workspaces outside
the checkout and `GIT_CEILING_DIRECTORIES` set. Shared certified-tree entries
are immutable, verified by document SHA-256, and installed by sibling rename.
Manager ruling 277 authorizes this route instead of `just witness-screen`:
that legacy command does not support this record or reuse the shared tree cache.
Licence readings come from the previous committed screens; no new licence fetch
is made. `crozier compare` uses package-name `fern` and project-name
`default_package_name`, all catalogued departures, and the untouched certified
cache tree as its reference. [`screens.tsv`](screens.tsv) records each result;
[`screens/`](screens/) retains generation and comparison diagnostics.

Agentset's `document.properties` meets the older broad nullable-member detector,
but its component takes Builder's path: both `DocumentProperties` and the parent
field retain the member description. It does not execute the InlineHoister path
whose inline response field drops that description. Its whole-tree byte-match
is **byte-match-without-target-behavior**, one screen and no new witness
(manager ruling 281). The authored cover therefore remains.

Isaacus also byte-matches whole, but removing all nine null-first schema
examples changes none of crozier's 127 files. The seven response-only fields
and two optional request fields therefore supply no output-sensitive witness
for the residual null-argument-absence target (manager ruling 282).
[`isaacus-removal.json`](isaacus-removal.json) records every removed path
and the empty whole-tree diff. No authored cover is superseded.

TopHat's `usersMe.user` is required with a nullable reference sibling, but both
SDKs emit required `user: Users`. The existing `required-marker-point` cover
also emits required `point: Point`. This is byte-match-without-target-behavior,
not proof of the made-optional target; its stale name is handed off for audit
(manager ruling 284), without changing a shared key or registering it here.
Spotto likewise emits its required nullable-reference fields (for example
`GetAssetsResponse.query` and `GetAssetLastLocationResponse.lastLocation`) as
required non-optional fields; it supplies no made-optional witness either.

DomainTools and Open-EO exit 0 but log `Failed to parse openapi document` and
emit only 35 scaffold files. They are certified-pair refusals, not successful
SDK generations or parity-gap evidence. Earlier provisional compare statuses
are superseded by this complete-log classification.

The later RS-PYTHON/rs-server revision also supplies no null-first-example
witness: removing both declarations changes none of its 231 crozier files.
[`rsserver-removal.json`](rsserver-removal.json) records the two paths and the
empty whole-tree diff, under the same sensitivity rule as Isaacus.

## Real witnesses

Five feature rows are now proven by documents this base already registered. None was
registered by this node, so none takes a row of its range; rows 5504 to 5554 belong to
the registration node that admitted them. Each row's complete certified golden
byte-matches in both enum modes, and each reads its new proof class in
[`schemas.md`](../schemas.md). Each output-sensitive result is in
[`removal-sensitivity.json`](removal-sensitivity.json).

| key | corpus row | witness | what moves when the trigger is removed |
|---|---|---|---|
| `allof-overlapping-ref-parents-flattened` | 5504 | `registered-literals-apis-guru-openapi-directory-72fccf73` | `GetAllAccountResponse` stops being one flat model and subclasses its parents |
| `nullable-anyof-member-description-dropped` | 5539, 5547 | `registered-literals-hey-api-hey-api-30fbd0e5`, `registered-literals-landing-ai-ade-cli-d11fa644` | changing a member's description moves the inline enum's field and type, and the hoisted object's docstring |
| `number-format-uint64-typed-int` | 5522, 5536 | `registered-literals-trueblocks-trueblocks-core-2a176f14`, `registered-literals-gleez-nats-http-gateway-e8767ae7` | `int` becomes `float` in 26 and 23 files |
| `property-ref-to-nullable-component-annotation` | 5554 | `registered-literals-nextcloud-client-sdks-adbf3118` | `typing.Optional[…] = None` becomes a required field in 2 files |
| `undiscriminated-ref-oneof-sibling-properties-dropped` | 5515 | `registered-literals-openapitools-openapi-generator-98d94419` | `Pet = typing.Union[Cat, Dog]` becomes a model carrying `name` |

The covers these superseded retired as the fixture rules say:
`artefact-catalogue`, `nullable-observer-notes`, `reservoir-ledger` and
`undiscriminated-ref-oneof-sibling-properties-dropped` moved unchanged to
[`superseded-fixtures`](../../fern-measurements/superseded-fixtures/README.md), which
other measurements and tests read. `material-register` loses its `uint64` cover and
stays for `string-json-format-typed-any`.

Declarers rejected for the same features are in the shape screen. The closest calls:
Konfig's `CardPaymentInstrument` meets three `allOf` triggers, but it is its parent's
sole `oneOf` branch and its golden has no superclass, deferred import or merged branch.
OpenBanking's pointers into component responses sit on error responses, which take the
shared `NotFoundErrorBody` name, not the union-variant naming the arm's fixture proves.

## The earlier registration: Eqivo

Eqivo matches the certified trees in both enum modes and is registered as corpus
row 5300, `eqivo-apostrophe-enums`. It stands as a witness of
`enum-apostrophe-member` only: three response enums carry an apostrophe, and that
row's `enum_words` arm handles it. It does not prove
`literal-enum-value-quote-escaping` (manager ruling 294). An apostrophe needs no
escape inside a double-quoted Python string, so no escape in `escape_py_str` or
`literal_enum_value` changes Eqivo's output. A witness counts only where the arm
runs and changes output.

That row therefore stays `handwritten`, verdict `search-incomplete`, with the
`literal-enum-value-quote-escaping` fixture retained. Its search completes only
with a registered real specification declaring an enum value with a double
quote, a backslash or a non-ASCII character, proven under both enum modes. A scan
of the registered goldens found no double-quote or backslash enum value in either
mode. Two `python_enums` goldens hold non-ASCII members, `med-anvisa-price` and
`peopledatalabs`, but neither has a literals overlay, and no literals overlay holds
one of the three.

## GitHub requests

No GitHub code search was made. Candidate screening made no GitHub request
outside the guard, and no live GitHub request at all: the session that acquired
candidates read 88 exact-commit raw responses from the shared response cache
through the guarded acquirer, whose own
[`github-cache-hits.jsonl`](guard-logs/github-cache-hits.jsonl) retains those hits,
and the later session that screened the 71 later documents read only committed
sources. There are no call or wait logs because neither occurred. Other retained
files were read locally by digest, not fetched. No GraphQL, Sourcegraph, Postman or
SwaggerHub route was used to search for or fetch a candidate. Certified-tree reuse
is not a response-cache hit.

Every other GitHub request this node made, in every dispatch of it, read only this
repository's refs, change request and CI runs, jobs and logs (this branch's or
`main`'s), to diagnose this branch's merge path or to give the judged lint its
`origin/main` base. None searched for or fetched a candidate, and none went through
the guard or appears in its logs. They are counted per command, from each
dispatch's transcript: a `gh run view --log` may issue more than one HTTP request
internally. A check log read with `onevcs artifact cat` came from the harness's
local artifact store and is not counted. The fetches the harness itself makes when
it opens a session are not this node's commands and are not counted.

| dispatch | `gh` (REST) | `gh` (GraphQL) | `git fetch origin` | what was read, and why |
|---|---:|---:|---:|---|
| first search session (2026-11-05) | 0 | 0 | 0 | candidate acquisition, cache hits only (above) |
| `-r1` | 0 | 0 | 0 | none |
| `-r2` | 0 | 0 | 1 | `main`, as the judged lint's base |
| `-r3`, attempt 1 | 0 | 0 | 1 | `main`, as the judged lint's base |
| `-r3`, attempt 2 (publication retry) | 4 | 0 | 2 | the failed run's job listing and three of its job logs, to diagnose the failing check; the branch's published head, and `main` as the judged lint's base |
| `-r3`, attempt 3 | 10 | 0 | 0 | two failed runs on this branch: two job listings, one run's head commit and trigger, and four failed-job logs; three `gh run list` reads, of the branch's runs, of `main`'s `ci` runs and of the runs at the merged `main` commit, to tell a branch failure from one on `main` |
| `-r4` | 5 | 1 | 1 | this branch's change request (`gh pr list`); the branch's runs and `main`'s `ci` runs (`gh run list`); the failed run's job listing and the failed-step logs of its two failed jobs; the branch's published head and `main` |
| `-r5` | 0 | 1 | 1 | this branch's change request (`gh pr list`); the branch's published head and `main` |
| `-r6`, attempt 1 | 0 | 0 | 1 | the branch's published head and `main`, to find what the retry had to repair |
| `-r6`, attempt 2 (publication retry) | 4 | 0 | 1 | the failed `lint` job: one `gh run view --log-failed` (refused while its run was still in progress) and three reads of the job's log, to diagnose the failing check, which stopped at `just bootstrap` with `just: command not found` after the runner's tool downloads met HTTP 502s; the branch's published head and `main` |
| re-dispatch after the `-r6` review | 0 | 0 | 1 | the branch's published head and `main`, to see which local commit was not yet published; the red CI it inherited failed on HTTP 502/504 while installing `just` in the lint jobs, which the planner had already diagnosed, so no run or log was read |
| re-dispatch to reconcile this record (2026-11-08) | 0 | 0 | 0 | none: it made no GitHub request of any kind and edited only this record's text |
| re-dispatch to verify the finished branch (2026-11-08) | 0 | 0 | 1 | the branch's published head and `main`, to see which local commits were not yet published and whether `main` had moved; no change request, run or log was read |
| publication retry after `test-linux` failed (2026-11-08) | 6 | 0 | 1 | the branch's published head and `main`; the failed run: two `gh run view --log-failed` (both refused while the run was still in progress), the run's status and job listing, two reads of the failed job's log (the first refused for its terminal escape sequences) and the job's step listing, to diagnose the failing check, which was the pinned e2e case count and digest in `tools/ci/lanes.json` not counting this record's new corpus golden test |
| publication retry after `test-macos` and `test-windows` did not settle (2026-11-08) | 0 | 0 | 1 | the branch's published head, to confirm the repair builds on it; no change request, run or job log was read, because the refusal named checks still unsettled rather than a failure |
| **total** | **29** | **2** | **12** | |

The table has fifteen dispatch rows. Its totals are column sums: 29 REST reads
(4 + 10 + 5 + 4 + 6), 2 GraphQL reads (1 + 1) and 12 `git fetch origin` runs
(1 + 1 + 2 + 1 + 1 + 1 + 1 + 1 + 1 + 1 + 1). It supersedes every count earlier text of this
record stated.

| bucket | live requests | response-cache hits | waits |
|---|---:|---:|---:|
| code_search | 0 | 0 | 0 |
| core (candidate screening, guarded) | 0 | 0 | 0 |
| raw candidate fetch (guarded) | 0 | 88 | 0 |
| core (merge-path diagnostics, unguarded) | 29 | 0 | 0 |
| graphql (merge-path diagnostics, unguarded) | 2 | 0 | 0 |
| git protocol fetch of `origin` (unguarded) | 12 | 0 | 0 |

## Verdicts

Final totals over the 116 targets, after the [spec-pool pass](#spec-pool-pass-2026-12-21) and the
[closeout](#closeout-2026-12-27): 8 registered corpus rows, 100 `exhausted`, 8 `search-incomplete`. Exhaustion is restricted to these two assigned populations;
it makes no claim about previously truncated search pages. [`census.tsv`](census.tsv)
names every outstanding candidate for each key and arm still open and gives its current
reason beside its prior reading.
[`known-declarers.tsv`](known-declarers.tsv) keeps earlier measured differences
separate from candidates awaiting their first certified screen.

### Target 1: additional-properties-schema

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `additional-properties-schema` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = union_value \{]` | `exhausted` | `none-registrable` | 0 |

### Target 2: allof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof` | arm | `src/ir.rs::Builder::add_object[if let Some\(branches\) = &parent\.one_of \{]` | `exhausted` | `none-registrable` | 0 |

### Target 3: allof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof` | arm | `src/ir.rs::Builder::field_type_ref[if let Some\(declaration\) = scalar_narrowed_enum_type\(]` | `exhausted` | `none-registrable` | 0 |

### Target 4: allof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof` | arm | `src/ir.rs::InlineHoister::prop_type_ref[=^ {12}return TypeRef::Named\(ref_to_class\(reference\)\);]` | `registered corpus row 7313` | `witness-registered` | 0 |

### Target 5: allof-base-in-cycle-imported-after-class

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof-base-in-cycle-imported-after-class` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 6: allof-child-of-cyclic-base-imports-base-deferred

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof-child-of-cyclic-base-imports-base-deferred` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 7: allof-enum-ref-narrowed-by-scalar-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof-enum-ref-narrowed-by-scalar-member` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 8: allof-extends-oneof-object-refused

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof-extends-oneof-object-refused` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 9: allof-overlapping-ref-parents-flattened

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof-overlapping-ref-parents-flattened` | feature | `-` | `registered corpus row 5504` | `witness-registered` | 0 |

### Target 10: allof-union-branch-not-schema-overrides-property

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `allof-union-branch-not-schema-overrides-property` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 11: annotated-ref-shape

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `annotated-ref-shape` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[^ {20}\.map\(\x7c\(target, description\)\x7c]` | `exhausted` | `none-registrable` | 0 |

### Target 12: annotated-ref-target-anyof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `annotated-ref-target-anyof` | arm | `src/ir.rs::InlineHoister::prop_type_ref[if target.one_of.is_some\(\)]` | `exhausted` | `none-registrable` | 0 |

### Target 13: annotated-ref-target-inheritance-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `annotated-ref-target-inheritance-union` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 14: annotated-ref-target-string-const

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `annotated-ref-target-string-const` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 15: anyof-allof-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-allof-variant` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[^ {8}\{$]` | `registered corpus row 7509` | `witness-registered` | 0 |

### Target 16: anyof-array-variant-annotated-ref-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-array-variant-annotated-ref-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[^ {20}\.map\(\x7c\(target, description\)\x7c]` | `exhausted` | `none-registrable` | 0 |

### Target 17: anyof-array-variant-anyof-nullable-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-array-variant-anyof-nullable-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[simple_nullable_member\(item\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 18: anyof-array-variant-closed-object-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-array-variant-closed-object-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if item.reference.is_none\(\) && is_inline_struct\(item\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 19: anyof-array-variant-composed-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-array-variant-composed-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if item.reference.is_none\(\) && is_inline_struct\(item\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 20: anyof-array-variant-inline-enum-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-array-variant-inline-enum-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(list\) = self\.hoist_array_item_enum\(&variant_name, variant\) \{]` | `exhausted` | `none-registrable` | 0 |

The certified-pair pass of 2026-12-01 records this target among the four whose
search cannot settle inside the default bounded pool, and searched no further: its
one outstanding candidate (`amandoka14-alt/daily_stock_analysis`
`docs/architecture/api_spec.json`,
`d2fe1b7fcee2fe6afecff886f1ae5ee8e6dd3d251de0ab1e02835f11c627d936`) has no bytes in
the pool, so the bound is the unretained document.

### Target 21: anyof-array-variant-oneof-nullable-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-array-variant-oneof-nullable-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[simple_nullable_member\(item\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 22: anyof-discriminated-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-discriminated-union` | arm | `src/ir.rs::Builder::nested_array_element[^\s*\) \{$]` | `exhausted` | `none-registrable` | 0 |

### Target 23: anyof-map-variant-anyof-value

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-map-variant-anyof-value` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = union_value \{]` | `exhausted` | `none-registrable` | 0 |

### Target 24: anyof-map-variant-oneof-value

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-map-variant-oneof-value` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = union_value \{]` | `exhausted` | `none-registrable` | 0 |

### Target 25: anyof-oneof-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `anyof-oneof-variant` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = variant\.one_of\.as_ref\(\)\.or\(variant\.any_of\.as_ref\(\)\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 26: array-item-anyof-discriminated-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-anyof-discriminated-union` | arm | `src/ir.rs::Builder::nested_array_element[^\s*\) \{$]` | `exhausted` | `none-registrable` | 0 |

### Target 27: array-item-empty-object

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-empty-object` | arm | `src/ir.rs::Builder::nested_array_element[if is_inline_struct\(items\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 28: array-item-inheritance-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-inheritance-union` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 29: array-item-oneof-discriminated-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-oneof-discriminated-union` | arm | `src/ir.rs::Builder::nested_array_element[^\s*\) \{$]` | `exhausted` | `none-registrable` | 0 |

### Target 30: array-item-pointer-walk-allof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-pointer-walk-allof` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"allOf" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 31: array-item-pointer-walk-anyof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-pointer-walk-anyof` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"anyOf" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 32: array-item-pointer-walk-items

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-pointer-walk-items` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"items" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 33: array-item-pointer-walk-oneof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-pointer-walk-oneof` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 34: array-item-pointer-walk-properties

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `array-item-pointer-walk-properties` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"properties" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 35: combo-annotated-ref-property-example

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `combo-annotated-ref-property-example` | feature | `-` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 36: combo-anyof-beside-properties

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `combo-anyof-beside-properties` | feature | `-` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 37: combo-oneof-beside-properties

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `combo-oneof-beside-properties` | feature | `-` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 38: discriminated-variant-date-value-snippet

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `discriminated-variant-date-value-snippet` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 39: discriminator-mapping

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `discriminator-mapping` | arm | `src/emit.rs::ExampleCtx::discriminated_union_value[Some\(m\) if m\.layout\.is_wrapped\(\) => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 40: discriminator-mapping

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `discriminator-mapping` | arm | `src/ir.rs::Builder::discriminated_union[if let Some\(merged\) = merged_mapping_union\(target\x2c &property_name\x2c self\.schemas\) \{]` | `search-incomplete` | `none-registrable` | 31 |

### Target 41: discriminator-mapping

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `discriminator-mapping` | arm | `src/ir.rs::Builder::discriminated_union[if union_target \{]` | `exhausted` | `none-registrable` | 0 |

### Target 42: enum

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `enum` | arm | `src/ir.rs::EnumType::example_member[if let Some\(index\) = self\.members\.example \{]` | `exhausted` | `none-registrable` | 0 |

### Target 43: enum-value-description-extension-dropped

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `enum-value-description-extension-dropped` | feature | `-` | `search-incomplete` | `none-registrable` | 1 |

### Target 44: format-binary

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-binary` | arm | `src/emit.rs::build_example_inner[if ctx\.resolves_to_bytes\(&s\.type_ref\)]` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 45: format-binary

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-binary` | arm | `src/ir.rs::scalar_body[=Some\("binary"\)]` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 46: format-byte

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-byte` | arm | `src/ir.rs::has_byte_text_response[=^ {16}return true;$]` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 47: format-email

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-email` | arm | `src/ir.rs::scalar_body[Some\("email" \x7c "hostname" \x7c "ipv4"]` | `exhausted` | `none-registrable` | 0 |

### Target 48: format-hostname

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-hostname` | arm | `src/ir.rs::scalar_body[Some\("email" \x7c "hostname" \x7c "ipv4"]` | `exhausted` | `none-registrable` | 0 |

### Target 49: format-idn-hostname

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-idn-hostname` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 50: format-int64

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-int64` | arm | `src/ir.rs::bounded_example_literal[=^ {16}exact$]` | `exhausted` | `none-registrable` | 0 |

### Target 51: format-ipv4

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-ipv4` | arm | `src/ir.rs::scalar_body[Some\("email" \x7c "hostname" \x7c "ipv4"]` | `exhausted` | `none-registrable` | 0 |

### Target 52: format-iri

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-iri` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 53: format-json-pointer

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-json-pointer` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 54: format-password

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-password` | arm | `src/ir.rs::scalar_body[Some\("email" \x7c "hostname" \x7c "ipv4"]` | `exhausted` | `none-registrable` | 0 |

### Target 55: format-regex

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-regex` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 56: format-time

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-time` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 57: format-uri

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-uri` | arm | `src/ir.rs::scalar_body[Some\("email" \x7c "hostname" \x7c "ipv4"]` | `exhausted` | `none-registrable` | 0 |

### Target 58: format-uri-reference

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-uri-reference` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 59: format-uri-template

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-uri-template` | arm | `src/ir.rs::scalar_body[=^ {12}_ => TypeRef::Primitive\(Prim::Str\)]` | `exhausted` | `none-registrable` | 0 |

### Target 60: format-uuid

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `format-uuid` | arm | `src/ir.rs::scalar_body[=Some\("uuid" \x7c "byte"\)]` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 61: forward-refs-omit-hoisted-variant-models

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `forward-refs-omit-hoisted-variant-models` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 62: inheritance-discriminated-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `inheritance-discriminated-union` | arm | `src/ir.rs::Builder::nested_array_element[^\s*\) \{$]` | `exhausted` | `none-registrable` | 0 |

### Target 63: integer-example-beyond-double-precision

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `integer-example-beyond-double-precision` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 64: literal-enum-value-quote-escaping

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `literal-enum-value-quote-escaping` | feature | `-` | `search-incomplete` | `none-registrable` | 24 |

Corpus row 5300, `eqivo-apostrophe-enums`, byte-matches but is apostrophe-only, so it
is no witness here. Still required: a registered real specification with a double-quote,
backslash or non-ASCII enum value; the 48 entries in [`census.tsv`](census.tsv) are outstanding.

### Target 65: literal-example-dollar-escaped-in-docstring

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `literal-example-dollar-escaped-in-docstring` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 66: literal-type-extension-ignored

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `literal-type-extension-ignored` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 67: model-property-construct

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `model-property-construct` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 68: nullable-anyof-member-description-dropped

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `nullable-anyof-member-description-dropped` | feature | `-` | `registered corpus row 5539, 5547` | `witness-registered` | 0 |

### Target 69: number-format-uint64-typed-int

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `number-format-uint64-typed-int` | feature | `-` | `registered corpus row 5522, 5536` | `witness-registered` | 0 |

### Target 70: oneof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof` | arm | `src/ir.rs::build_endpoint[Some\(if dropped_null \{]` | `exhausted` | `none-registrable` | 0 |

### Target 71: oneof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof` | arm | `src/ir.rs::hoist_error_body_types[if schema\.discriminator\.is_some\(\)]` | `exhausted` | `none-registrable` | 0 |

### Target 72: oneof-anyof-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-anyof-variant` | arm | `src/ir.rs::Builder::field_type_ref[=(?<=\.map\(\x7cvalues\x7c )\(items\x2c values\)]` | `exhausted` | `none-registrable` | 0 |

### Target 73: oneof-anyof-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-anyof-variant` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = variant\.one_of\.as_ref\(\)\.or\(variant\.any_of\.as_ref\(\)\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 74: oneof-anyof-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-anyof-variant` | arm | `src/ir.rs::InlineHoister::prop_type_ref[=return self.prop_type_ref\(parent\x2c prop\x2c &union\);]` | `exhausted` | `none-registrable` | 0 |

### Target 75: oneof-array-variant-annotated-ref-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-array-variant-annotated-ref-item` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 76: oneof-array-variant-anyof-discriminated-union-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-array-variant-anyof-discriminated-union-item` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 77: oneof-array-variant-anyof-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-array-variant-anyof-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = item.one_of]` | `exhausted` | `none-registrable` | 0 |

### Target 78: oneof-array-variant-anyof-nullable-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-array-variant-anyof-nullable-item` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 79: oneof-array-variant-closed-object-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-array-variant-closed-object-item` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if item.reference.is_none\(\) && is_inline_struct\(item\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 80: oneof-array-variant-inline-const-item

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-array-variant-inline-const-item` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 81: oneof-bare-object-example-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-bare-object-example-variant` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 82: oneof-closed-empty-object-variant

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-closed-empty-object-variant` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[^ {8}\{$]` | `exhausted` | `none-registrable` | 0 |

### Target 83: oneof-discriminated-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-discriminated-union` | arm | `src/ir.rs::Builder::discriminated_union[if !schema\.properties\.is_empty\(\)]` | `search-incomplete` | `none-registrable` | 65 |

### Target 84: oneof-discriminated-union

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-discriminated-union` | arm | `src/ir.rs::Builder::nested_array_element[^\s*\) \{$]` | `exhausted` | `none-registrable` | 0 |

### Target 85: oneof-map-variant-anyof-value

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-map-variant-anyof-value` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 86: oneof-map-variant-oneof-value

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `oneof-map-variant-oneof-value` | arm | `src/ir.rs::InlineHoister::hoist_union_variant[if let Some\(members\) = union_value \{]` | `exhausted` | `none-registrable` | 0 |

### Target 87: property-anyof-sole-string-enum-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-anyof-sole-string-enum-member` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 88: property-map-value-oneof

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-map-value-oneof` | arm | `src/ir.rs::InlineHoister::prop_type_ref[if value.reference.is_none\(\) && value.declared_type_name\(\).is_none\(\) && structured \{]` | `settled-at-base` | `see settled-at-base.tsv` | 0 |

### Target 89: property-oneof-residual

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-oneof-residual` | arm | `src/ir.rs::untagged_inline_discriminator[if untagged \{]` | `exhausted` | `none-registrable` | 0 |

### Target 90: property-oneof-sole-string-enum-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-oneof-sole-string-enum-member` | feature | `-` | `registered corpus row 7302` | `witness-registered` | 0 |

### Target 91: property-ref-to-nullable-component-annotation

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-ref-to-nullable-component-annotation` | feature | `-` | `registered corpus row 5554` | `witness-registered` | 0 |

### Target 92: property-sole-anyof-closed-object-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-sole-anyof-closed-object-member` | arm | `src/ir.rs::InlineHoister::prop_type_ref[if members.len\(\) == 1 && is_inline_struct]` | `exhausted` | `none-registrable` | 0 |

### Target 93: property-sole-anyof-composed-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-sole-anyof-composed-member` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 94: property-sole-anyof-empty-object-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-sole-anyof-empty-object-member` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 95: property-sole-anyof-struct-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-sole-anyof-struct-member` | arm | `src/ir.rs::InlineHoister::prop_type_ref[if members.len\(\) == 1 && is_inline_struct]` | `exhausted` | `none-registrable` | 0 |

### Target 96: property-sole-oneof-composed-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-sole-oneof-composed-member` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 97: property-sole-oneof-empty-object-member

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `property-sole-oneof-empty-object-member` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 98: ref-into-component-response-schema-named-by-last-segment

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-into-component-response-schema-named-by-last-segment` | feature | `-` | `search-incomplete` | `none-registrable` | 0 |

### Target 99: ref-pointer-composition-index

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-composition-index` | arm | `src/ir.rs::ref_to_class[while index < parts.len\(\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 100: ref-pointer-composition-index

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-composition-index` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"allOf" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 101: ref-pointer-composition-index

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-composition-index` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"anyOf" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 102: ref-pointer-composition-index

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-composition-index` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"oneOf" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 103: ref-pointer-nested-items

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-nested-items` | arm | `src/ir.rs::ref_to_class["items" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 104: ref-pointer-nested-items

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-nested-items` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"items" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 105: ref-pointer-nested-properties

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-nested-properties` | arm | `src/ir.rs::ref_to_class["properties" if index]` | `exhausted` | `none-registrable` | 0 |

### Target 106: ref-pointer-nested-properties

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-nested-properties` | arm | `src/ir.rs::resolve_schema_pointer[^\s*"properties" => \{]` | `exhausted` | `none-registrable` | 0 |

### Target 107: ref-pointer-undeclared-component-head

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-undeclared-component-head` | arm | `src/ir.rs::Builder::discriminated_union[if all_dangling \{]` | `exhausted` | `none-registrable` | 0 |

### Target 108: ref-pointer-undeclared-component-head

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-pointer-undeclared-component-head` | arm | `src/ir.rs::resolve_schema_pointer[=(?<=schemas\.get\(parts\.next\(\)\?\))\?;$]` | `exhausted` | `none-registrable` | 0 |

### Target 109: ref-with-nullable-sibling-made-optional

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `ref-with-nullable-sibling-made-optional` | feature | `-` | `search-incomplete` | `none-registrable` | 1 |

### Target 110: reference-literal-single-quote-escaped

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `reference-literal-single-quote-escaped` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 111: remote-document-local-pointer-resolved-against-root

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `remote-document-local-pointer-resolved-against-root` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 112: remote-ref-at-use-site-inlined

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `remote-ref-at-use-site-inlined` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 113: schema-example-array-null-element

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-example-array-null-element` | feature | `-` | `search-incomplete` | `none-registrable` | 13 |

### Target 114: schema-example-null

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-example-null` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 115: schema-example-outside-enum

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-example-outside-enum` | arm | `src/emit.rs::ExampleCtx::example_matches_type_through[=Some\(TypeDecl::Enum\(decl\)\) => value]` | `exhausted` | `none-registrable` | 0 |

### Target 116: schema-example-temporal-duplicate-element

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-example-temporal-duplicate-element` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 117: schema-example-union-ref-sentinel

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-example-union-ref-sentinel` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 118: schema-sdk-group-name

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-sdk-group-name` | feature | `-` | `search-incomplete` | `none-registrable` | 1 |

### Target 119: schema-type-name-component

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-type-name-component` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 120: schema-type-name-inline-property

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `schema-type-name-inline-property` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 121: string-json-format-typed-any

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `string-json-format-typed-any` | feature | `-` | `exhausted` | `none-registrable` | 0 |

### Target 122: type-single

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `type-single` | arm | `src/ir.rs::base_type_ref[if let Some\(value\) = schema\.bool_literal\(\) \{]` | `exhausted` | `none-registrable` | 0 |

### Target 123: undiscriminated-ref-oneof-sibling-properties-dropped

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `undiscriminated-ref-oneof-sibling-properties-dropped` | feature | `-` | `registered corpus row 5515` | `witness-registered` | 0 |

### Target 124: union-of-enum-ref-const-and-string-members

| key | kind | arm | verdict | result | outstanding entries |
|---|---|---|---|---|---:|
| `union-of-enum-ref-const-and-string-members` | feature | `-` | `exhausted` | `none-registrable` | 0 |

## Certified-pair pass (2026-12-01)

This pass settles, at crozier main `99b13e932e` and the certified pair Fern CLI
5.216.0 / fern-python-sdk 5.42.0, what the byte-match gap ledger assigned to this
search inside the default bounded pool: the 107 rescreen documents whose recorded
stop was a refusal class #985 or #991 retired, the in-pool features and the two
`hoist_union_variant` arms of `anyof-map-variant-oneof-value` and
`oneof-map-variant-oneof-value`, and the 25 targets of the 20 keys that can still
find a witness but cannot exhaust in the pool. Every candidate is the exact bytes
held in `${XDG_CACHE_HOME:-$HOME/.cache}/crozier/witness-populations/<sha256>`; no
candidate is admitted on an aggregation's grant alone (manager rulings a4 and a5),
and no search went past the pool. Each settled census row now leads with its outcome
and the marker `witness-search pass 2026-12-01`, and keeps its earlier screening
after `earlier:`.

How each row was decided, in order:

1. A document naming a relative `$ref` sibling the pool does not hold (read as
   `tools/fern-goldens/fern-references.py` reads it) and with no whole pair tree is
   `unsettled`: no run at either side reads it whole. Its bound is that unretained
   sibling.
2. The two remote-document features take `corpus-refused-mutable-remote-ref` where
   an absolute `$ref` names a mutable revision; any other candidate of theirs is a
   relative remote document, outstanding at the bound above.
3. crozier main's release build refusing the document is a
   `document-boundary-refusal`, naming the class.
4. An arm target needs crozier main's instrumented run to reach the arm's site;
   one that does not is `rejected-trigger`.
5. Otherwise the document went to Fern at the certified pair through
   `fern-references.py`'s `run_fern` under the host generation lock, one run at a
   time, bounded at 900 s. A tree is kept in the certified-tree store
   (`${XDG_CACHE_HOME:-$HOME/.cache}/crozier/certified-trees/fern-5.216.0_python-5.42.0/<sha256>/`)
   and the row reads `certified-screen-pending`: its comparison against the combined
   generator is the closeout node's. A refusal reads `certified-pair-refusal`, with
   Fern's log in `screens/<sha256>/fern.log`. [`screens.tsv`](screens.tsv) gains a row
   for each document taken to the pair.

The arm targets' bound is ruling a4's: the 3 smallest held admissible executors per
target, smallest first. It was run by group testing, which the manager accepted
(ruling a5). Each of the 1,660 held admissible candidates of the 25 targets ran once
through the release build, and every one that generated with an arm target listing
it ran once through the instrumented build, keeping its profile. Coverage counts
add across merged profiles, so each 48-document chunk, smallest first, was exported
once: a chunk whose merged profile leaves a site unreached holds no executor of it,
and a reached chunk would be bisected down to its documents. All 21 arm sites stayed
unreached over every profiled candidate (7 exports), so no arm target found an
executor inside the pool. The four feature targets took their 3 smallest generating
candidates.

Rows settled: 7,836 `document-boundary-refusal`, 1,176 `rejected-trigger`, 25
`certified-pair-refusal`, 56 `corpus-refused-mutable-remote-ref`, 30
`certified-screen-pending` (each settled at closeout, below) and 1,915 `unsettled` (11,038 in all). All 107 rescreen
documents now carry one of these outcomes on every row. Of the 107, crozier main
still refuses 86 with their recorded class and 3 with another class
(`document-boundary-refusal`), and generates 18. None of the 18 reaches an arm site
its rows name, so every arm row of theirs reads `rejected-trigger`; Fern at the pair
refuses 8 of them and keeps a tree for the other 10. `c2e0800c8a18` is also
`certified-screen-pending` for `property-oneof-sole-string-enum-member`, and
`35875428c4f4`'s remote-document rows read `corpus-refused-mutable-remote-ref`.

| key | kind | verdict | outstanding entries | candidates taken to the pair, settled at closeout |
|---|---|---|---:|---|
| `additional-properties-schema` (`src/ir.rs::InlineHoister::hoist_union_variant`) | arm | `search-incomplete` | 381 | - |
| `allof` (`src/ir.rs::Builder::add_object`) | arm | `search-incomplete` | 325 | - |
| `allof` (`src/ir.rs::Builder::field_type_ref`) | arm | `search-incomplete` | 325 | - |
| `allof` (`src/ir.rs::InlineHoister::prop_type_ref`) | arm | `search-incomplete` | 346 | - |
| `allof-base-in-cycle-imported-after-class` | feature | `exhausted` | 0 | - |
| `allof-child-of-cyclic-base-imports-base-deferred` | feature | `exhausted` | 0 | - |
| `allof-extends-oneof-object-refused` | feature | `search-incomplete` | 1 | - |
| `allof-union-branch-not-schema-overrides-property` | feature | `exhausted` | 0 | - |
| `anyof-map-variant-anyof-value` (`src/ir.rs::InlineHoister::hoist_union_variant`) | arm | `search-incomplete` | 7 | - |
| `anyof-map-variant-oneof-value` (`src/ir.rs::InlineHoister::hoist_union_variant`) | arm | `exhausted` | 0 | - |
| `discriminator-mapping` (`src/ir.rs::Builder::discriminated_union`) | arm | `search-incomplete` | 31 | - |
| `enum` (`src/ir.rs::EnumType::example_member`) | arm | `search-incomplete` | 607 | - |
| `enum-value-description-extension-dropped` | feature | `search-incomplete` | 1 | `6e65bf743faf` (byte-matches) |
| `format-int64` (`src/ir.rs::bounded_example_literal`) | arm | `search-incomplete` | 182 | - |
| `integer-example-beyond-double-precision` | feature | `exhausted` | 0 | - |
| `literal-enum-value-quote-escaping` | feature | `search-incomplete` | 24 | `01ffc16f4ce5` (byte-matches), `0a1a19774d37` (byte-matches), `3a77d217bb1a` (byte-matches), `e2fdd64d6a56` (byte-matches), `e69dca9a046e` (differs) |
| `oneof` (`src/ir.rs::build_endpoint`) | arm | `search-incomplete` | 307 | - |
| `oneof` (`src/ir.rs::hoist_error_body_types`) | arm | `search-incomplete` | 307 | - |
| `oneof-anyof-variant` (`src/ir.rs::Builder::field_type_ref`) | arm | `search-incomplete` | 14 | - |
| `oneof-anyof-variant` (`src/ir.rs::InlineHoister::prop_type_ref`) | arm | `search-incomplete` | 14 | - |
| `oneof-discriminated-union` (`src/ir.rs::Builder::discriminated_union`) | arm | `search-incomplete` | 65 | - |
| `oneof-discriminated-union` (`src/ir.rs::Builder::nested_array_element`) | arm | `search-incomplete` | 56 | - |
| `oneof-map-variant-oneof-value` (`src/ir.rs::InlineHoister::hoist_union_variant`) | arm | `exhausted` | 0 | - |
| `property-oneof-residual` (`src/ir.rs::untagged_inline_discriminator`) | arm | `search-incomplete` | 97 | - |
| `property-oneof-sole-string-enum-member` | feature | `search-incomplete` | 0 | `c2e0800c8a18` (byte-matches) |
| `ref-into-component-response-schema-named-by-last-segment` | feature | `search-incomplete` | 0 | `00b032d337c1` (byte-matches), `301922b1fee9` (byte-matches), `40c6c8e6bc7e` (byte-matches), `8b3c73af653b` (byte-matches), `c2e1df379faf` (byte-matches) |
| `ref-pointer-undeclared-component-head` (`src/ir.rs::Builder::discriminated_union`) | arm | `search-incomplete` | 17 | - |
| `ref-pointer-undeclared-component-head` (`src/ir.rs::resolve_schema_pointer`) | arm | `search-incomplete` | 17 | - |
| `ref-with-nullable-sibling-made-optional` | feature | `search-incomplete` | 1 | `8b192e3c8762` (differs), `8c9bf4700384` (byte-matches), `9aa05adffa32` (differs), `9b98fc3c14e6` (byte-matches), `bddbfed903ec` (differs), `cc324fc96615` (byte-matches), `ce1a891079fe` (differs), `d27889ac89b5` (differs), `d4160960180c` (differs) |
| `remote-document-local-pointer-resolved-against-root` | feature | `search-incomplete` | 316 | - |
| `remote-ref-at-use-site-inlined` | feature | `search-incomplete` | 316 | - |
| `schema-example-array-null-element` | feature | `search-incomplete` | 13 | `0820399fc8dd` (byte-matches), `13674fa8b33c` (differs) |
| `schema-example-null` | feature | `search-incomplete` | 1 | `4e828cf153c4` (differs), `54c441966594` (byte-matches), `671230cab236` (byte-matches), `f15750dc42ad` (byte-matches) |
| `schema-example-outside-enum` (`src/emit.rs::ExampleCtx::example_matches_type_through`) | arm | `search-incomplete` | 13 | - |
| `schema-sdk-group-name` | feature | `search-incomplete` | 1 | `6e65bf743faf` (byte-matches) |
| `type-single` (`src/ir.rs::base_type_ref`) | arm | `search-incomplete` | 762 | - |

A target still `search-incomplete` keeps that verdict for one of these bounds, which
its census rows name: candidates whose bytes are not retained (ruling 278); the
aggregation-grant licence question; relative `$ref` siblings outside the pool; the
3-executor bound for features. Its outstanding candidates are its rows still reading
`search-incomplete` or `unsettled`.

At closeout every `certified-screen-pending` row was settled: `crozier compare`
over the finished tree against each candidate's stored pair tree, in both enum
modes, recorded in
[`docs/byte-match-ledger-measurements/comparisons.tsv`](../../byte-match-ledger-measurements/comparisons.tsv).
20 census rows (18 documents) now read `byte-matches` and 10 (9 documents)
`differs`, whose causes are
[`causes.tsv`](../../byte-match-ledger-measurements/causes.tsv). A byte-match
settles the candidate, not the target: a target keeps `search-incomplete` until a
byte-matching witness is registered (manager ruling a18 registers one per target),
and [`docs/byte-match-ledger.tsv`](../../byte-match-ledger.tsv) carries each
target's row.

## Spec-pool pass (2026-12-21)

This pass settles every candidate the census still held `search-incomplete` or
`unsettled` for the 21 targets the byte-match gap ledger left waiting on the
spec-pool re-download (18 arms and three features), plus the two residual-only
supplements, at crozier `f662ece2ab` and the certified pair Fern CLI 5.216.0 /
fern-python-sdk 5.42.0. Each settled census row leads with its outcome and the
marker `spec-pool pass 2026-12-21`, and keeps its earlier screening after `earlier:`.
The pool and where it is kept are described in
[`docs/spec-pool.md`](../../spec-pool.md).

**Bytes.** The 934 distinct documents those rows name are all held now: 520 came from
the retained GitHub code-search and Sourcegraph documents of two earlier worktrees
(byte-for-byte by SHA-256), 413 from the host's witness-population store or the committed corpus sources, and one
(`amandoka14-alt/daily_stock_analysis`) through the guarded raw lane. Each was laid out
at its repository path, and every relative `$ref` it names, transitively, was fetched
at its pinned commit through `witness-search-github.py`'s guarded raw lane:
[`spec-pool-pass/raw-github-calls.jsonl`](spec-pool-pass/raw-github-calls.jsonl)
holds 3,205 calls (2,901 HTTP 200, 304 HTTP 404), one of them the StarCitizenWiki
`LICENSE` read for ruling a6, and
[`spec-pool-pass/github-cache-hits.jsonl`](spec-pool-pass/github-cache-hits.jsonl)
the answers the shared response cache gave. 850 documents are whole. 84 name a sibling the
repository does not have at that commit (HTTP 404, a path outside the repository,
or an absolute path); each is read as published, and its census row names the
sibling. No GitHub REST or search request was made.

**Instrumented run.** Every document ran once through crozier's instrumented build
(`cargo llvm-cov` at the `e2e` profile, under the host's instrumented-measurement
lock), reading every arm site the continuation names off its profile. The same run
gave crozier's own verdict: 653 documents are refused (`document-boundary-refusal`,
naming the class), 281 generate. [`spec-pool-pass/probes.tsv`](spec-pool-pass/probes.tsv)
records each document's tree, missing siblings, exit, refusal class and the arm sites
it reached. It also holds the 23 documents this record keeps as `previously measured;
not rescreened` (ruling 275) and the three earlier `differs` rows of these targets
(`d0b3d3045ec6`, `ecbf8491bee6`, `3a8dc3a8efd7`, the last with its sibling
`openapi/shared_definitions.yaml` fetched). None of those 26 reaches any arm, so the
three earlier rows now read `rejected-trigger`.
Four documents are refused only for their file name (`unsupported-spec-extension`),
because each is a backup named `openapi.yaml.bak` or similar. Run again under a
`.yaml` name, three are still refused, each for a class of its own, and the fourth
(`0374617946be`) generates but reaches no arm. So the file name hides no executor.

**Which candidates went to the pair.** An arm target's candidate goes to Fern only
when it generates and reaches the arm; the two remote-document features' only when
it generates and names an absolute-URL `$ref`. A relative sibling takes crozier's
sibling-file import, not the remote-document path. Fern ran one document at a time
under the host generation lock through `fern-references.py`'s `run_fern`, both enum
modes, and each tree is kept in the certified-tree store. `crozier compare` then
compared it in both modes. [`screens.tsv`](screens.tsv) gains a row and
[`screens/`](screens/) a `fern.log` and `compare.json` per mode for each of the 20
documents taken to the pair. 17 are the `allof` `prop_type_ref` arm's executors (19 census rows), one
is the remote-document features' (`de9197232b2e`), and two more executors of that arm
are candidates of other keys (`f0df0b54fdeb`, `441161111493`).

| target | census rows settled | crozier refuses | generates, no arm or trigger | executors | outcome |
|---|---:|---:|---:|---:|---|
| `additional-properties-schema` `hoist_union_variant` | 380 | 300 | 80 | 0 | `exhausted` |
| `allof` `add_object` | 324 | 240 | 84 | 0 | `exhausted` |
| `allof` `field_type_ref` | 324 | 240 | 84 | 0 | `exhausted` |
| `allof` `prop_type_ref` | 345 | 241 | 85 | 19 | `search-incomplete`: 14 differ, 3 refused by the pair, 2 byte-match but are not registrable |
| `allof-extends-oneof-object-refused` | 1 | 1 | 0 | 0 | `exhausted` |
| `anyof-array-variant-inline-enum-item` `hoist_union_variant` | 1 | 1 | 0 | 0 | `exhausted` |
| `anyof-map-variant-anyof-value` `hoist_union_variant` | 7 | 6 | 1 | 0 | `exhausted` |
| `enum` `example_member` | 606 | 478 | 128 | 0 | `exhausted` |
| `format-int64` `bounded_example_literal` | 181 | 158 | 23 | 0 | `exhausted` |
| `oneof` `build_endpoint` | 306 | 210 | 96 | 0 | `exhausted` |
| `oneof` `hoist_error_body_types` | 306 | 210 | 96 | 0 | `exhausted` |
| `oneof-anyof-variant` `field_type_ref` | 14 | 1 | 13 | 0 | `exhausted` |
| `oneof-anyof-variant` `prop_type_ref` | 14 | 1 | 13 | 0 | `exhausted` |
| `oneof-discriminated-union` `nested_array_element` | 55 | 34 | 21 | 0 | `exhausted` |
| `property-oneof-residual` `untagged_inline_discriminator` | 96 | 78 | 18 | 0 | `exhausted` |
| `ref-pointer-undeclared-component-head` `discriminated_union` | 17 | 15 | 2 | 0 | `exhausted` |
| `ref-pointer-undeclared-component-head` `resolve_schema_pointer` | 17 | 15 | 2 | 0 | `exhausted` |
| `remote-document-local-pointer-resolved-against-root` | 316 | 147 | 168 | 1 | `search-incomplete`: its one executor differs |
| `remote-ref-at-use-site-inlined` | 316 | 147 | 168 | 1 | `search-incomplete`: its one executor differs |
| `schema-example-outside-enum` `example_matches_type_through` | 13 | 12 | 1 | 0 | `exhausted` |
| `type-single` `base_type_ref` | 761 | 603 | 158 | 0 | `exhausted` |

Each count is of census rows, so a document read under two identities counts twice. The counts include the three earlier `differs` rows re-read above. No row of these targets still reads `search-incomplete` or `unsettled`.

**The `allof` `prop_type_ref` executors.** No registrable one byte-matches the pair:

- 11 real-world executors differ from it: `57bc04923378` (AugustoMarcelo/mcuapi),
  `4fbb31b4d457` (hearthchain/node-jvm), `09465bcdf6ce` (wavesplatform/Waves),
  `97ef59ca8e5b` (pocketnetteam/bastyon-video), `6f90f61d7598` (triggerdotdev/trigger.dev),
  `8f4005a727bd` and `08b02606a14c` (freee/freee-mcp), and `e38935942578` and
  `ec733eac0c7c` (openmeterio/openmeter).
- 3 are refused by Fern at the pair. `68532ae0fec4` (pangeacyber/pangea-go):
  "PangeaResponseStatus is already declared in audit.yml". `45ede3c58075`
  (datacite/lupo): `fern check`, "Found 2 errors". `7bec3574e88c`
  (confluentinc/ccloud-sdk-go-v2): `fern check`, "Found 14 errors". Each log is in
  `screens/`.
- 3 are tooling resources by their path: `1d8adb143207` (EvoMaster), `479a98349c25` and
  `6481894358eb` (ChilliCream). All three differ.
- 2 byte-match but are not registrable. `eddb41c2a6e6` (jentic `maqqie.app`) has only the
  aggregation's grant (rulings a4 and a5). `f1daeff82cea` (StarCitizenWiki/API) declares
  `info.license` `MIT (code only)`, which limits the grant to code (ruling a6).

The 11 differing documents are recorded in
[`comparisons.tsv`](../../byte-match-ledger-measurements/comparisons.tsv), with their
causes in [`causes.tsv`](../../byte-match-ledger-measurements/causes.tsv) (ruling a6).
Whether crozier is fixed for them awaits the user (ruling a9), so the target stays
`search-incomplete` with no candidate outstanding.

**The remote-document features.** Of the 293 candidates each, eight name an
absolute-URL `$ref`. Seven are refused by crozier. The eighth,
`lqepoch/market-data-platform` (`de9197232b2e`, MIT), resolves commit-pinned
`raw.githubusercontent.com` pointers into `lqepoch/trading-core`'s
`BarsRequestV1` properties. Its pair tree differs on exactly these features: Fern
names each such reference by its pointer's last segment (`Adjustment`, `Symbol`),
and crozier inlines it under use-site names (`GetMarketBarsV1RequestAdjustment`,
`str`). Both features therefore stay `search-incomplete` with no candidate
outstanding (ruling a9). That document is in
[`comparisons.tsv`](../../byte-match-ledger-measurements/comparisons.tsv) as well.

**The two supplements.** `property-oneof-sole-string-enum-member`'s one generating
candidate, SpeziLLM (`c2e0800c8a18`), is already corpus row 7302 (`spezillm-openai`),
whose instrumented run executes the guard. Its verdict is therefore `registered:7302`.
`schema-example-null` has seven byte-matching declarers. Two were already recorded as
output-insensitive: rs-server (`a87710725b8b`) and Isaacus (`b650dd142971`). The other five
are Akkudoktor-EOS (`f15750dc42ad`), PrivateGPT (`4e828cf153c4`), DV-EOS (`1e6f231fdcbb`)
and two copies of Vercel's description, held by Lap-Platform/LAP (`671230cab236`) and
ballerina-platform/openapi-tools (`54c441966594`). Removing every null selected example
moves none of the seven's generated files, in either enum mode: 2, 9, 67, 2, 37, 12 and 12
of them, in the order named here. All seven removals were run at crozier `feb338fd6e` and
are recorded in [`removal-sensitivity.json`](removal-sensitivity.json) under each document's
SHA-256. So none witnesses the supplement's null argument absence, and the search is
`exhausted`.

## Closeout (2026-12-27)

The spec-pool pass above is the state before the fixes. Every document it records as
differing now matches the pair in both enum modes
([re-measure](../../byte-match-ledger-measurements/README.md#closeout-of-the-spec-pool-fixes-2026-12-27)),
so no verdict here waits on a fix decision any more:

- **`allof` `prop_type_ref`.** Corpus row 7313 `mcuapi` (`57bc04923378`) is registered and
  reaches the arm, and it byte-matches in both modes. The byte-match ledger credits it through
  [`registrations.tsv`](../../byte-match-ledger-measurements/registrations.tsv). The hand-written
  fixture `kiln-variant-trigger`, which this search admitted, is therefore
  [superseded](../../fern-measurements/superseded-fixtures/README.md), and the verdict above
  reads `registered:7313`.
- **`remote-document-local-pointer-resolved-against-root` and `remote-ref-at-use-site-inlined`
  are `exhausted`** (manager ruling a129). Every candidate is settled. The one executor,
  `lqepoch/market-data-platform` (`de9197232b2e`), matches the pair in both modes when crozier
  fetches its commit-pinned URLs, but it cannot be registered: a registered golden is replayed
  offline from committed copies, `corpus_sources.py prepare` rewrites each pinned URL to a
  local file, and crozier then takes its sibling-file path instead of these features
  (180 generated files from the URLs, 172 from the local copies). Both features keep durable
  tests that fetch over loopback HTTP: `remote_model_components_match_the_certified_fern_tree`
  and `spec_pool_naming_remote::a_fetched_component_the_root_also_declares_is_prefixed_with_its_pointer_segment`.

The [Fern screen of the downloaded specs](../../byte-match-ledger-measurements/README.md#tagged-unions-of-the-downloaded-specs-2026-12-29)
settled one more target on 2026-12-30: corpus row 7509 `valetudo-httpclient` (`ea0843a3f46e`)
reaches the **`anyof-allof-variant` `hoist_union_variant`** arm and byte-matches in both modes.
Its verdict above reads `registered:7509`, and the hand-written fixture `inline-anyof-variants`
no longer covers that arm.

## Handed-off differences

Earlier measured declarers are grouped by their original root cause in
[`known-declarers.tsv`](known-declarers.tsv), retaining the immutable revision
and digest for each. Their current handed-off status is recorded separately
from their historical difference. No claim that a repaired document still
differs is made. Documents still marked `differs` await residual repair;
`registration-incomplete` documents await their literals overlay/registration.
This continuation changes crozier's output for none of them.

New certified comparisons are grouped below and in
[`new-differences.tsv`](new-differences.tsv). Each group names its files and
links the complete comparison and normalized diff. Crozier output is unchanged.
There are no `default-matched` or `ruling-applied` output decisions here.

### array-ref-member-examples

`cloudfoundry/app-autoscaler:openapi/custom-metrics-api.openapi.yaml@311fe6e3b01ffb61380041dded0215dbc192345d`, SHA-256 `3a8dc3a8efd746de64254da9e8ef7b775f53e59ab6995f056499b42fba580b02`. Crozier uses the author-declared Metric name/value once; the reference writes two placeholder metrics. The source also has unretained sibling references, so it cannot be registered from its root alone.

Files: `README.md`, `reference.md`, `src/fern/custom_metrics_api_v1/client.py`. [Comparison](screens/3a8dc3a8efd746de64254da9e8ef7b775f53e59ab6995f056499b42fba580b02/compare.json).

### binary-upload-example-selection

`tryAGI/AssemblyAI:src/libs/AssemblyAI/openapi.yaml@2be14a9fa14e11f449acb92c863726cbf4641531`, SHA-256 `5316118a34875ed4c530f8450d02f8bafd3c324aeeb756d7806558c4323fa9f7`. The reference chooses an argument-free binary upload and supplies its worked call; crozier selects a different README endpoint and suppresses the upload example.

Files: `README.md`, `reference.md`, `src/fern/files/client.py`. [Comparison](screens/5316118a34875ed4c530f8450d02f8bafd3c324aeeb756d7806558c4323fa9f7/compare.json).

### crozier-refuses-heap-exhausted

`datamodel-code-generator/datamodel-code-generator:tests/data/openapi/openapi_discriminated_oneof_allof_cycle.json@34f144ff3569ef7525c1718a5d818841ed2cc43a`, SHA-256 `d0b3d3045ec6f2daf170dd33f727a8bbfba87975047c95002b5d75aabe381f3f`. The certified pair emits the cyclic models; crozier refuses at components/schemas/X.

Files: `no crozier SDK`. [Comparison](screens/d0b3d3045ec6f2daf170dd33f727a8bbfba87975047c95002b5d75aabe381f3f/compare.json).

### crozier-refuses-response-header-parameter-ref

`softwaremill/tapir:openapi-codegen/sbt-plugin/src/sbt-test/sbt-openapi-codegen/oneOf-json-roundtrip_jsoniter/swagger.yaml@918a0741732024e974c91ffb9dbebf6fbfffdd1e`, SHA-256 `ecbf8491bee63100c41c6ffb32e819c86da3f4a858f2beda8c2702d8f399d5a7`. The reference generates while crozier refuses a response Header Object reference into components.parameters.

Files: `no crozier SDK`. [Comparison](screens/ecbf8491bee63100c41c6ffb32e819c86da3f4a858f2beda8c2702d8f399d5a7/compare.json).

### crozier-yaml-consecutive-comment-budget

`DigitaleDeltaOrg/DigitaleDelta.ToolKit.V3:DigitaleDelta.DdApiV3ToolKit/Templates/openapi.yaml@2a4659109db553e2e04904c6f76a46e7046ac919`, SHA-256 `7fb738ffc97517935449bf53db9b54243f5a052fecb560782340bbe1a43d8b13`. The certified pair emits 92 files. Crozier refuses the YAML at a commented OAuth block: too many consecutive comments before resolving collection entry. Compare exits 4 before byte comparison, so this is a document-boundary difference, not an observed file mismatch.

Files: `no crozier SDK`. [Comparison](screens/7fb738ffc97517935449bf53db9b54243f5a052fecb560782340bbe1a43d8b13/compare.json).

### declared-map-example-vs-placeholder

`the-momentum/open-wearables:docs/openapi.json@b47932b53282cedbb720880466b7ebed8f3897c6`, SHA-256 `a4fdbfae93113a7d47ad4b3467920e33fc4916d05f03cbbf4b5b24380e2be74f`. Crozier uses the author-declared providers map; the reference writes a key/True placeholder map.

Files: `reference.md`, `src/fern/internal_providers/client.py`. [Comparison](screens/a4fdbfae93113a7d47ad4b3467920e33fc4916d05f03cbbf4b5b24380e2be74f/compare.json).

### example-optional-members

`the-momentum/open-wearables:docs/openapi.json@b47932b53282cedbb720880466b7ebed8f3897c6`, SHA-256 `a4fdbfae93113a7d47ad4b3467920e33fc4916d05f03cbbf4b5b24380e2be74f`. The reference includes optional worked-call arguments and their imports; crozier omits them. The existing minimal-worked-call ruling applies to later repair.

Files: `reference.md`, `src/fern/external_health_scores/client.py`, `src/fern/external_mobile_sdk/client.py`, `src/fern/external_summaries/client.py`. [Comparison](screens/a4fdbfae93113a7d47ad4b3467920e33fc4916d05f03cbbf4b5b24380e2be74f/compare.json).

### falsy-property-example

`cloudfoundry/app-autoscaler:openapi/custom-metrics-api.openapi.yaml@311fe6e3b01ffb61380041dded0215dbc192345d`, SHA-256 `3a8dc3a8efd746de64254da9e8ef7b775f53e59ab6995f056499b42fba580b02`. The integer property example 0 is preserved by crozier; the reference writes a placeholder. Existing ruling falsy-property-example governs a later repair, not a new output change here.

Files: `README.md`, `reference.md`, `src/fern/custom_metrics_api_v1/client.py`. [Comparison](screens/3a8dc3a8efd746de64254da9e8ef7b775f53e59ab6995f056499b42fba580b02/compare.json).

### geojson-discriminator-wrapper-and-parent-model

`KORTxyz/ogcapi-gpkg:src/openapi.yaml@94b48d9400e77bc6db147a358d176707f6548e1d`, SHA-256 `7aa3e80e307f90e9c95b404bacb8e78bb4e63ff5d1aa6dd379d658be990a380c`. The reference wraps PointGeoJson as a variant value and retains its enum/discriminant; crozier flattens coordinates and removes the parent discriminant enum. Reference worked examples contain point=, fragments.

Files: `README.md`, `reference.md`, `src/fern/__init__.py`, `src/fern/features/client.py`, `src/fern/types/__init__.py`, `src/fern/types/geometry_geo_json.py`, `src/fern/types/point_geo_json.py`, `src/fern/types/point_geo_json_type.py`. [Comparison](screens/7aa3e80e307f90e9c95b404bacb8e78bb4e63ff5d1aa6dd379d658be990a380c/compare.json).

### nested-null-union-lowering

`chloepriceless/DV-EOS:openapi.json@e2fca78146c468f1ef4a4b540ebe608c11ad47c2`, SHA-256 `1e6f231fdcbbcde28d8665e4c3d6977c5b3fc6427300bdb0f7469edd6557dec9`. Crozier preserves an extra Any union arm and loses optionality of nested list items where the reference drops the null arm and marks the item optional.

Files: `src/fern/prediction/types/fastapi_prediction_import_provider_v1prediction_import_provider_id_put_request_body.py`, `src/fern/types/pydantic_date_time_data_value.py`, `src/fern/types/pydantic_date_time_data_value_one_item.py`. [Comparison](screens/1e6f231fdcbbcde28d8665e4c3d6977c5b3fc6427300bdb0f7469edd6557dec9/compare.json).

### nullable-type-array-datetime-override

`tryAGI/AssemblyAI:src/libs/AssemblyAI/openapi.yaml@2be14a9fa14e11f449acb92c863726cbf4641531`, SHA-256 `5316118a34875ed4c530f8450d02f8bafd3c324aeeb756d7806558c4323fa9f7`. The nullable string type array with x-fern-type optional<datetime> is str in crozier and datetime in the reference.

Files: `src/fern/transcripts/types/transcript_list_item.py`. [Comparison](screens/5316118a34875ed4c530f8450d02f8bafd3c324aeeb756d7806558c4323fa9f7/compare.json).

### nullable-worked-call-object-values

`chloepriceless/DV-EOS:openapi.json@e2fca78146c468f1ef4a4b540ebe608c11ad47c2`, SHA-256 `1e6f231fdcbbcde28d8665e4c3d6977c5b3fc6427300bdb0f7469edd6557dec9`. The reference builds nullable object argument examples; crozier omits those arguments in client snippets and writes None in reference.md.

Files: `reference.md`, `src/fern/optimize/client.py`. [Comparison](screens/1e6f231fdcbbcde28d8665e4c3d6977c5b3fc6427300bdb0f7469edd6557dec9/compare.json).

### optional-json-body-content-type

`agent-infra/sandbox:website/docs/public/v1/openapi.json@7f1afaf8d82bd30531a19caeb1a24dfebbc97d8c`, SHA-256 `8d9a8ecdca11217c65d4fe8ad30e711d1d3d514598a0c8e2fd73bcd81fa7da6e`. Crozier emits an application/json header that the reference omits for the optional RestartRequest body.

Files: `src/fern/browser/raw_client.py`. [Comparison](screens/8d9a8ecdca11217c65d4fe8ad30e711d1d3d514598a0c8e2fd73bcd81fa7da6e/compare.json).

`tryAGI/AssemblyAI:src/libs/AssemblyAI/openapi.yaml@2be14a9fa14e11f449acb92c863726cbf4641531`, SHA-256 `5316118a34875ed4c530f8450d02f8bafd3c324aeeb756d7806558c4323fa9f7`. Crozier emits an application/json header that the certified pair omits on the optional request body.

Files: `src/fern/transcripts/raw_client.py`. [Comparison](screens/5316118a34875ed4c530f8450d02f8bafd3c324aeeb756d7806558c4323fa9f7/compare.json).

### ref-description-propagation

`KORTxyz/ogcapi-gpkg:src/openapi.yaml@94b48d9400e77bc6db147a358d176707f6548e1d`, SHA-256 `7aa3e80e307f90e9c95b404bacb8e78bb4e63ff5d1aa6dd379d658be990a380c`. Descriptions propagate differently through enum references and the propertiesSchema reference/hoist.

Files: `src/fern/types/geospatial_data.py`, `src/fern/types/geospatial_data_properties_schema.py`, `src/fern/types/tile_set.py`. [Comparison](screens/7aa3e80e307f90e9c95b404bacb8e78bb4e63ff5d1aa6dd379d658be990a380c/compare.json).

### reference-tag-heading-case

`agent-infra/sandbox:website/docs/public/v1/openapi.json@7f1afaf8d82bd30531a19caeb1a24dfebbc97d8c`, SHA-256 `8d9a8ecdca11217c65d4fe8ad30e711d1d3d514598a0c8e2fd73bcd81fa7da6e`. The certified pair capitalizes group headings such as Sandbox; crozier keeps sandbox.

Files: `reference.md`. [Comparison](screens/8d9a8ecdca11217c65d4fe8ad30e711d1d3d514598a0c8e2fd73bcd81fa7da6e/compare.json).

### root-alias-body-serialization

`chloepriceless/DV-EOS:openapi.json@e2fca78146c468f1ef4a4b540ebe608c11ad47c2`, SHA-256 `1e6f231fdcbbcde28d8665e4c3d6977c5b3fc6427300bdb0f7469edd6557dec9`. The reference converts and respects annotation metadata for PydanticDateTimeData; crozier sends the request value directly.

Files: `src/fern/measurement/raw_client.py`. [Comparison](screens/1e6f231fdcbbcde28d8665e4c3d6977c5b3fc6427300bdb0f7469edd6557dec9/compare.json).


## Reach carry audit

[`carry-audit.json`](carry-audit.json) is the earlier session's store join, kept as
history. It is superseded: after the merge of this base, `census-repin` measured the
whole tree fully (Cargo.lock had moved), so no carried entry stands behind the reach
cells now committed. The five promoted rows each reach every handling site they declare.

## Verification

The final verification record is retained in `verification.txt`.
