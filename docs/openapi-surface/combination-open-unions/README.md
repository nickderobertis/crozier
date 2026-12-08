# Open combination union measurements

This record holds the failed-union measurements of `open` combinations under the
manager's failed-union amendment of 2026-11-04: a combination whose complete
executed-region sets within its audited functions differ between the combined
run and the union of the single-feature runs, so that it is neither independent
nor proven at an interaction branch.

**No combination is recorded here today**: [`evidence.json`](evidence.json)
holds an empty list. Both rows measured here before are settled:

| key | settled as | where |
|---|---|---|
| `combo-allof-schema-example` | interaction | its arm and controls are in `INTERACTION_ARMS` (`tools/surface-reach/tests/handwritten_reach_test.py`) and its audit row in [`combination-cooccurrence.tsv`](../combination-cooccurrence.tsv) |
| `combo-annotated-ref-property-example` | independent | the three documents of [`combination-independence.toml`](../combination-independence.toml), [`annotated-ref-property-example-{first,second,both}`](../../fern-measurements/schema-independence/README.md#further-independent-combinations) |

## Why the annotated-reference union failed here and holds there

The three documents this record held for `combo-annotated-ref-property-example`
were a `first` declaring the annotation without an example, a `second` declaring
an example without the annotation, and a `both` declaring only their
conjunction. The combined run executed no region of its own (0 both-only), but
42 regions of the single-feature runs were missing from it: the `both` document
held neither single feature on its own, so it never reached the scaffolding an
unexampled annotated reference or an exampled plain property runs. That
difference measured the documents, not the handling.

The independence documents put each single feature beside the conjunction in
the `both` document, as the settled `combo-annotated-ref-to-nullable-target`
proof does, so the union test compares like with like: the combined run then
executes exactly the union of the single-feature runs' regions in the audited
handlers, in both enum modes, and each document byte-matches its freshly
generated certified tree. The superseded three documents are removed.

## Reading a record

A region is `[path::function, [start line, start column, end line, end column]]`.
Lines are one-based relative to the named function's first source line; columns
retain LLVM's one-based positions, which keeps a record stable when unrelated
functions move. `both_only` is the combined run minus the union of the
single-feature runs; `singles_only` is the reverse difference.

`CooccurrenceOpenUnionTest` in `tools/surface-reach/tests/handwritten_reach_test.py`
validates each quoted source operand, each control's declarations and the exact
recorded region differences of every record, and requires the set of records to
equal the `open` audit rows citing this file. Run it under the host's
instrumented-measurement lock. `CROZIER_UPDATE_OPEN_UNIONS=1` refreshes only the
derived region lists; the unchanged union inequality must still hold.

## Bounded search state

The [bounded search](../witness-search-schema-interactions/README.md) read the
retained populations for the annotated-reference row while it was open, and
this record's `census.tsv.gz` is its exact subset for that row, preserving every
candidate and reason as screened then. It is kept as that search's record; the
row no longer depends on it.
