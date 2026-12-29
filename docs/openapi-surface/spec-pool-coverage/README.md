<!-- Written by tools/surface-census/spec-pool-coverage.py; `just spec-pool-coverage` rewrites it. -->
# What the downloaded specs exercise that no golden did

3306 real specs were downloaded in the search for examples of 15 feature
combinations and left untested. This record says of each whether it exercises
anything no golden of corpus rows up to 7313 does, and which goldens hold it now.
`just spec-pool-coverage` takes it again from the stored specs, with no Fern run.

An item is new when no golden of those rows has it. There are three kinds:

- a **feature**: a selector of the [census](../../openapi-surface-coverage.md), or one of
  the [combinations](../combinations.md) it tracks;
- a **pair**: two features on one object of the spec (one schema, operation or parameter);
- a **generator path**: a region of `src/ir.rs`, `src/emit.rs`, `src/refs.rs`,
  `src/openapi.rs` or `src/naming.rs` that runs when crozier generates the spec in
  either enum mode. Regions move with every edit, so `specs.tsv` counts them and
  nothing lists them.

Vendor `x-` extensions other than Fern's and crozier's, and custom `format`, `type` and
`scheme` values, are not features.

`combo-tag-only-operation-id` has no example among these specs.

## The specs

| Answer | Specs |
|---|---|
| `nothing-new` | 1043 |
| `new` | 813 |
| `refused` | 1296 |
| `represented` | 154 |

745 of the `new` specs still have an item no golden holds, and 560 specs take a new
generator path.

[`specs.tsv`](specs.tsv) has one row per spec:

- `answer`: `new` or `nothing-new` for a spec crozier generates; `refused` for one it
  refuses; `represented` for a refused release copy of an API whose generator paths were
  read on another copy, which `detail` names.
- `crozier`: `generates`, or the class it refuses the spec with.
- `new_features`, `new_pairs`, `new_paths`: how many new items the spec exercises. Empty
  for a refused spec; a represented one has no path count.
- `held_by`: the goldens that together exercise every new item a golden holds.
- `detail`: why the other new items have no golden, or what Fern does with a refused spec.

## The new features and pairs

| Held by | Features | Pairs |
|---|---|---|
| a golden | 1 | 41 |
| `catalog-goldens` | 2 | 174 |
| `comparison-rules` | 0 | 23 |
| `example-calls` | 0 | 6 |
| `example-values` | 0 | 15 |
| `matching-goldens` | 0 | 176 |
| `merged-schemas` | 0 | 17 |
| `names-imports-docs` | 2 | 28 |
| `property-types` | 2 | 20 |
| `request-bodies-sent` | 0 | 8 |
| `request-bodies-typed` | 0 | 7 |
| `request-call-details` | 0 | 14 |
| `unions-in-parameters-and-errors` | 1 | 14 |
| `unions-with-inheritance` | 0 | 4 |
| no golden can, or none is planned | 2 | 165 |
| **all** | 10 | 712 |

[`items.tsv`](items.tsv) has one row per new feature or pair, with either the `golden`
that exercises it or the `reason` none does: the task that registers a spec with it, or
what Fern does with every spec that has it.

## What is kept by hand

- [`fern-verdicts.tsv`](fern-verdicts.tsv): what Fern CLI 5.216.0 with fern-python-sdk
  5.42.0 did with each of these specs it was run on (`fern`), its diagnostic (`said`),
  and the `task` that registers the spec as a golden.
- [`release-copies.tsv`](release-copies.tsv): each release copy whose paths were not
  read, and the copy they were read on (`read_on`).

Which specs the record covers is `specs.tsv`'s own `sha256` and `document` columns: the
`unsettled` rows of the [population's settlement](../witness-search-combination-populations/settlement.tsv)
at crozier `d797624487`, whose outcomes have moved since.
