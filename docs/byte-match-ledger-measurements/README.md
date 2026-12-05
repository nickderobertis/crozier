# Byte-match gap measurements at the certified pair (spike, 2026-12-01)

These are the measurements the gap-ledger spike made, kept as records so that
every ledger row derived from them cites the record that holds its
measurement. `tools/surface-census/byte-match-ledger.py` reads them. They are
point-in-time: they describe crozier `main` at `99b13e932e` (v0.0.180, built
with `cargo build --release`) against the certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0 (`assets/scaffolding/metadata.json`), on 2026-12-01.
No script in this repository rebuilds them. A later generator change makes a
row stale, so `closeout` re-measures before it lands the ledger.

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
| [`example-combination-controls.tsv`](example-combination-controls.tsv) | control | before/after removal controls of the open example combinations |
| [`fern-generations.tsv`](fern-generations.tsv) | Fern generation | every Fern generation the spike ran, with its exit, UTC window, generation time and lock wait |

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

## Witness 60cc3990

`causes.tsv` row `example-value:60cc39900828` and the `60cc3990…` row of
`comparisons.tsv`: `crozier compare` against the cached pair tree mismatched
3 of 121 files with 20 departures applied. Both sides' values validate
against their schemas.

## Example-combination controls

For each open combination whose seam is `examples`, the witness was compared
unperturbed (`before`), then with every `example` at the combination's anchors
removed (`after`). Every control matches except mockserver's `after`, which
is a measurement artifact: the lane's Fern run never copied the document's
fragment-less relative `$ref` sibling, because `RELATIVE_REF` in
`tools/fern-goldens/fern-references.py` requires a `#`, so the pair typed
three fields `Any`. The same bytes against a plain `fern generate` tree
(`after-mock2`) differ only in `.fern/metadata.json`. Fern's own
`rc-mockserver-before` run passed the 900 s bound, so the `before` mockserver
comparison is against the registered golden's tree.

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
