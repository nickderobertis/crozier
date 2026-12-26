# Spec-pool search causes outside the groups: resolutions and comparison evidence

Evidence for the `spec-pool-fixes-search-causes` node: the two root causes the
spec-pool witness search's final screen found that no other group owns (3 rows
over 3 document hashes), and the comparisons run at `ed6873b8fd`, the merge with
the `union-nullable` group's fixes, against the Fern CLI 5.216.0 /
fern-python-sdk 5.42.0 certified pair. This is a point-in-time record, and
nothing re-runs it. No file here holds Fern output.

## Causes and resolutions

Both were fixed in `05b7af711b`. Neither needed a departure, so
`tests/fixtures/departures-ledger.tsv` is unchanged. The journeys are in
`crates/crozier-e2e/tests/e2e/spec_pool_search_causes.rs`.

| Cause | Documents | Resolution | e2e journey |
|---|---|---|---|
| `path-param-ref-schema-example-dropped-without-pattern` | NWS with its path patterns removed (`61fc2aaff7e8`) | matches the pair | `a_path_component_s_example_is_passed_beside_a_body_fern_reads_as_none` |
| `anonymous-operations-make-header-key-optional` | vibe (`6778053ee88d`, `ac08cff64a16`) | matches the pair | `a_header_key_stays_required_beside_anonymous_operations` |

**The path example.** The cause was not the `$ref`, nor the missing `pattern`.
`get_taf` answers `application/vnd.wmo.iwxxm+xml` with `schema: {}`. Fern's
importer, as read in the 5.216.0 CLI bundle, declines to example an operation
whose success body is text or a file, but reads a body that is none of JSON,
text, a stream or a file as no response at all, whatever schema it declares, so
it still examples the operation from the parameters' components. crozier did so
only where the media type declared no schema. With a `pattern`, the value came
out right only because the repair of the placeholder it rejects picked the same
example. The rule is in `fern_imports_no_endpoint_example` (`src/ir.rs`). A
broader rule, passing a referenced component's example in the fallback itself,
was tried and dropped: the bundle's fallback reads no component example.

**The header key.** A root `security` that is non-empty, even the anonymous
`[{}]`, keeps a header `apiKey` required beside operations declaring
`security: []` (`auth_model`, `src/ir.rs`). An empty root list still makes it
optional.

## Spec-pool document comparisons ([`compare-runs.tsv`](compare-runs.tsv))

`crozier compare` of each document in both enum modes against its certified
tree, with the config the [`multipart-misc`](../multipart-misc/README.md)
record shows. All six runs report `matched` (exit 0): no file differs except by
catalogued departures. The vibe runs apply as many departures as
`comparisons.tsv` recorded before the fix.

At the same merge, the 11 documents of the
[`union-nullable`](../union-nullable/README.md) record were compared again in
both modes. All 22 runs report `matched` (exit 0), including the twelve that record
shows as `mismatched` on causes other groups have since fixed.

## Goldens ([`goldens.tsv`](goldens.tsv))

Every `*_matches_fern_output` gate passed (437), as did
`overlay_goldens_match_fern_output` and `handwritten_fixtures_match_fern_goldens`.

Before that merge, the generator without and with the change (`05b7af711b`) was
also run in `python-enums` mode over every document of the pair's certified-tree store that the spec pool
holds, plus the control above (206): only this group's three moved. 7 are
refused by both.
