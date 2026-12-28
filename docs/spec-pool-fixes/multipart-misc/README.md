# Spec-pool `multipart-misc` group: resolutions and comparison evidence

Evidence for the `spec-pool-fixes-multipart-misc` node: the fourteen root
causes the spec-pool witness search filed under multipart and form bodies,
imports, XML tests, query typing and the remaining cases (26 rows over 9
document hashes), each cause's resolution, and the comparisons run at
`bec0cbe416` (the merge of `main` at `16b9cc71e1`, which carries the `allof`,
`examples`, `naming-remote` and `cortexware` groups' fixes; Fern CLI 5.216.0 /
fern-python-sdk 5.42.0 certified pair). This is a point-in-time record, and
nothing re-runs it. No file here holds Fern output: diffs were read and
discarded, and only paths, line numbers, counts and attributions are kept.

## Causes and resolutions

Every cause was fixed in `b27d80dfd9`. The later commits up to `7e21c5edf3`
kept the reach records and existing tests consistent with those fixes. Each
journey is in `crates/crozier-e2e/tests/e2e/spec_pool_multipart_misc.rs`. No
departure was catalogued, so `tests/fixtures/departures-ledger.tsv` is
unchanged by this group.

| Cause | Documents | Resolution | e2e journey |
|---|---|---|---|
| `query-array-items-ref-to-parameter-object` | Waves | known Fern bug, matched (`docs/matching.md`, "Query array items that `$ref` a Parameter Object") | `query_array_items_naming_a_parameter_object_are_text` |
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

Each run is `crozier compare` (`e2e` profile build of the head tree) of one pool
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

The eight trigger.dev and OpenMeter runs report `matched` (exit 0): both
documents, in both modes, equal the pair's output apart from catalogued
departures. The other ten report `mismatched` (exit 3) on causes the
`union-nullable` group owns. No run has a file only in the reference.

**Hunk attribution ([`hunks.tsv`](hunks.tsv)).** Every hunk of every
differing file (358), plus every crozier-only file (16), is listed with its
reference and crozier line and its owning cause. An earlier run at `4d99b2bac7`
attributed each hunk by the shape of its changed lines, read by hand. Every
hunk left at this head has the file, reference line and size of one attributed
then, so it keeps that owner; none is new. All 374 belong to five
`union-nullable` causes, and none to a `multipart-misc` cause.

**Per cause ([`causes.tsv`](causes.tsv)).** For each cause, in each of its
document/mode runs, the files its row names that still differ, and the owners
of every hunk in them. Nothing its row names still differs for any Waves,
trigger.dev or OpenMeter cause, nor for PeerTube's
`described-allof-scalar-ref-multipart-part-json-encoded` and
`xml-test-prefixed-child-name-undeclared`. Where a named file still differs:

- PeerTube `reference.md`, `video/raw_client.py`, `video_comments/raw_client.py`,
  `videos/client.py`: the path-parameter conversion
  (`union-nullable:path-union-uuid-member-lowered-str-converted`) and the hoisted
  `AddVideoPlaylistVideoRequestVideoId*` models
  (`union-nullable:union-member-described-allof-scalar-ref-hoisted-model`).
- freee `periodic_sales/*` (outside the list methods the row names): the hoisted
  `*_on_rule` models (`union-nullable:nullable-sole-allof-ref-property-hoisted`).

## Goldens ([`goldens.tsv`](goldens.tsv))

Every golden gate, at that head all 437 `*_matches_fern_output` tests (a superset
of the goldens the change can reach), was run on the head tree with
`cargo nextest run --locked --cargo-profile e2e -p crozier-e2e`, together with
the overlay goldens and this group's journeys (`449 tests run: 449 passed`).
Each gate compares crozier's output against its committed certified-pair golden,
apart from its catalogued departures, so each `ok` in `goldens.tsv` means
byte-identical output apart from those departures.
