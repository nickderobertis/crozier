# Spec-pool `multipart-misc` group: resolutions and comparison evidence

Evidence for the `spec-pool-fixes-multipart-misc` node: the fourteen root
causes the spec-pool witness search filed under multipart and form bodies,
imports, XML tests, query typing and the remaining cases (26 rows over 9
document hashes), each cause's resolution, and the comparisons run at
generator head `4d99b2bac7` (the merge of `main` at `db8d357b54` plus its census
repin; Fern CLI 5.216.0 / fern-python-sdk 5.42.0 certified pair). This is a
point-in-time record, and nothing re-runs it. No file here holds Fern output:
diffs were read and discarded, and only paths, line numbers, counts and
attributions are kept.

**Re-run at `f06d79865e`** (after `main` was merged in at `cc78f95c07` and
`d560e89e5a`, which left this group's `src/` and `crates/` patch over `main`
unchanged): the 18 compares, with the same config and release build, gave the
same per-run counts as [`compare-runs.tsv`](compare-runs.tsv). They gave the
same 684 attributed hunks and crozier-only files as [`hunks.tsv`](hunks.tsv),
with none new, none gone, and none owned by a `multipart-misc` cause. All 436
golden gates gave the same results as [`goldens.tsv`](goldens.tsv) (`436
passed; 0 failed`). The tables below therefore stand for both commits.

**Re-run again at `31a3cd1ae0`** (the merge of `main` at `f85043c3bd`, whose
only `src/` change is the Cortexware empty-object example rule in
`src/emit.rs`): the 18 compares, with the same config, gave the same per-run
counts and the same 684 rows as [`hunks.tsv`](hunks.tsv), with none new and none
gone. `nx run crozier-e2e:test-goldens` passed all 437 golden gates: the 436
above and `zoernert_vsi_matches_fern_output`, which `main` registered since and
which is added to [`goldens.tsv`](goldens.tsv). Both runs used the `e2e` build
profile rather than the release one.

## Causes and resolutions

Every cause was fixed in `b27d80dfd9`. The later commits up to `7e21c5edf3`
kept the reach records and existing tests consistent with those fixes. Each
journey is in `crates/crozier-e2e/tests/e2e/spec_pool_multipart_misc.rs`. No
departure was catalogued, so `tests/fixtures/departures-ledger.tsv` is
unchanged by this group.

| Cause | Documents | Resolution | e2e journey |
|---|---|---|---|
| `query-array-items-ref-to-parameter-object` | Waves | matches the pair | `query_array_items_naming_a_parameter_object_are_text` |
| `sequence-property-schema-typed-optional-any` | Waves | matches the pair | `a_required_property_written_as_a_sequence_is_typed_any` |
| `form-union-body-required-undeclared-optional` | PeerTube | matches the pair | `an_undeclared_required_urlencoded_union_body_is_required` |
| `property-pointer-to-bare-ref-keeps-alias` | PeerTube | matches the pair | `a_pointer_to_a_bare_scalar_reference_is_the_scalar_itself` |
| `multipart-allof-ref-parent-body-fields-dropped` | PeerTube | known Fern bug, matched (only the inline members' parts are sent); not an unambiguous defect with an easy fix, so no departure | `a_multipart_allof_beside_a_parent_sends_only_the_inline_members_parts` |
| `typeless-object-multipart-part-not-json-encoded` | PeerTube | matches the pair | `multipart_parts_encode_by_their_resolved_shape` |
| `described-allof-scalar-ref-multipart-part-json-encoded` | PeerTube | matches the pair | `multipart_parts_encode_by_their_resolved_shape` |
| `xml-test-prefixed-child-name-undeclared` | PeerTube | matches the pair | `an_xml_child_named_with_an_undeclared_prefix_is_not_sampled` |
| `query-param-allof-refs-model-not-hoisted` | trigger.dev | matches the pair | `query_parameters_type_as_the_pair_does` |
| `types-init-errors-first` | trigger.dev | absorbed by the hoisting fix above (the hoisted model restores the order) | `query_parameters_type_as_the_pair_does` |
| `errors-tag-client-sibling-error-imports` | trigger.dev | matches the pair | `an_errors_group_imports_its_exceptions_as_siblings` |
| `resource-envelope-content-type-overreach` | OpenMeter | matches the pair | `a_mostly_read_only_body_echoed_back_drops_its_content_type` |
| `query-map-of-array-value-list-not-sequence` | OpenMeter | matches the pair | `query_parameters_type_as_the_pair_does` |
| `query-allof-ref-array-alias-not-exploded` | freee | matches the pair | `query_parameters_type_as_the_pair_does` |

## Spec-pool document comparisons ([`compare-runs.tsv`](compare-runs.tsv))

Each run is `crozier compare` (release build of the head tree) of one pool
document (`~/.cache/crozier/spec-pool/trees/<sha>/tree/<spec>`) in one mode
against its certified tree
`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/<sha>/<mode>/tree`,
with this config:

```yaml
reference:
  command: cp -R '<certified tree>/.' "$CROZIER_REFERENCE_OUTPUT"
generators:
  python:
    spec: ./openapi.<ext>
    output: ./out
    enum-type: python-enums        # or literals
    package-name: fern
    project-name: default_package_name
```

Every run reports `Totals: 0 matched, 1 mismatched, 0 could not check`
(exit 3), because the `examples` and `union-nullable` groups own causes in
the same documents. No run has a file only in the reference.

**Hunk attribution ([`hunks.tsv`](hunks.tsv)).** Every hunk of every
differing file in all 18 runs (668 hunks), plus every crozier-only file (16),
is listed with its reference and crozier line and its owning cause. A hunk was
assigned to a cause only when every changed line in it has that cause's shape
(the values and identifiers its row in the spec-pool group file names). Each
assignment was also read by hand. None was assigned to a `multipart-misc`
cause, and none is left unassigned or ambiguous.

**Per cause ([`causes.tsv`](causes.tsv)).** For each cause, in each of its
document/mode runs, the files its row names that still differ, and the owners
of every hunk in them:

- Seven causes' named files no longer differ at all:
  `sequence-property-schema-typed-optional-any`,
  `described-allof-scalar-ref-multipart-part-json-encoded`,
  `xml-test-prefixed-child-name-undeclared`,
  `errors-tag-client-sibling-error-imports`, `types-init-errors-first`,
  `resource-envelope-content-type-overreach`, and Waves' `transactions` files
  for `query-array-items-ref-to-parameter-object`.
- Where a named file still differs, every hunk in it belongs to another
  group's cause:
  - Waves `reference.md`: one hunk per mode, the `asset=` example
    (`examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised`).
  - PeerTube `reference.md`, `video/*`, `video_comments/raw_client.py`,
    `video_playlists/client.py`, `videos/client.py`: four causes own every
    hunk. Two are `examples` causes: the `*_one_of` worked-call arguments
    (`query-oneof-first-ref-member-example`) and the `video_id`/`video_ids`
    example values (`described-allof-scalar-ref-example-lost`). Two are
    `union-nullable` causes: the path-parameter conversion and its import
    (`path-union-uuid-member-lowered-str-converted`), and the hoisted
    `AddVideoPlaylistVideoRequestVideoId*` models
    (`union-member-described-allof-scalar-ref-hoisted-model`).
  - trigger.dev `reference.md`, `runs/client.py`: the `tags=` example
    (`examples:ref-union-first-ref-member-example`). The hoisted filter model
    is no longer missing.
  - OpenMeter `product_catalog/client.py`: the `price=` worked-example blocks
    and their imports
    (`examples:required-nullable-allof-ref-object-example-used`).
  - freee `periodic_sales/*` (outside the list methods the row names): the
    hoisted `*_on_rule` models
    (`union-nullable:nullable-sole-allof-ref-property-hoisted`). freee's
    `sales_schedules` files and `reference.md` match.

## Goldens ([`goldens.tsv`](goldens.tsv))

Every golden gate, at that head all 436 `*_matches_fern_output` tests (a superset
of the goldens the change can reach), was run on the head tree with
`cargo test --locked -p crozier-e2e --test e2e -- matches_fern_output`
(`test result: ok. 436 passed; 0 failed`). Each gate compares crozier's output
against its committed certified-pair golden, apart from its catalogued
departures. Every registered corpus has an empty `unmatched` list (440 of
440), so each `ok` means byte-identical output apart from those departures.
`goldens.tsv` holds each test's individual result. The full census
re-measurement of the merge commit (`just census-repin`: 436 golden tests and
43 fixtures run, 0 carried) also succeeded over the same tree.
