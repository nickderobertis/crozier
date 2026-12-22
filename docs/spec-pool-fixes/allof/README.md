# Spec-pool `allof` group: resolutions and comparison evidence

Evidence for the `spec-pool-fixes-allof` node: the nine allOf root causes the
spec-pool witness search found (16 rows over 8 document hashes, 7 source
documents), each cause's resolution, and the comparisons run at generator head
`7777ccd395` (Fern CLI 5.216.0 / fern-python-sdk 5.42.0 certified pair). It is
a point-in-time record: nothing re-runs it. No file here holds Fern output;
diffs were read and discarded, and only paths, line numbers, counts and
attributions are kept.

## Causes and resolutions

| # | Cause (rows) | Resolution | Commit | e2e test (`crates/crozier-e2e/tests/e2e/spec_pool_allof.rs`) |
|---|---|---|---|---|
| 1 | `single-ref-allof-error-body-not-unified` (Waves) | matches the pair | `08b066763e` | `a_single_ref_allof_error_body_types_the_class_with_its_component`, `an_error_body_extending_its_ref_keeps_its_own_hoisted_body` |
| 2 | `allof-parent-readonly-body-fields-kept` (PeerTube x2) | matches the pair | `08b066763e`, `25cf8d8c8e` | `an_inlined_allof_parent_drops_its_read_only_fields_from_the_request` |
| 3 | `sole-inline-allof-member-description-over-own` (OpenMeter x2) | matches the pair | `08b066763e` | `a_sole_inline_allof_element_documents_the_model_over_its_own_description` |
| 4 | `required-allof-ref-to-nullable-component-not-optional` (freee x2) | matches the pair | `08b066763e` | `a_required_sole_allof_ref_to_a_nullable_component_is_optional` |
| 5 | `allof-required-only-object-member-drops-body` (freee x2) | matches the pair | `b2a28b9c2d` | `a_required_only_allof_member_keeps_the_method_and_its_client` |
| 6 | `allof-object-ref-with-union-ref-body-unresolved` (freee x2) | known Fern bug, matched (`docs/matching.md`, "Bodies composing a union parent"); not an easy fix, so no departure | `b2a28b9c2d` | `a_union_allof_parent_lends_the_body_nothing` |
| 7 | `allof-body-overridden-parent-field-order` (freee x2) | matches the pair | `b2a28b9c2d` | `an_overridden_allof_parent_is_laid_out_after_the_bodys_own_fields` |
| 8 | `union-variant-flattened-allof-ignores-member-required-promotion` (freee x2) | matches the pair | `b2a28b9c2d` | `a_mapped_variant_takes_the_required_promotion_its_model_declares` |
| 9 | `allof-scalar-ref-annotation-description-source` (lqepoch) | matches the pair | `b2a28b9c2d`, `59d3cf93e7` | `an_annotated_scalar_allof_is_documented_by_its_target`, `an_any_of_constrained_scalar_allof_is_documented_by_its_target` |

No departure was catalogued for this group; `tests/fixtures/departures-ledger.tsv`
is unchanged by it. Commit `7777ccd395` pins the `spec_pool_allof` cases in
`tools/ci/suite-cases/pins/crozier-e2e-test.txt`.

## Spec-pool document comparisons

Each run is `crozier compare` (release build of `7777ccd395`) of one pool
document in one mode against its certified pair tree
`~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/<sha>/<mode>/tree`,
with the corpus naming. The config each run used:

```yaml
reference:
  command: cp -R '<certified tree>/.' "$CROZIER_REFERENCE_OUTPUT"
generators:
  python:
    spec: ./openapi.<ext>          # the pool document, copied from ~/.cache/crozier/spec-pool
    output: ./out
    enum-type: python-enums        # or literals
    package-name: fern
    project-name: default_package_name
```

Every run is `mismatched` (exit 3). The other spec-pool groups (`examples`,
`multipart-misc`, `naming-remote`, `union-nullable`) own causes in the same
documents, and this group owns none of the remaining differences:

- every differing or one-sided file is named by some group's row
  (`residual_files_unattributed` is 0 in all 16 runs);
- where an `allof` row names a file that still differs (freee's
  `reference.md`, `__init__.py` files, `cost_budgets`, `periodic_sales`,
  `basic_line_detail.py`, `cost_budget_detail.py`; Waves' `addresses` clients;
  PeerTube's `reference.md`), every changed line is attributed by rule to
  another group's cause, and no changed line names an identifier of this
  group's causes (`create_*`/`update_sale` bodies, `tax_division`,
  `segment_tag_*`, `business:`, `BadRequestError`, `add_video_channel`,
  `display_name`, `is_local`, `updated_at`);
- lqepoch's `positive_decimal_string.py` carries the pair's docstring
  unchanged; it differs only by the alias-versus-subclass lowering
  (`union-nullable:allof-scalar-ref-anyof-pattern-member-subclassed`);
- no file this group names for OpenMeter (`custom_plan_input.py`), PeerTube
  (`video_channels/*`), Waves (`errors/bad_request_error.py`,
  `utils/raw_client.py`, `types/__init__.py`, `types/bad_request_error_*`),
  freee (`businesses`, `purchase_orders`, `quotations`, `sales_orders`,
  `procurements`, `advance_receipts`, `deliveries`, `sales` clients;
  `advance_receipt_digest.py`, `cost_budget_create_request_detail.py`,
  `periodic_sale_*line_detail.py`, `procurement_cost_budget.py`) or lqepoch
  (`non_negative_decimal_string.py`) appears in any differing or one-sided list.

| Document (sha) | Mode | Status | Files compared | Differing | Only ref. | Only crozier | Departures applied | Lines naming an allof identifier | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| Waves `09465bcdf6ce` | python_enums | mismatched | 344 | 7 | 0 | 0 | 63 | 0 | [run](compare-runs/09465bcdf6ce-python_enums.md) |
| Waves `09465bcdf6ce` | literals | mismatched | 343 | 7 | 0 | 0 | 64 | 0 | [run](compare-runs/09465bcdf6ce-literals.md) |
| PeerTube `97ef59ca8e5b` | python_enums | mismatched | 479 | 32 | 0 | 2 | 156 | 0 | [run](compare-runs/97ef59ca8e5b-python_enums.md) |
| PeerTube `97ef59ca8e5b` | literals | mismatched | 478 | 32 | 0 | 2 | 157 | 0 | [run](compare-runs/97ef59ca8e5b-literals.md) |
| PeerTube `1d8adb143207` | python_enums | mismatched | 479 | 32 | 0 | 2 | 149 | 0 | [run](compare-runs/1d8adb143207-python_enums.md) |
| PeerTube `1d8adb143207` | literals | mismatched | 478 | 32 | 0 | 2 | 150 | 0 | [run](compare-runs/1d8adb143207-literals.md) |
| OpenMeter cloud `e38935942578` | python_enums | mismatched | 483 | 7 | 0 | 0 | 132 | no shared file | [run](compare-runs/e38935942578-python_enums.md) |
| OpenMeter cloud `e38935942578` | literals | mismatched | 482 | 7 | 0 | 0 | 127 | no shared file | [run](compare-runs/e38935942578-literals.md) |
| OpenMeter `ec733eac0c7c` | python_enums | mismatched | 518 | 7 | 0 | 0 | 132 | no shared file | [run](compare-runs/ec733eac0c7c-python_enums.md) |
| OpenMeter `ec733eac0c7c` | literals | mismatched | 517 | 7 | 0 | 0 | 127 | no shared file | [run](compare-runs/ec733eac0c7c-literals.md) |
| freee `8f4005a727bd` | python_enums | mismatched | 316 | 14 | 0 | 2 | 134 | 0 | [run](compare-runs/8f4005a727bd-python_enums.md) |
| freee `8f4005a727bd` | literals | mismatched | 315 | 14 | 0 | 2 | 135 | 0 | [run](compare-runs/8f4005a727bd-literals.md) |
| freee `08b02606a14c` | python_enums | mismatched | 325 | 14 | 0 | 2 | 134 | 0 | [run](compare-runs/08b02606a14c-python_enums.md) |
| freee `08b02606a14c` | literals | mismatched | 324 | 14 | 0 | 2 | 135 | 0 | [run](compare-runs/08b02606a14c-literals.md) |
| lqepoch `de9197232b2e` | python_enums | mismatched | 189 | 13 | 17 | 9 | 31 | docstring kept (see run) | [run](compare-runs/de9197232b2e-python_enums.md) |
| lqepoch `de9197232b2e` | literals | mismatched | 188 | 12 | 17 | 9 | 32 | docstring kept (see run) | [run](compare-runs/de9197232b2e-literals.md) |

[`compare-runs.tsv`](compare-runs.tsv) holds the same rows. Each run file lists
every residual file with the rows naming it, every applied departure by id and
`file:line`, and the line-level attribution of shared files.

## Reachable goldens

The fixes live in `src/ir.rs`, which every golden's generation passes
through, so every compared tree is in scope: the corpus goldens in both enum
modes, the overlay and flat goldens, the handwritten goldens, and every
`docs/fern-measurements` tree a test compares.

1. **Whole `crozier-e2e` suite, normal mode** (ledger checked by every
   comparison): `cargo nextest run --locked --cargo-profile e2e -p crozier-e2e
   --no-fail-fast` after `cargo build --locked --profile e2e -p crozier --bin
   crozier`: 1427 tests, 1424 passed, 3 failed, 658 skipped. The 3 failures
   are `golden_seconds_budget::*`, which need `node_modules/.bin/onebudgetspec`
   ("onebudgetspec is installed: run 'just bootstrap'") and generate nothing;
   this checkout is not bootstrapped. Every `*_matches_fern_output` golden
   (436), `overlay_goldens_match_fern_output`, `handwritten_fixtures_match_fern_goldens`
   and the 12 `spec_pool_allof` tests passed.
   `crozier-nested-discriminator-tests` (the `nested-discriminator-wire`
   golden): 2 passed. Per-test results: [`goldens/test-results.tsv`](goldens/test-results.tsv).
2. **Applied departures, per comparison.** The same suite re-run with
   `CROZIER_RECORD_DEPARTURES` (each comparison records the departures it
   applied instead of checking them), plus the nested-discriminator suite:
   1534 comparisons recorded 42193 departure rows, and each comparison's
   recorded set equals its `tests/fixtures/departures-ledger.tsv` rows
   ([`goldens/departures-by-comparison.tsv`](goldens/departures-by-comparison.tsv):
   per comparison, recorded count, ledger count, `equal`, and counts by
   departure id). The full recorded row list is byte-identical to the ledger's
   rows for those comparisons, both sorted (sha256
   `5a375c6117ffe9b54d35a0df3a29c2a5dee48222da73123b838b4f02337a8e71`, 42193
   rows), so the ledger at `7777ccd395` is the individual list. Nine record
   files written by `departures_ledger_gate`'s synthetic trees (named
   `openfigi.com`/`authored-probes/demo`, files `core/client_wrapper.py` and
   `client.py`) are excluded and listed in
   [`goldens/excluded-synthetic-gate-records.tsv`](goldens/excluded-synthetic-gate-records.tsv);
   those gate tests' own checks fail under recording by design and passed in
   the normal run.
3. **The six journey-only trees** (`JOURNEY_ONLY_GOLDENS`, compared only by
   `#[ignore]`d `sdk_env_*` journeys that install from PyPI) were each checked
   with `crozier compare` against their committed `fern-expected/`: all six
   `matched`, exit 0, and every ledger row for each is among the applied
   departures; the extra applied departures lie in files those journeys do not
   scope (`src/fern/core/*`, and `reference.md` for two). Each departure by id
   and `file:line`: [`goldens/journey-only-superseded-fixtures.tsv`](goldens/journey-only-superseded-fixtures.tsv).

No golden reached by the change generates bytes other than its certified pair
output apart from its catalogued departures.
