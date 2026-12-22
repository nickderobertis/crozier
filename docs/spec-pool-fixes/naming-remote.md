# Spec-pool fixes: the `naming-remote` group

Evidence for the `naming-remote` group of output differences the spec-pool
witness search found between crozier and the certified pair (Fern CLI 5.216.0
with fern-python-sdk 5.42.0). The group has 3 root causes, all in one
document, `lqepoch/market-data-platform/docs/openapi-v1.yaml` (sha256
`de9197232b2e9086065833a75d486e81cc2941797db39e1edc4008d736f6c87b`). Every
comparison below ran at `ead6768650245786afe6e917c2a0d87c7cc19204`.

## Causes and resolutions

All three causes are matched to the pair. None is a Fern defect, so none adds a
departure. The fix is commit `14197723de` (`fix(refs): name fetched components
and property pointers as the certified pair does`). Its e2e journeys are in
`crates/crozier-e2e/tests/e2e/spec_pool_naming_remote.rs`, and each runs in
both enum modes over a small authored spec.

| Cause | Modes | Resolution | Commit | e2e journey |
| --- | --- | --- | --- | --- |
| `remote-component-name-collision-not-prefixed`: a component that a fetched document declares under a name the root document also declares was inlined, or replaced the root's component. | both | Matched. It is registered as `Schemas{Name}` (`SchemasBarsResponseV1`, `SchemasUtcTimestamp`, `SchemasExactDecimalString`), and the fetched document's own pointers follow it. | `14197723de` (`src/refs.rs`, `src/ir.rs`) | `a_fetched_component_the_root_also_declares_is_prefixed_with_its_pointer_segment` |
| `remote-property-pointer-parameter-not-named-type`: an absolute-URL pointer into a fetched component's `properties` was copied in place. | both | Matched. It becomes a component named for its last segment (`Symbol`, `AssetClass`, `Start`, `Limit`, `Cursor`, …). A query value that reaches a date-time through an alias chain is still written with `serialize_datetime`. An in-document pointer into `properties` is still copied in place. | `14197723de` (`src/refs.rs`, `src/ir.rs`) | `a_remote_pointer_into_a_component_s_properties_is_a_type_named_for_its_last_segment`, `an_in_document_pointer_into_a_component_s_properties_is_still_copied_in_place` |
| `enum-member-name-digit-token-dot-split`: an enum value's digit-led token was split from the next word across a dot. | python-enums | Matched. The digit-led token joins the next word's leading letter when a digit follows (`LQEPOCH_US_EQUITY_TRADE_BAR1MV1`, `visit(lqepoch_us_equity_trade_bar1mv1)`). | `14197723de` (`src/naming.rs`) | `a_digit_led_token_s_letter_joins_the_next_word_s_leading_letter_across_a_dot` |

Follow-up commits on the branch only re-measure, with no generator change:
`e4ad10bee9` (census and suite-case repin), `5aedf23432` (llmlint lock entry),
`966d7a75ea` (full-schema twins of the journeys) and `ead6768650` (surface-reach
region reports restated over the `src/ir.rs` shift).

## The group's document at the branch head

`crozier compare` ran with the pair's certified tree as the reference, one run
per listed mode (`enum-type: python-enums` and `enum-type: literals`). The
`project-name` was set to `default-package-name`, the distribution name the
pair's tree records. `package-name` was `fern`.

The files named by this group's causes no longer differ in either mode:
`types/schemas_*.py`, the property-pointer types (`types/symbol.py`,
`types/asset_class.py`, `types/cursor.py`, …) and
`types/remote_query_summary_schema_id.py`. The 3 files still listed as differing
belong to the sibling `allof` group's causes for this document, and that group
fixes them:

- `allof-scalar-ref-annotation-description-source` (`non_negative_decimal_string.py`)
- `allof-scalar-ref-anyof-pattern-member-subclassed` (`positive_decimal_string.py`)
- `own-property-overridden-by-allof-oneof-branch-merge` (`local_capture_pair_chunk_summary_v2.py`)

Every other difference is a catalogued departure.

### python-enums

```text
crozier compare report

crozier.yml
  python: mismatched (layout packaged, 180 file(s) compared)
    differing (3):
      src/fern/types/local_capture_pair_chunk_summary_v2.py
      src/fern/types/non_negative_decimal_string.py
      src/fern/types/positive_decimal_string.py
    intended departures applied (20):
      README.md:56 readme-environment-constructor-arguments
      reference.md:138 schema-rejected-name-example
      reference.md:227 schema-rejected-name-example
      src/fern/client.py:222 schema-rejected-name-example
      src/fern/client.py:257 schema-rejected-name-example
      src/fern/client.py:848 schema-rejected-name-example
      src/fern/client.py:891 schema-rejected-name-example
      src/fern/core/client_wrapper.py:36 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:37 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:38 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:39 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:40 sdk-identity-header-prefix
      src/fern/core/http_client.py:4 form-object-field-exploded
      src/fern/core/http_client.py:424 multipart-related-content-type
      src/fern/core/jsonable_encoder.py:79 root-field-model-wire-object
      src/fern/core/jsonable_encoder.py:132 object-path-parameter-simple-style
      src/fern/core/jsonable_encoder.py:167 list-path-parameter-simple-style
      src/fern/core/pydantic_utilities.py:291 discriminated-union-v1-wire-keys
      src/fern/core/pydantic_utilities.py:336 xml-model-response-field-names
      src/fern/core/query_encoder.py:5 object-query-parameter-form-style
    diff: diffs/001-crozier.yml-python.diff
    timing: reference 0.02s, crozier 0.42s, speed-up 0.06x, saved -0.40s

Totals: 0 matched, 1 mismatched, 0 could not check
Timing totals (1 generator(s) where both sides ran): reference 0.02s, crozier 0.42s, speed-up 0.06x, saved -0.40s
Result: 1 generator(s) mismatched the reference (exit 3)
```

### literals

```text
crozier compare report

crozier.yml
  python: mismatched (layout packaged, 179 file(s) compared)
    differing (3):
      src/fern/types/local_capture_pair_chunk_summary_v2.py
      src/fern/types/non_negative_decimal_string.py
      src/fern/types/positive_decimal_string.py
    intended departures applied (21):
      .fern/metadata.json:5 fern-metadata-generator-config
      README.md:56 readme-environment-constructor-arguments
      reference.md:138 schema-rejected-name-example
      reference.md:227 schema-rejected-name-example
      src/fern/client.py:222 schema-rejected-name-example
      src/fern/client.py:257 schema-rejected-name-example
      src/fern/client.py:841 schema-rejected-name-example
      src/fern/client.py:884 schema-rejected-name-example
      src/fern/core/client_wrapper.py:36 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:37 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:38 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:39 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:40 sdk-identity-header-prefix
      src/fern/core/http_client.py:4 form-object-field-exploded
      src/fern/core/http_client.py:424 multipart-related-content-type
      src/fern/core/jsonable_encoder.py:79 root-field-model-wire-object
      src/fern/core/jsonable_encoder.py:132 object-path-parameter-simple-style
      src/fern/core/jsonable_encoder.py:167 list-path-parameter-simple-style
      src/fern/core/pydantic_utilities.py:291 discriminated-union-v1-wire-keys
      src/fern/core/pydantic_utilities.py:336 xml-model-response-field-names
      src/fern/core/query_encoder.py:5 object-query-parameter-form-style
    diff: diffs/001-crozier.yml-python.diff
    timing: reference 0.02s, crozier 0.40s, speed-up 0.06x, saved -0.37s

Totals: 0 matched, 1 mismatched, 0 could not check
Timing totals (1 generator(s) where both sides ran): reference 0.02s, crozier 0.40s, speed-up 0.06x, saved -0.37s
Result: 1 generator(s) mismatched the reference (exit 3)
```

## Every golden the change can reach

The fix changes how `$ref` targets are named (`src/refs.rs`, `src/ir.rs`) and
how enum member names are split (`src/naming.rs`). Either change can reach any
golden, so all 1539 compared goldens in `tests/fixtures/departures-ledger.tsv`
were regenerated at `ead6768650` and compared:

- **gate**: 1533 goldens were compared by the crozier-e2e golden gates. Each
  recorded the departures it applied, and each record equals that golden's rows
  in the ledger.
- **compare**: 6 superseded fixtures, which no gate replays, were compared with
  `crozier compare` against their committed `fern-expected` tree.

Every golden generated bytes identical to its certified pair output apart from
the departures listed for it. The departures applied total 42,225 rows, which is
every ledger row.

The **Applied departures** column gives each departure's ID and its row count
(`×n`). `R` stands for one copy of the 13-row runtime set: `discriminated-union-v1-wire-keys`, `form-object-field-exploded`,
`list-path-parameter-simple-style`, `multipart-related-content-type`,
`object-path-parameter-simple-style`, `object-query-parameter-form-style`,
`root-field-model-wire-object`, `sdk-identity-header-prefix×5` and
`xml-model-response-field-names`. `k×R` means the golden's ledger holds k copies
of that set. A `/fern-expected` suffix is dropped from each path.

| Golden | Result | Compared by | Rows | Applied departures |
| --- | --- | --- | --- | --- |
| `docs/departures/evidence/readme-client-class-casing/fern-reference` | identical | gate | 26 | discriminated-union-v1-wire-keys, flat-reference-link-target, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, readme-client-class-casing×14, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `docs/fern-measurements/bodies-responses/body-requiredness-shapes` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/byte-text-response-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/composed-form-body` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/bodies-responses/composed-reference-body/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/composed-reference-body` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/bodies-responses/error-body-shapes-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/header-body-collision` | identical | gate | 14 | R, body-query-parameter-value |
| `docs/fern-measurements/bodies-responses/inline-body-readonly-own-overlap-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/inline-error-component-name` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/inline-union-body-content-type/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/inline-union-body-content-type` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/bodies-responses/json-binary-path-literals` | identical | gate | 17 | R, binary-json-body-example×3, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/json-request-shapes-literals` | identical | gate | 16 | R, binary-json-body-example×2, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/multipart-alias-object-literals` | identical | gate | 16 | R, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/bodies-responses/multipart-binary-reference` | identical | gate | 20 | R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×5 |
| `docs/fern-measurements/bodies-responses/multipart-binary-required-part` | identical | gate | 18 | R, binary-form-part-example×5 |
| `docs/fern-measurements/bodies-responses/multipart-json-module-literals` | identical | gate | 17 | R, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/bodies-responses/multipart-nullable-array-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/multipart-only-body-collision` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/bodies-responses/multipart-request-name-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/non-component-ref-body` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/request-alias-literals` | identical | gate | 15 | R, fern-metadata-generator-config, request-alias-reference-parameters |
| `docs/fern-measurements/bodies-responses/request-convert-decision` | identical | gate | 14 | R, recursive-alias-named-type |
| `docs/fern-measurements/bodies-responses/request-media-methods-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/schemaless-error-media` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/single-member-union-body` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/slashless-json-response-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/bodies-responses/superseded-error-types` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/titled-shared-single-body` | identical | gate | 13 | R |
| `docs/fern-measurements/bodies-responses/unknown-response-guard` | identical | gate | 13 | R |
| `docs/fern-measurements/clients-extensions/auction-house-bids-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/beacon-registry-pages-flat` | identical | gate | 12 | discriminated-union-v1-wire-keys, flat-reference-link-target, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `docs/fern-measurements/clients-extensions/beacon-registry-pages-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/cargo-hold-pallets-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/courier-delivery-hooks-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/crane-hire-cursor-flat` | identical | gate | 12 | discriminated-union-v1-wire-keys, flat-reference-link-target, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `docs/fern-measurements/clients-extensions/crane-hire-cursor` | identical | gate | 13 | R |
| `docs/fern-measurements/clients-extensions/depot-bin-ledger-literals` | identical | gate | 20 | R, fern-metadata-generator-config, reference-heading-escaped-method-name×6 |
| `docs/fern-measurements/clients-extensions/dock-yard-bookings-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/ferry-berth-desk-literals` | identical | gate | 15 | R, fern-metadata-generator-config, reference-heading-escaped-method-name |
| `docs/fern-measurements/clients-extensions/film-shot-planner-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/gauge-public-fields` | identical | gate | 13 | R |
| `docs/fern-measurements/clients-extensions/grid-valve-console-literals` | identical | gate | 19 | R, fern-metadata-generator-config, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, repeated-credential-example-keyword×3 |
| `docs/fern-measurements/clients-extensions/harbour-chart-vault` | identical | gate | 13 | R |
| `docs/fern-measurements/clients-extensions/harbour-pilot-regions-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/harbour-tide-desk` | identical | gate | 15 | R, readme-environment-constructor-arguments, stream-reference-return-type |
| `docs/fern-measurements/clients-extensions/keyword-bearer-name` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/keyword-server-field` | identical | gate | 13 | R |
| `docs/fern-measurements/clients-extensions/lamp-room-log-literals` | identical | gate | 21 | R, empty-namespace-package×7, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/ledger-records-offset-flat` | identical | gate | 13 | discriminated-union-v1-wire-keys, flat-reference-link-target×2, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `docs/fern-measurements/clients-extensions/ledger-records-offset-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/lighthouse-keeper-roster` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/lock-keeper-vault-literals` | identical | gate | 15 | R, fern-metadata-generator-config, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/locker-archive-hosts-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/locker-bank-claims-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/meter-reader-gateway-literals` | identical | gate | 15 | R, fern-metadata-generator-config, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/orbit-ground-stations-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/parcel-courier-desk-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/relay-station-header-names` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/relay-station-shared-name` | identical | gate | 18 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, repeated-credential-example-keyword×3 |
| `docs/fern-measurements/clients-extensions/rfid-door-panel-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/signal-box-relays-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/ski-lift-gates-literals` | identical | gate | 15 | R, fern-metadata-generator-config, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/tide-gauge-sessions-literals` | identical | gate | 15 | R, fern-metadata-generator-config, readme-environment-constructor-arguments |
| `docs/fern-measurements/clients-extensions/twin-key-relay-literals` | identical | gate | 19 | R, fern-metadata-generator-config, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, repeated-credential-example-keyword×3 |
| `docs/fern-measurements/clients-extensions/vineyard-cellar-glossary-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/clients-extensions/weather-buoy-feeds` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/fern-measurements/combination-diagnostics/harbor-parcel-requests` | identical | gate | 23 | R, anyof-path-param-schema-example×10 |
| `docs/fern-measurements/combination-diagnostics/orchard-dispatch-schemas` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/emission-parity/allof-only-base-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/allof-only-base` | identical | gate | 13 | R |
| `docs/fern-measurements/emission-parity/array-with-properties-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/array-with-properties` | identical | gate | 13 | R |
| `docs/fern-measurements/emission-parity/dangling-mapping-target-literals` | identical | gate | 15 | R, dangling-mapping-variant-fields, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/dangling-mapping-target` | identical | gate | 14 | R, dangling-mapping-variant-fields |
| `docs/fern-measurements/emission-parity/framing-headers-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/framing-headers` | identical | gate | 13 | R |
| `docs/fern-measurements/emission-parity/lantern-open-ping-literals` | identical | gate | 22 | R, empty-root-security-optional-credential×8, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/lantern-open-ping` | identical | gate | 21 | R, empty-root-security-optional-credential×8 |
| `docs/fern-measurements/emission-parity/promoted-framing-headers-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/promoted-framing-headers` | identical | gate | 13 | R |
| `docs/fern-measurements/emission-parity/query-declaration-order-literals` | identical | gate | 17 | R, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/emission-parity/query-declaration-order` | identical | gate | 16 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/emission-parity/survey-shapes-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/emission-parity/survey-shapes` | identical | gate | 13 | R |
| `docs/fern-measurements/emission-parity/tide-windows-literals` | identical | gate | 19 | R, fern-metadata-generator-config, schema-rejected-array-length-example×5 |
| `docs/fern-measurements/emission-parity/tide-windows` | identical | gate | 18 | R, schema-rejected-array-length-example×5 |
| `docs/fern-measurements/examples-docs/archive-glob-rules-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/examples-docs/archive-glob-rules` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/harbor-map-validation-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/examples-docs/harbor-map-validation` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-component-examples-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/examples-docs/marina-component-examples` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-crew-roles` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-dock-log` | identical | gate | 24 | R, reference-anchor-follows-corrected-client, text-response-optional-query-examples×10 |
| `docs/fern-measurements/examples-docs/marina-dock-refs` | identical | gate | 18 | R, anyof-path-param-schema-example×5 |
| `docs/fern-measurements/examples-docs/marina-emoji-tag` | identical | gate | 23 | R, emoji-tag-reference-identifiers×10 |
| `docs/fern-measurements/examples-docs/marina-empty-list-example` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-firmware-upload` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-nullable-note` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-radio-parts` | identical | gate | 13 | R |
| `docs/fern-measurements/examples-docs/marina-skipper-refs` | identical | gate | 25 | R, collapsed-anyof-property-description×10, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/examples-docs/marina-tide-channels` | identical | gate | 26 | R, optional-lowered-required-query-array-example×6, reference-anchor-follows-corrected-client×2, required-query-array-example×5 |
| `docs/fern-measurements/examples-docs/unread-date-time-examples` | identical | gate | 13 | R |
| `docs/fern-measurements/examples/nested-discriminator-wire` | identical | gate | 16 | R, nested-discriminator-flat-wire×3 |
| `docs/fern-measurements/handed-off/bodies-media/R5` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/body-property-set` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/geo-json-success-media` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/media-type-recognition` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/multi-status-success-return-type` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/multipart-empty-body` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/multipart-encoding-content-type-list` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/handed-off/bodies-media/multipart-scalar-union-part-encoding` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/handed-off/bodies-media/path-param-serialization` | identical | gate | 18 | R, schema-rejected-name-example×5 |
| `docs/fern-measurements/handed-off/bodies-media/reference-body-param-doc` | identical | gate | 14 | R, request-alias-reference-parameters |
| `docs/fern-measurements/handed-off/bodies-media/request-body-optionality` | identical | gate | 17 | R, closed-empty-object-example×4 |
| `docs/fern-measurements/handed-off/bodies-media/request-body-spread-vs-request` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/handed-off/bodies-media/request-content-type-header` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/response-type-resolution/expected-literals` | identical | gate | 15 | R, fern-metadata-generator-config, stream-reference-return-type |
| `docs/fern-measurements/handed-off/bodies-media/response-type-resolution` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/fern-measurements/handed-off/bodies-media/streaming-detection` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/fern-measurements/handed-off/bodies-media/success-media-binary-before-json` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/bodies-media/vendor-json-media-first-content-type` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/R10/expected-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/client-structure/R10` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/R12` | identical | gate | 18 | R, unsatisfied-body-example-arguments×5 |
| `docs/fern-measurements/handed-off/client-structure/R16` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/R18` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/handed-off/client-structure/R2` | identical | gate | 22 | R, readme-environment-constructor-arguments, schema-rejected-name-example×8 |
| `docs/fern-measurements/handed-off/client-structure/auth-shape` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/handed-off/client-structure/environment-shape` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/init-import-order/expected-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/client-structure/init-import-order` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/method-name-derivation` | identical | gate | 14 | R, reference-heading-escaped-method-name |
| `docs/fern-measurements/handed-off/client-structure/operation-id-tag-prefix-digit` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/reference-section-title` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/reserved-name-suffix` | identical | gate | 21 | R, schema-rejected-name-example×8 |
| `docs/fern-measurements/handed-off/client-structure/reused-body-keyword-example` | identical | gate | 16 | R, body-query-parameter-value, repeated-query-body-example-keyword×2 |
| `docs/fern-measurements/handed-off/client-structure/single-operation-tag-root-method` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/subpackage-order` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/client-structure/untagged-operation-grouping` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/R14` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/bare-string-parameter-example` | identical | gate | 16 | R, schema-rejected-name-example×3 |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-invalid-duplicate-parameter/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-invalid-duplicate-parameter` | identical | gate | 38 | 2×R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×10 |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-boolean-schema` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-component-link-ref` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-nullable-error-extension` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-path-without-slash` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/document-acceptance/crozier-refuses-unknown-type-value` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/never-compared-request-property-name-collision` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/document-acceptance/never-compared-type-name-collision/expected-literals` | identical | gate | 7 | colliding-component-own-class×6, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/document-acceptance/never-compared-type-name-collision` | identical | gate | 70 | 2×R, colliding-component-own-class×44 |
| `docs/fern-measurements/handed-off/empty-sdk-documents/crozier-refuses-path-pointer-ref` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/empty-sdk-documents/missing-relative-file` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/example-values/R11` | identical | gate | 15 | R, bracket-query-parameter-call-keyword×2 |
| `docs/fern-measurements/handed-off/example-values/R4` | identical | gate | 50 | R, declared-example-over-placeholder×8, declared-examples-array-parameter-value×5, reference-anchor-follows-corrected-client×3, unquoted-timestamp-parameter-example×21 |
| `docs/fern-measurements/handed-off/example-values/example-enum-member/expected-literals` | identical | gate | 6 | declared-example-over-placeholder×5, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/example-values/example-enum-member` | identical | gate | 31 | 2×R, declared-example-over-placeholder×5 |
| `docs/fern-measurements/handed-off/example-values/example-float-repr` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/example-values/example-matching-union-variant/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/example-values/example-matching-union-variant` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/example-values/example-optional-members` | identical | gate | 18 | R, unquoted-timestamp-parameter-example×5 |
| `docs/fern-measurements/handed-off/example-values/example-placeholder-shape` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/example-values/example-value-source/expected-literals` | identical | gate | 23 | declared-example-over-placeholder×10, fern-metadata-generator-config, reference-anchor-follows-corrected-client×8, schema-rejected-name-example×2, schema-rejected-number-example, unsatisfied-body-example-arguments |
| `docs/fern-measurements/handed-off/example-values/example-value-source` | identical | gate | 88 | 2×R, declared-example-over-placeholder×30, multipart-object-required-file-example×4, reference-anchor-follows-corrected-client×8, schema-rejected-name-example×10, schema-rejected-number-example×5, unsatisfied-body-example-arguments×5 |
| `docs/fern-measurements/handed-off/example-values/falsy-property-example` | identical | gate | 36 | R, declared-example-over-placeholder×23 |
| `docs/fern-measurements/handed-off/example-values/map-body-media-example` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/example-values/mistyped-scalar-example` | identical | gate | 16 | R, schema-rejected-placeholder-string-example×3 |
| `docs/fern-measurements/handed-off/example-values/param-oneof-ref-and-const-example/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/example-values/param-oneof-ref-and-const-example` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/example-values/property-schema-examples-array/expected-literals` | identical | gate | 3 | docstring-example-escapes×2, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/example-values/property-schema-examples-array` | identical | gate | 28 | 2×R, docstring-example-escapes×2 |
| `docs/fern-measurements/handed-off/example-values/schema-examples-array-parameter-value` | identical | gate | 16 | R, declared-examples-array-parameter-value×3 |
| `docs/fern-measurements/handed-off/example-values/yaml-timestamp-parameter-example` | identical | gate | 57 | R, declared-timestamp-property-example×18, reference-anchor-follows-corrected-client×4, unquoted-timestamp-parameter-example×22 |
| `docs/fern-measurements/handed-off/follow-up-tickets/679-escaped-quote-control` | identical | gate | 14 | R, escaped-field-alias-literal |
| `docs/fern-measurements/handed-off/follow-up-tickets/694` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/follow-up-tickets/696` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/follow-up-tickets/842` | identical | gate | 15 | R, escaped-field-alias-literal×2 |
| `docs/fern-measurements/handed-off/remeasure/enum-member-digit-separator/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/remeasure/enum-member-digit-separator` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/remeasure/group-placed-nested-type-placement/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/remeasure/group-placed-nested-type-placement` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/remeasure/ignored-multipart-query-collision` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/remeasure/json-ref-body-kept-whole` | identical | gate | 14 | R, request-alias-reference-parameters |
| `docs/fern-measurements/handed-off/remeasure/nullable-union-and-unknown-body/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/remeasure/nullable-union-and-unknown-body` | identical | gate | 36 | 2×R, unsatisfied-body-example-arguments×10 |
| `docs/fern-measurements/handed-off/remeasure/parent-example-map-values` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/remeasure/split-media-body-orphan-model` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/remeasure/typed-single-ref-allof-alias` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/remeasure/x-fern-type-extension` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/R15` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/R17` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/byte-text-response-reference-snippet` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/example-empty-array-field` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/example-inline-union-member-constructor/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/snippet-rendering/example-inline-union-member-constructor` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/snippet-rendering/example-map-of-model-values` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/example-presence` | identical | gate | 17 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×3 |
| `docs/fern-measurements/handed-off/snippet-rendering/json-binary-body-snippet` | identical | gate | 16 | R, binary-json-body-example×3 |
| `docs/fern-measurements/handed-off/snippet-rendering/map-body-placeholder-layout` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/snippet-rendering/readme-endpoint-choice` | identical | gate | 16 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/handed-off/snippet-rendering/request-example-union-variant-fields/expected-literals` | identical | gate | 11 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×8 |
| `docs/fern-measurements/handed-off/snippet-rendering/request-example-union-variant-fields` | identical | gate | 36 | 2×R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×8 |
| `docs/fern-measurements/handed-off/snippet-rendering/request-example-union-variant-fields/unusable-list/expected-literals` | identical | gate | 11 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×8 |
| `docs/fern-measurements/handed-off/snippet-rendering/request-example-union-variant-fields/unusable-list` | identical | gate | 36 | 2×R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×8 |
| `docs/fern-measurements/handed-off/snippet-rendering/snippet-rendering` | identical | gate | 48 | R, boolean-header-wire-text, bracket-query-parameter-call-keyword×4, non-string-client-header-example×24, readme-constructor-required-header×5, readme-environment-constructor-arguments |
| `docs/fern-measurements/handed-off/type-declarations/R19` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/R3` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/R6` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/R7` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/allof-description-wrapper` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/allof-member-description-docstring` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/blank-description-enum-docstring/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/blank-description-enum-docstring` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/type-declarations/description-source/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/description-source` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/type-declarations/digit-leading-schema-name` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/inline-type-naming/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/inline-type-naming` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/type-declarations/map-value-modelling` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/nullable-anyof-allof-described-member/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/nullable-anyof-allof-described-member` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/type-declarations/nullable-anyof-member-description-alias-docstring/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/nullable-anyof-member-description-alias-docstring` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/type-declarations/number-uint32-format` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/orphan-type-emission/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/orphan-type-emission` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/type-declarations/parameter-type-resolution` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/reference-description-leading-newline` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/schema-type-resolution` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/type-declarations/type-placement/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/type-declarations/type-placement` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/handed-off/union-modelling/R13` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/R13/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/R8` | identical | gate | 19 | R, reference-anchor-follows-corrected-client, unsatisfied-body-example-arguments×5 |
| `docs/fern-measurements/handed-off/union-modelling/R8/literals` | identical | gate | 20 | R, fern-metadata-generator-config, reference-anchor-follows-corrected-client, unsatisfied-body-example-arguments×5 |
| `docs/fern-measurements/handed-off/union-modelling/R9` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/R9/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/allof-oneof-inline-member-consts` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/allof-oneof-inline-member-consts/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/const-tag-variants-undiscriminated` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/const-tag-variants-undiscriminated/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/inline-response-union-variant-naming` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/inline-response-union-variant-naming/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/inline-union-hoisting` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/inline-union-hoisting/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/map-value-union-hoisting` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/nullable-anyof-ref-member-optional` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/pattern-properties-only-oneof-member` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/query-anyof-date-time-or-array-named` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/query-oneof-of-arrays` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/query-union-object-members` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/query-union-object-members/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/annotated-reference-beside-null` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/annotated-reference-beside-null/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/event-stream-beside-json` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/event-stream-beside-json/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/identical-primitive-members` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/multi-type-open-object` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/nullable-array-member` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/nullable-reference-member` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/singleton-enum-members` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/singleton-enum-members/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/singleton-enum-tags` | identical | gate | 13 | R |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/singleton-enum-tags/literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/handed-off/union-modelling/union-modelling/sole-reference-all-of-member` | identical | gate | 13 | R |
| `docs/fern-measurements/literals-mode/avionics-booking` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/buoy-depth-response` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/discriminated-variant-date-value-snippet` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/dotted-mapping-key-variant-class-name` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/empty-path-segment-double-slash-kept` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/enum-extension-names-dropped-under-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/enum-header-params-stringified` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/enum-union-body-example-first-member-value` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/ferry-slot-query` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/fortune-cookie-const` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/gallery-plaque-groups` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/greenhouse-vents` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/group-path-ending-in-api-nested-package` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/invoice-renderer` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/literal-enum-description-omitted` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/literal-enum-value-quote-escaping` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/literal-prefixed-integer-path-segment` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/multipart-inline-object-part-json-encoded` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/multipart-part-encoding-charset-tuple` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/multipart-single-value-enum-part-kept-optional` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/odometer-reading` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/open-object-body-example-extra-keys-dropped` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/passport-scan` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/patch-inline-nullable-unrequired-props-omit` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/poster-upload` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/pottery-commission` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/prompt-variable` | identical | gate | 3 | docstring-literal-dollar-escape×2, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/query-param-ref-to-enum-or-array-union-converted` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/required-and-nullable-property-defaults-none` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/required-param-and-body-defaults-ignored` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/seismic-trace-export` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/sensor-batch-query` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/snake-case-component-name-pascal-class` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/stream-error-status-raises-typed-error` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/string-body-example-backslash-escaped` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/tram-route-query` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/transcript-format-part` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/undiscriminated-ref-oneof-sibling-properties-dropped` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/union-of-enum-ref-const-and-string-members` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/variant-optional-const-discriminant-merged` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/water-pump-station` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/literals-mode/weather-radar-stream` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-composed-narrowing/dossier-status` | identical | gate | 13 | R |
| `docs/fern-measurements/models-refs-literals/artefact-catalogue` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/circuit-readings` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/compass-member-notes` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/dossier-status` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/garden-crown` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/gauge-public-fields` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/harbour-window` | identical | gate | 19 | R, fern-metadata-generator-config, pattern-narrowed-enum-example×5 |
| `docs/fern-measurements/models-refs-literals/library-records` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/material-register` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/measurement-phase` | identical | gate | 22 | R, fern-metadata-generator-config, pattern-narrowed-enum-example×8 |
| `docs/fern-measurements/models-refs-literals/nullable-observer-notes` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/parcel-response` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/required-marker-point` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/reservoir-ledger` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/sampling-branches` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/union-sample` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/verified-seal` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-literals/woven-thread` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/models-refs-remote/library-records` | identical | gate | 13 | R |
| `docs/fern-measurements/naming-acceptance/aliased-union-discriminator/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/aliased-union-discriminator` | identical | gate | 28 | 2×R, escaped-discriminator-field-name×2 |
| `docs/fern-measurements/naming-acceptance/boolean-component-schemas/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/boolean-component-schemas` | identical | gate | 36 | 2×R, unsatisfied-body-example-arguments×10 |
| `docs/fern-measurements/naming-acceptance/discriminator-only-parent/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/discriminator-only-parent` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/dotted-operation-tag-names/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/dotted-operation-tag-names` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/head-shadowed-get-imports/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/head-shadowed-get-imports` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/ignored-accept-header-enum/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/ignored-accept-header-enum` | identical | gate | 28 | 2×R, constant-header-docs-arguments×2 |
| `docs/fern-measurements/naming-acceptance/model-api-field-names/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/model-api-field-names` | identical | gate | 28 | 2×R, escaped-type-shadowing-field×2 |
| `docs/fern-measurements/naming-acceptance/normalized-component-identity-control/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/normalized-component-identity-control` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/normalized-component-identity/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/normalized-component-identity` | identical | gate | 68 | 2×R, colliding-component-own-class×40, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/naming-acceptance/nullable-enum-headers/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/nullable-enum-headers` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/path-query-same-name/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/path-query-same-name` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/recursive-alias-dependents/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/recursive-alias-dependents` | identical | gate | 28 | 2×R, recursive-alias-named-type×2 |
| `docs/fern-measurements/naming-acceptance/referenced-colliding-components/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/referenced-colliding-components` | identical | gate | 28 | 2×R, request-alias-reference-parameters×2 |
| `docs/fern-measurements/naming-acceptance/relative-response-ref/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/relative-response-ref` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/repeated-inherited-properties/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/repeated-inherited-properties` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/request-local-union-payloads/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/request-local-union-payloads` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/request-options-body-property/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/request-options-body-property` | identical | gate | 42 | 2×R, renamed-request-options-docs×16 |
| `docs/fern-measurements/naming-acceptance/required-only-members/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/required-only-members` | identical | gate | 38 | 2×R, allof-required-body-argument×10, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/naming-acceptance/root-import-order/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/root-import-order` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/single-letter-component-words/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/single-letter-component-words` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-acceptance/xml-helper-import/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-acceptance/xml-helper-import` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/naming-wire/enum-extension-names-dropped-under-literals` | identical | gate | 13 | R |
| `docs/fern-measurements/naming-wire/enum-header-params-stringified` | identical | gate | 13 | R |
| `docs/fern-measurements/naming-wire/ledger-batch-upload-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/naming-wire/ledger-batch-upload` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/output-defects/602-validation-error-shadowing` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/fern-measurements/output-defects/612-parameter-location-collision` | identical | gate | 21 | R, non-string-client-header-example×8 |
| `docs/fern-measurements/output-defects/615-empty-composition-member-reference` | identical | gate | 13 | R |
| `docs/fern-measurements/output-defects/617-annotated-inherited-union` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/base-path-lifted-bare` | identical | gate | 15 | R, lifted-base-path-docs-examples×2 |
| `docs/fern-measurements/parameter-lowering/base-path-lifted-default` | identical | gate | 15 | R, lifted-base-path-docs-examples×2 |
| `docs/fern-measurements/parameter-lowering/base-path-lifted-list` | identical | gate | 15 | R, lifted-base-path-docs-examples×2 |
| `docs/fern-measurements/parameter-lowering/base-path-lifted-required` | identical | gate | 15 | R, lifted-base-path-docs-examples×2 |
| `docs/fern-measurements/parameter-lowering/base-path-lifted-unincluded` | identical | gate | 15 | R, lifted-base-path-docs-examples×2 |
| `docs/fern-measurements/parameter-lowering/base-path-object-literal` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/base-path-string` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/header-default-constants` | identical | gate | 14 | R, constant-header-docs-arguments |
| `docs/fern-measurements/parameter-lowering/header-default-literal` | identical | gate | 43 | R, non-string-client-header-example×30 |
| `docs/fern-measurements/parameter-lowering/header-defaults-managed` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/parameter-lowering/observatory-client-headers` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/parameter-lowering/query-array-union-items` | identical | gate | 18 | R, schema-rejected-number-example×5 |
| `docs/fern-measurements/parameter-lowering/query-nullable-30` | identical | gate | 19 | R, nullable-items-docs×6 |
| `docs/fern-measurements/parameter-lowering/query-nullable-31` | identical | gate | 19 | R, nullable-items-docs×6 |
| `docs/fern-measurements/parameter-lowering/query-scalar-or-array` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/query-union-enum-member` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/query-union-placement` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/query-union-temporal-member` | identical | gate | 13 | R |
| `docs/fern-measurements/parameter-lowering/single-operation-headers` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/parameter-lowering/warehouse-header-token` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/fern-measurements/refusal-parity/discriminant-names-orchard-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/refusal-parity/discriminant-names-orchard` | identical | gate | 13 | R |
| `docs/fern-measurements/refusal-parity/quoted-continuation-at-key-column` | identical | gate | 13 | R |
| `docs/fern-measurements/schema-shapes-literals/kiln-annotated-body` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes-literals/kiln-array-mode` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes-literals/kiln-array-variants` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes-literals/kiln-form-mode` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes-literals/kiln-nested-reason` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes-literals/kiln-nullable-member` | identical | gate | 15 | R, fern-metadata-generator-config, recursive-alias-named-type |
| `docs/fern-measurements/schema-shapes-literals/kiln-variant-trigger` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes/adme-seismic-shapes` | identical | gate | 13 | R |
| `docs/fern-measurements/schema-shapes/kiln-annotated-body` | identical | gate | 13 | R |
| `docs/fern-measurements/schema-shapes/kiln-nullable-member` | identical | gate | 14 | R, recursive-alias-named-type |
| `docs/fern-measurements/schema-shapes/kiln-problem-response-literals` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/fern-measurements/schema-shapes/kiln-problem-response` | identical | gate | 13 | R |
| `docs/fern-measurements/schema-shapes/pottery-studio-shapes` | identical | gate | 13 | R |
| `docs/fern-measurements/schema-shapes/query-union-array-enum-member` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/artefact-catalogue` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/buoy-depth-response` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/closed-empty-inline-objects` | identical | gate | 17 | R, closed-empty-object-example×4 |
| `docs/fern-measurements/superseded-fixtures/compass-member-notes` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/depot-bin-ledger` | identical | compare | 5 | sdk-identity-header-prefix×5 |
| `docs/fern-measurements/superseded-fixtures/described-scalar-bodies` | identical | compare | 5 | sdk-identity-header-prefix×5 |
| `docs/fern-measurements/superseded-fixtures/event-stream-event-dispatch` | identical | compare | 7 | sdk-identity-header-prefix×5, stream-reference-return-type×2 |
| `docs/fern-measurements/superseded-fixtures/ferry-berth-desk` | identical | compare | 5 | sdk-identity-header-prefix×5 |
| `docs/fern-measurements/superseded-fixtures/gallery-plaque-groups` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/superseded-fixtures/kiln-form-mode` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/multipart-nullable-array` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/multipart-request-name` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/nullable-observer-notes` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/patch-inline-nullable-unrequired-props-omit` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/poster-upload` | identical | gate | 30 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/superseded-fixtures/pottery-commission` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/request-alias` | identical | gate | 14 | R, request-alias-reference-parameters |
| `docs/fern-measurements/superseded-fixtures/request-example-deprecated` | identical | compare | 5 | sdk-identity-header-prefix×5 |
| `docs/fern-measurements/superseded-fixtures/request-example-nulls` | identical | compare | 5 | sdk-identity-header-prefix×5 |
| `docs/fern-measurements/superseded-fixtures/reservoir-ledger` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/undiscriminated-ref-oneof-sibling-properties-dropped` | identical | gate | 13 | R |
| `docs/fern-measurements/superseded-fixtures/vineyard-cellar-glossary` | identical | gate | 13 | R |
| `docs/fern-measurements/type-lowering/anyof-discriminators/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/anyof-discriminators` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/array-composition-aliases/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/array-composition-aliases` | identical | gate | 42 | 2×R, schema-rejected-array-length-example×16 |
| `docs/fern-measurements/type-lowering/const-discriminator-tags/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/const-discriminator-tags` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/discriminator-tag-reach/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/discriminator-tag-reach` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/enum-use-site-descriptions/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, pattern-narrowed-enum-example×5 |
| `docs/fern-measurements/type-lowering/enum-use-site-descriptions` | identical | gate | 31 | 2×R, pattern-narrowed-enum-example×5 |
| `docs/fern-measurements/type-lowering/inferred-discriminator-tags/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/inferred-discriminator-tags` | identical | gate | 28 | 2×R, escaped-discriminator-field-name×2 |
| `docs/fern-measurements/type-lowering/inheritance-dangling-target/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/inheritance-dangling-target` | identical | gate | 28 | 2×R, dangling-mapping-variant-fields×2 |
| `docs/fern-measurements/type-lowering/inherited-discriminator-tags/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/inherited-discriminator-tags` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/json-binary-strings/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/json-binary-strings` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/nullable-components/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/nullable-components` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/nullable-map-wrappers/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/nullable-map-wrappers` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/parameter-member-nullability/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/parameter-member-nullability` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/recursive-alias-cycle/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/recursive-alias-cycle` | identical | gate | 28 | 2×R, recursive-alias-named-type×2 |
| `docs/fern-measurements/type-lowering/recursive-json-alias/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/recursive-json-alias` | identical | gate | 30 | 2×R, recursive-alias-named-type×4 |
| `docs/fern-measurements/type-lowering/reference-compositions/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/reference-compositions` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/reference-siblings-legacy/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/reference-siblings-legacy` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/string-member-compositions/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/string-member-compositions` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/type-array-member-nullability/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/type-array-member-nullability` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/type-lowering/union-branch-flattening/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/union-branch-flattening` | identical | gate | 57 | 2×R, reference-anchor-follows-corrected-client×6, unsatisfied-body-example-arguments×25 |
| `docs/fern-measurements/type-lowering/union-member-lowering/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/type-lowering/union-member-lowering` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/allof-unrequired-tag-branches/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/allof-unrequired-tag-branches` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/annotated-ref-description-precedence/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/annotated-ref-description-precedence` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/declared-scalar-union-members/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/declared-scalar-union-members` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/inlined-chain-inheritance/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/inlined-chain-inheritance` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/list-item-nested-union/expected-literals` | identical | gate | 11 | docstring-required-nullable-none×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×3, required-null-union-field-example×5 |
| `docs/fern-measurements/union-inheritance/list-item-nested-union` | identical | gate | 36 | 2×R, docstring-required-nullable-none×2, reference-anchor-follows-corrected-client×3, required-null-union-field-example×5 |
| `docs/fern-measurements/union-inheritance/literal-enum-docstring-quotes/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/literal-enum-docstring-quotes` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/map-beside-union/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/map-beside-union` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/null-typed-composition/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/null-typed-composition` | identical | gate | 28 | 2×R, recursive-alias-named-type×2 |
| `docs/fern-measurements/union-inheritance/null-union-alternative/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/null-union-alternative` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/nullable-typeless-component/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/nullable-typeless-component` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/nullable-union-members/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/nullable-union-members` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/nullable-unknown-success-body/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/nullable-unknown-success-body` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/overridden-parent-layout/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/overridden-parent-layout` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/query-union-member-models/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/query-union-member-models` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/restated-default-inherits-enum/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/restated-default-inherits-enum` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/slash-named-component/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/slash-named-component` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-inheritance/unrequired-const-tag-union/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-inheritance/unrequired-const-tag-union` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/union-literals/atlas-untagged-inline-discriminator` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/bakery-get-body-member` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/ferry-mapping-outside-schemas` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/greenhouse-undiscriminated-unions` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/harbor-nullable-inline-object` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/kitchen-nested-mapping-target` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/library-union-shared-fields` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/museum-titled-array-items` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/orchard-dispatch-schemas` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/pharmacy-nullable-scalar-unions` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/quiz-nullable-response-union` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/survey-map-value-union` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/telescope-renamed-discriminant` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/union-literals/thermostat-nullable-member` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/alias-body-reference-order/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/alias-body-reference-order` | identical | gate | 32 | 2×R, request-alias-reference-parameters×6 |
| `docs/fern-measurements/worked-examples/binary-body-examples/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/binary-body-examples` | identical | gate | 48 | 2×R, binary-body-example×22 |
| `docs/fern-measurements/worked-examples/composed-enum-constraints/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, pattern-narrowed-enum-example×5 |
| `docs/fern-measurements/worked-examples/composed-enum-constraints` | identical | gate | 31 | 2×R, pattern-narrowed-enum-example×5 |
| `docs/fern-measurements/worked-examples/composed-reference-order/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/composed-reference-order` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/composite-path-parameters/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/composite-path-parameters` | identical | gate | 70 | 2×R, list-path-parameter-example×28, object-path-parameter-simple-style×8, reference-anchor-follows-corrected-client×8 |
| `docs/fern-measurements/worked-examples/contradicted-union-variant/expected-literals` | identical | gate | 12 | example-contradicted-union-variant×10, fern-metadata-generator-config, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/worked-examples/contradicted-union-variant` | identical | gate | 37 | 2×R, example-contradicted-union-variant×10, reference-anchor-follows-corrected-client |
| `docs/fern-measurements/worked-examples/dangling-inline-unions/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/dangling-inline-unions` | identical | gate | 30 | 2×R, dangling-mapping-variant-fields×4 |
| `docs/fern-measurements/worked-examples/datetime-const-union/expected-literals` | identical | gate | 3 | const-member-over-unparseable-datetime×2, fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/datetime-const-union` | identical | gate | 36 | 2×R, const-member-over-unparseable-datetime×10 |
| `docs/fern-measurements/worked-examples/declared-date-examples/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/declared-date-examples` | identical | gate | 56 | 2×R, declared-timestamp-property-example×30 |
| `docs/fern-measurements/worked-examples/docstring-example-escapes/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/docstring-example-escapes` | identical | gate | 30 | 2×R, docstring-example-escapes×4 |
| `docs/fern-measurements/worked-examples/fenced-docstring-blanks/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/fenced-docstring-blanks` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/field-description-tabs/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/field-description-tabs` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/inline-enum-constraints/expected-literals` | identical | gate | 14 | fern-metadata-generator-config, pattern-narrowed-enum-example×13 |
| `docs/fern-measurements/worked-examples/inline-enum-constraints` | identical | gate | 39 | 2×R, pattern-narrowed-enum-example×13 |
| `docs/fern-measurements/worked-examples/inline-required-override/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/inline-required-override` | identical | gate | 44 | 2×R, inline-allof-required-override×10, markdown-omitted-required-argument×6, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/worked-examples/kept-blank-descriptions/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/kept-blank-descriptions` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/length-bounded-datetime-queries/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/length-bounded-datetime-queries` | identical | gate | 38 | 2×R, length-bounded-datetime-query-offset×12 |
| `docs/fern-measurements/worked-examples/multipart-datetime-parts/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/multipart-datetime-parts` | identical | gate | 52 | 2×R, declared-example-over-placeholder×12, multipart-datetime-part-text×10, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×2 |
| `docs/fern-measurements/worked-examples/nested-argument-widths/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/nested-argument-widths` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/nested-union-pairs/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/nested-union-pairs` | identical | gate | 36 | 2×R, schema-rejected-array-length-example×10 |
| `docs/fern-measurements/worked-examples/nullable-tagged-members/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/nullable-tagged-members` | identical | gate | 30 | 2×R, nested-discriminator-flat-wire×4 |
| `docs/fern-measurements/worked-examples/numeric-dict-pairs/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/numeric-dict-pairs` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/optional-enum-query-arrays/expected-literals` | identical | gate | 4 | declared-example-over-placeholder×3, fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/optional-enum-query-arrays` | identical | gate | 29 | 2×R, declared-example-over-placeholder×3 |
| `docs/fern-measurements/worked-examples/readme-list-map-items/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/readme-list-map-items` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/required-selector-arguments/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/required-selector-arguments` | identical | gate | 162 | 2×R, reference-anchor-follows-corrected-client×2, required-selector-body-arguments×124, unsatisfied-body-example-arguments×10 |
| `docs/fern-measurements/worked-examples/restated-reference-descriptions/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/restated-reference-descriptions` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/typeless-body-values/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/typeless-body-values` | identical | gate | 64 | 2×R, docstring-required-nullable-none×8, reference-anchor-follows-corrected-client×8, typeless-body-required-arguments×22 |
| `docs/fern-measurements/worked-examples/union-example-member/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/union-example-member` | identical | gate | 26 | 2×R |
| `docs/fern-measurements/worked-examples/unresolved-response-optional-body/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/unresolved-response-optional-body` | identical | gate | 42 | 2×R, reference-anchor-follows-corrected-client×6, required-body-fallback-argument×10 |
| `docs/fern-measurements/worked-examples/urlencoded-form-reference/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `docs/fern-measurements/worked-examples/urlencoded-form-reference` | identical | gate | 28 | 2×R, request-alias-reference-parameters×2 |
| `docs/openapi-surface/authored-probes/353-method-optional-array` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/353-method-required-array` | identical | gate | 17 | R, readme-abbreviated-call-arguments×4 |
| `docs/openapi-surface/authored-probes/353-promoted-required-array` | identical | gate | 24 | R, non-string-client-header-example×6, readme-constructor-required-header×5 |
| `docs/openapi-surface/authored-probes/353-solo-required-array` | identical | gate | 21 | R, non-string-client-header-example×4, readme-constructor-required-header×4 |
| `docs/openapi-surface/authored-probes/353-string-default-control` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/353-string-default-probe` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/353-string-default-scalar` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/356-defs-pointer` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/356-defs-property` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/356-defs-required-property` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-allof-member` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-array-item` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-items-segment` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-map-value` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-property` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-request-body` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-required-property` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-absent-response-body` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/358-undeclared-head-properties-required` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/376-357-tag-only-operation-id` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/549-object-property-name-collision` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/549-request-property-name-collision` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/parity-property-anyof-composed-members` | identical | gate | 13 | R |
| `docs/openapi-surface/authored-probes/parity-required-query-array-examples` | identical | gate | 30 | R, map-query-parameter-example-key×3, object-query-parameter-form-style×3, reference-anchor-follows-corrected-client×2, required-query-array-example×9 |
| `docs/openapi-surface/authored-probes/parity-unrequired-tag-variant-classes` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/376-350-declared-type-name-blank` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/376-350-declared-type-name-shared` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/376-350-declared-type-name-slash` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/376-350-declared-type-name-tilde` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/376-350-declared-type-name` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/376-354-model-property-construct` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/allof-parent-body-order` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/array-item-inheritance-union` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/array-item-pointer-walk-oneof` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/atlas-untagged-inline-discriminator` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/auction-house-bids` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/avionics-booking` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/bakery-get-body-member` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/base-path-client-argument` | identical | gate | 15 | R, lifted-base-path-docs-examples×2 |
| `docs/openapi-surface/handwritten/beacon-registry-pages` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/beacon-signal-results` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/cargo-hold-pallets` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/circuit-readings` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/composition-index-pointer` | identical | gate | 27 | R, schema-rejected-name-example×14 |
| `docs/openapi-surface/handwritten/courier-consignment-variants` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/courier-delivery-hooks` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/declared-rename-control` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/openapi-surface/handwritten/discriminated-variant-date-value-snippet` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/dock-yard-bookings` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/dormant-sensor-unions` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/empty-path-segment-double-slash-kept` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/enum-media-selection` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/enum-union-body-example-first-member-value` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/error-body-shapes` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/event-stream-binary-download` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/event-stream-const-tagged-union` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/event-stream-item-schema` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/ferry-desk-header-collision` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/ferry-mapping-outside-schemas` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/ferry-slot-query` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/film-shot-planner` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/format-scalar-bodies` | identical | gate | 30 | R, schema-rejected-placeholder-string-example×17 |
| `docs/openapi-surface/handwritten/fortune-cookie-const` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/garden-crown` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/glaze-ledger-coats` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/greenhouse-undiscriminated-unions` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/greenhouse-vents` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/grid-valve-console` | identical | gate | 18 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, repeated-credential-example-keyword×3 |
| `docs/openapi-surface/handwritten/group-path-ending-in-api-nested-package` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/harbor-signal-null` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/harbour-pilot-regions` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/harbour-window` | identical | gate | 18 | R, pattern-narrowed-enum-example×5 |
| `docs/openapi-surface/handwritten/http-dpop-unrequired` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/http-mutual-unrequired` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/http-negotiate-unrequired` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/impedance-complex-reading` | identical | gate | 19 | R, escaped-type-shadowing-field, readme-escaped-method-call×4, reference-heading-escaped-method-name |
| `docs/openapi-surface/handwritten/inline-anyof-variants` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/inline-body-readonly-own-overlap` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/inline-oneof-variants` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/inline-property-unions` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/invoice-renderer` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/json-request-shapes` | identical | gate | 15 | R, binary-json-body-example×2 |
| `docs/openapi-surface/handwritten/kiln-array-mode` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/kiln-array-variants` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/kiln-firing-curves` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/kiln-nested-reason` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/kiln-variant-trigger` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/lamp-room-log` | identical | gate | 20 | R, empty-namespace-package×7 |
| `docs/openapi-surface/handwritten/ledger-records-offset` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/literal-enum-value-quote-escaping` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/locker-archive-hosts` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/locker-bank-claims` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/lunar-null-labels` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/material-register` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/measurement-phase` | identical | gate | 21 | R, pattern-narrowed-enum-example×8 |
| `docs/openapi-surface/handwritten/meter-reader-gateway` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/handwritten/multipart-alias-object` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `docs/openapi-surface/handwritten/multipart-inline-object-part-json-encoded` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/multipart-json-module` | identical | gate | 16 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2 |
| `docs/openapi-surface/handwritten/multipart-part-encoding-charset-tuple` | identical | gate | 32 | 2×R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×4 |
| `docs/openapi-surface/handwritten/nested-array-discriminated-unions` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/nested-array-elements` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/nullable-query-union-items` | identical | gate | 14 | R, nullable-items-docs |
| `docs/openapi-surface/handwritten/observatory-base-path` | identical | gate | 16 | R, fern-metadata-generator-config, lifted-base-path-docs-examples×2 |
| `docs/openapi-surface/handwritten/observatory-client-date` | identical | gate | 16 | R, date-header-constructor-example, fern-metadata-generator-config, reference-anchor-follows-corrected-client |
| `docs/openapi-surface/handwritten/observatory-client-variable` | identical | gate | 16 | R, fern-metadata-generator-config, sdk-variable-docs-examples×2 |
| `docs/openapi-surface/handwritten/observatory-example-arrays` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/observatory-nullable-query` | identical | gate | 15 | R, fern-metadata-generator-config, nullable-items-docs |
| `docs/openapi-surface/handwritten/observatory-query-extensions` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/openapi-surface/handwritten/observatory-unlocated-parameter` | identical | gate | 14 | R, fern-metadata-generator-config |
| `docs/openapi-surface/handwritten/odometer-reading` | identical | gate | 66 | 2×R, int64-example-rounded-out-of-range×40 |
| `docs/openapi-surface/handwritten/orbit-ground-stations` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/parcel-courier-desk` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/parcel-response` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/passport-scan` | identical | gate | 30 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×2 |
| `docs/openapi-surface/handwritten/prompt-variable` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/property-sole-anyof-composed-member` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/property-sole-anyof-empty-object-member` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/property-sole-oneof-composed-member` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/property-sole-oneof-empty-object-member` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/query-array-items-union` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/query-param-ref-to-enum-or-array-union-converted` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/quiz-nullable-response-union` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/ref-pointer-ignored-head` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/ref-pointer-walk` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/request-media-methods` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/required-marker-point` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/required-param-and-body-defaults-ignored` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/rfid-door-panel` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/same-primitive-union-components` | identical | gate | 18 | R, schema-rejected-name-example×5 |
| `docs/openapi-surface/handwritten/sampling-branches` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/seismic-trace-export` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/sensor-batch-query` | identical | gate | 34 | 2×R, nullable-items-docs×8 |
| `docs/openapi-surface/handwritten/signal-box-relays` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/slashless-json-response` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/stream-condition-ref-body-header` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/stream-condition-shared-body` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/stream-condition-union-body` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/stream-error-status-raises-typed-error` | identical | gate | 28 | 2×R, stream-reference-return-type×2 |
| `docs/openapi-surface/handwritten/streaming-extension-boolean` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/streaming-extension-sse-format` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/streaming-extension-terminator` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/handwritten/string-body-example-backslash-escaped` | identical | gate | 30 | 2×R, docstring-example-escapes×4 |
| `docs/openapi-surface/handwritten/suffixed-status-keys` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/survey-map-value-union` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/telescope-renamed-discriminant` | identical | gate | 50 | 2×R, exclusive-union-example-member×20, reference-anchor-follows-corrected-client×4 |
| `docs/openapi-surface/handwritten/tidepool-survey-log` | identical | gate | 15 | R, wrapped-union-member-docs-example×2 |
| `docs/openapi-surface/handwritten/tram-route-query` | identical | gate | 32 | 2×R, object-query-parameter-form-style×6 |
| `docs/openapi-surface/handwritten/transcript-format-part` | identical | gate | 34 | 2×R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×6 |
| `docs/openapi-surface/handwritten/twin-key-relay` | identical | gate | 18 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, repeated-credential-example-keyword×3 |
| `docs/openapi-surface/handwritten/union-of-enum-ref-const-and-string-members` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/union-sample` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/verified-seal` | identical | gate | 13 | R |
| `docs/openapi-surface/handwritten/water-pump-station` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/handwritten/weather-radar-stream` | identical | gate | 28 | 2×R, stream-reference-return-type×2 |
| `docs/openapi-surface/handwritten/woven-thread` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/annotated-ref-target-closed-object` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/annotated-ref-target-composed` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/annotated-ref-target-oneof` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/annotated-ref-target-string-const` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/anyof-array-variant-anyof-nullable-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/anyof-array-variant-closed-object-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/anyof-array-variant-empty-object-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/anyof-array-variant-oneof-nullable-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/anyof-array-variant-struct-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/anyof-sole-member` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/apiKey-query` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/array-item-pointer-walk-anyof` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/boolean-schema-true` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/boolean-schema-true-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/byte-text-response` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/byte-text-response-controls` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/components-pathItems` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/const-boolean` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/const-integer` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/contains` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/cookie-array` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/cookie-object` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/dependent-schemas` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/dollar-anchor` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/dollar-dynamic-anchor` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/dollar-dynamic-ref` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/dollar-vocabulary` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/empty-model-media-example` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/empty-model-media-example-no-media-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/encoding-allow-reserved` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/encoding-allow-reserved-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/encoding-explode` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/encoding-explode-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/enum-member-float` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/enum-member-object` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/explode-true-simple-header` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/explode-true-simple-header-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/explode-true-simple-path` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/explode-true-simple-path-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-callback` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-callback-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-components` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-components-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-discriminator` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-discriminator-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-encoding` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-encoding-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-example` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-example-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-external-docs` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-external-docs-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-header` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-header-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-license` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-license-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-link` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-link-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-media-type` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-media-type-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-oauth-flow` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/extension-oauth-flow-control` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/extension-oauth-flows` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/extension-oauth-flows-control` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/extension-request-body` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-request-body-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-responses` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-responses-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-server` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-server-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-server-variable` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-server-variable-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-xml` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/extension-xml-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-assertion-vocabulary` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-assertion-vocabulary-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-idn-email` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-idn-hostname` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-ipv6` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-iri` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-iri-reference` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/format-relative-json-pointer` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/harbor-nullable-inline-object` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/probe-expected/header-allow-reserved` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/header-deprecated` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/http-concealed` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-digest` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-gnap` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-hoba` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-oauth` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-privatetoken` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-scram-sha-1` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-scram-sha-256` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/http-vapid` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `docs/openapi-surface/probe-expected/json-binary-path` | identical | gate | 16 | R, binary-json-body-example×3 |
| `docs/openapi-surface/probe-expected/kitchen-nested-mapping-target` | identical | gate | 48 | 2×R, exclusive-union-example-member×20, reference-anchor-follows-corrected-client×2 |
| `docs/openapi-surface/probe-expected/label-array-or-object` | identical | gate | 16 | R, list-path-parameter-example×3 |
| `docs/openapi-surface/probe-expected/library-union-shared-fields` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/probe-expected/link-description` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/link-requestBody` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/link-server` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/matrix-array` | identical | gate | 16 | R, list-path-parameter-example×3 |
| `docs/openapi-surface/probe-expected/matrix-object` | identical | gate | 15 | R, object-path-parameter-docstring-example×2 |
| `docs/openapi-surface/probe-expected/max-contains` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/meadow-tag-code` | identical | gate | 18 | R, schema-rejected-placeholder-string-example×5 |
| `docs/openapi-surface/probe-expected/min-contains` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/multiple-of` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/museum-titled-array-items` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/probe-expected/nonascii-info-title` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/nonascii-info-title-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-annotated-ref-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-anyof-discriminated-union-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-anyof-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-anyof-nullable-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-closed-object-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-composed-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-array-variant-empty-object-item` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/oneof-bare-object-example-variant` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/param-content-cookie` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/param-content-path` | identical | gate | 18 | R, content-parameter-json-example×5 |
| `docs/openapi-surface/probe-expected/parameter-style-form-cookie-scalar` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/parameter-style-matrix-path-scalar` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/parameter-style-simple-path-object` | identical | gate | 16 | R, object-path-parameter-docstring-example×2, reference-anchor-follows-corrected-client |
| `docs/openapi-surface/probe-expected/pharmacy-nullable-scalar-unions` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/probe-expected/pipeDelimited-array` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/pipeDelimited-object` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/property-sole-anyof-closed-object-member` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/property-sole-anyof-struct-member` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/property-sole-oneof-closed-object-member` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/range-1XX` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/range-3XX` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/range-4XX` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/range-5XX` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/ref-pointer-undeclared-component-head` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/reference-summary` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/reference-summary-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-fractional-on-integer` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-fractional-on-integer-event-stream-control` | identical | gate | 14 | R, stream-reference-return-type |
| `docs/openapi-surface/probe-expected/schema-example-fractional-on-integer-no-example-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-fractional-on-integer-optional-request-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-on-ref-to-enum` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-on-ref-to-enum-no-example-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-on-ref-to-object` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-on-ref-to-object-no-example-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-on-ref-to-union` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/schema-example-on-ref-to-union-no-example-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/server-description-multiword` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/servers-three-levels` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/shelf-labels-map-variants` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/spaceDelimited-object` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/thermostat-nullable-member` | identical | gate | 26 | 2×R |
| `docs/openapi-surface/probe-expected/trace-operation` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/unevaluated-items` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/xml-prefix` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/xml-prefix-control` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/xml-request` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/xml-response` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/xml-wrapped` | identical | gate | 13 | R |
| `docs/openapi-surface/probe-expected/xml-wrapped-control` | identical | gate | 13 | R |
| `tests/fixtures/6-dot-authentiqio.appspot.com/expected` | identical | gate | 13 | R |
| `tests/fixtures/ably-sdk-test-proxy/expected` | identical | gate | 13 | R |
| `tests/fixtures/adyen-acs-notification/expected` | identical | gate | 13 | R |
| `tests/fixtures/adyen-capital/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/adyen-capital/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/adyen-managed-risk-notification/expected` | identical | gate | 13 | R |
| `tests/fixtures/adyen-report-notification/expected` | identical | gate | 13 | R |
| `tests/fixtures/agco-ats/expected` | identical | gate | 19 | R, schema-rejected-name-example×6 |
| `tests/fixtures/ahasend-api/expected` | identical | gate | 397 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×369 |
| `tests/fixtures/ahasend-api/expected-literals` | identical | gate | 122 | fern-metadata-generator-config, schema-rejected-name-example×121 |
| `tests/fixtures/airbyte.local-config/expected` | identical | gate | 305 | R, readme-environment-constructor-arguments, schema-rejected-name-example×291 |
| `tests/fixtures/alma-france/expected` | identical | gate | 17 | R, readme-environment-constructor-arguments, schema-rejected-name-example×3 |
| `tests/fixtures/amazonaws.com-cloudformation/expected` | identical | gate | 204 | R, init-type-checking-import-order, object-query-parameter-form-style×41, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×130, required-query-array-example×12, schema-rejected-name-example×3, schema-rejected-sized-string-example×3 |
| `tests/fixtures/amazonaws.com-cloudfront/expected` | identical | gate | 23 | R, readme-environment-constructor-arguments, schema-rejected-name-example×9 |
| `tests/fixtures/amrc-acs-directory/expected` | identical | gate | 114 | 2×R, readme-environment-constructor-arguments×2, request-alias-reference-parameters×2, schema-rejected-name-example×84 |
| `tests/fixtures/amrc-acs-directory/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/anchore.io/expected` | identical | gate | 16 | R, body-query-parameter-value, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `tests/fixtures/andreychh-coopera/expected` | identical | gate | 68 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×40 |
| `tests/fixtures/andreychh-coopera/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/apache.org-airflow/expected` | identical | gate | 15 | R, body-query-parameter-value, readme-environment-constructor-arguments |
| `tests/fixtures/apache.org-qakka/expected` | identical | gate | 13 | R |
| `tests/fixtures/apache.org/expected` | identical | gate | 15 | R, body-query-parameter-value, readme-environment-constructor-arguments |
| `tests/fixtures/api-evangelist-pinecone-inference/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/api-evangelist-pinecone-inference/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/api-openverse-org/expected` | identical | gate | 49 | R, readme-environment-constructor-arguments, schema-rejected-name-example×35 |
| `tests/fixtures/apicurio.local-registry/expected` | identical | gate | 43 | R, binary-body-example×18, wildcard-binary-body-raw-content×12 |
| `tests/fixtures/apideck.com-accounting/expected` | identical | gate | 31 | R, cyclic-alias-forward-ref×7, readme-environment-constructor-arguments, reference-heading-escaped-method-name×10 |
| `tests/fixtures/apideck.com-ats/expected` | identical | gate | 16 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name×2 |
| `tests/fixtures/apideck.com-connector/expected` | identical | gate | 20 | R, readme-environment-constructor-arguments, readme-escaped-method-call×4, reference-heading-escaped-method-name×2 |
| `tests/fixtures/apideck.com-crm/expected` | identical | gate | 22 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name×8 |
| `tests/fixtures/apideck.com-customer-support/expected` | identical | gate | 15 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name |
| `tests/fixtures/apideck.com-ecommerce/expected` | identical | gate | 21 | R, readme-environment-constructor-arguments, readme-escaped-method-call×4, reference-heading-escaped-method-name×3 |
| `tests/fixtures/apideck.com-ecosystem-client-class-name/expected` | identical | gate | 14 | R, fern-metadata-generator-config |
| `tests/fixtures/apideck.com-ecosystem/expected` | identical | gate | 13 | R |
| `tests/fixtures/apideck.com-file-storage/expected` | identical | gate | 24 | R, binary-body-example×6, readme-environment-constructor-arguments, reference-heading-escaped-method-name×4 |
| `tests/fixtures/apideck.com-hris/expected` | identical | gate | 22 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name×8 |
| `tests/fixtures/apideck.com-issue-tracking/expected` | identical | gate | 15 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name |
| `tests/fixtures/apideck.com-lead/expected` | identical | gate | 15 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name |
| `tests/fixtures/apideck.com-proxy/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/apideck.com-sms/expected` | identical | gate | 15 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name |
| `tests/fixtures/apideck.com-vault/expected` | identical | gate | 18 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name×4 |
| `tests/fixtures/apideck.com-webhook/expected` | identical | gate | 15 | R, readme-environment-constructor-arguments, reference-heading-escaped-method-name |
| `tests/fixtures/apis.guru/expected` | identical | gate | 13 | R |
| `tests/fixtures/apivideo-android-uploader/expected` | identical | gate | 23 | R, multipart-object-required-file-example, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×2, schema-rejected-declared-example×6 |
| `tests/fixtures/appwrite.io-client/expected` | identical | gate | 20 | R, readme-environment-constructor-arguments, schema-rejected-name-example×6 |
| `tests/fixtures/appwrite.io-server/expected` | identical | gate | 20 | R, readme-environment-constructor-arguments, schema-rejected-name-example×6 |
| `tests/fixtures/audience-filter-strict/expected` | identical | gate | 13 | R |
| `tests/fixtures/audience-filter-strict/expected-flat` | identical | gate | 12 | discriminated-union-v1-wire-keys, flat-reference-link-target, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/audience-filter/expected` | identical | gate | 13 | R |
| `tests/fixtures/audiobookshelf/expected` | identical | gate | 33 | R, readme-environment-constructor-arguments, schema-rejected-name-example×14, schema-rejected-placeholder-string-example×5 |
| `tests/fixtures/auth-schemes/expected` | identical | gate | 13 | R |
| `tests/fixtures/auto-agent-protocol/expected` | identical | gate | 13 | R |
| `tests/fixtures/aws-importexport/expected` | identical | gate | 25 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×8, required-query-array-example×3 |
| `tests/fixtures/aws-mobileanalytics/expected` | identical | gate | 29 | 2×R, fern-metadata-generator-config, readme-environment-constructor-arguments×2 |
| `tests/fixtures/aws-mobileanalytics/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/azure-databox-management/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/azure-databox-management/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/basic-auth/expected` | identical | gate | 13 | R |
| `tests/fixtures/benchling-api-v2-alpha/expected` | identical | gate | 65 | 2×R, allof-required-body-argument×5, dangling-mapping-variant-fields×2, docstring-required-nullable-none×2, object-query-parameter-form-style×6, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×16, schema-rejected-array-length-example×6 |
| `tests/fixtures/benchling-api-v2-alpha/expected-literals` | identical | gate | 26 | allof-required-body-argument, docstring-required-nullable-none×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×16, schema-rejected-array-length-example×6 |
| `tests/fixtures/billie-entry/expected` | identical | gate | 26 | R, readme-environment-constructor-arguments, schema-rejected-name-example×12 |
| `tests/fixtures/billie/expected` | identical | gate | 26 | R, readme-environment-constructor-arguments, schema-rejected-name-example×12 |
| `tests/fixtures/bintable.com/expected` | identical | gate | 13 | R |
| `tests/fixtures/blackadi-oauth2/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/blufiles-api/expected` | identical | gate | 32 | 2×R, schema-rejected-name-example×6 |
| `tests/fixtures/blufiles-api/expected-literals` | identical | gate | 7 | fern-metadata-generator-config, schema-rejected-name-example×6 |
| `tests/fixtures/bracketed-property-names/expected` | identical | gate | 13 | R |
| `tests/fixtures/braintrust-dev/expected` | identical | gate | 539 | 2×R, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×6, schema-rejected-name-example×480, unsatisfied-body-example-arguments×25 |
| `tests/fixtures/braintrust-dev/expected-literals` | identical | gate | 192 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×6, schema-rejected-name-example×180, unsatisfied-body-example-arguments×5 |
| `tests/fixtures/breizhsport-catalogue/expected` | identical | gate | 13 | R |
| `tests/fixtures/buildrelay/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/bungie.net/expected` | identical | gate | 33 | R, empty-namespace-package×19, readme-environment-constructor-arguments |
| `tests/fixtures/bunq.com/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/byautomata.io/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/canonical-test-observer/expected` | identical | gate | 47 | 2×R, schema-rejected-name-example×21 |
| `tests/fixtures/canonical-test-observer/expected-literals` | identical | gate | 10 | fern-metadata-generator-config, schema-rejected-name-example×9 |
| `tests/fixtures/chaingateway-io/expected` | identical | gate | 13 | R |
| `tests/fixtures/chat-rest-api/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/chrome-webstatus-backend/expected` | identical | gate | 34 | 2×R, binary-body-example×3, readme-environment-constructor-arguments×2, schema-rejected-name-example×3 |
| `tests/fixtures/chrome-webstatus-backend/expected-literals` | identical | gate | 7 | binary-body-example×3, fern-metadata-generator-config, schema-rejected-name-example×3 |
| `tests/fixtures/client-class-name/expected` | identical | gate | 14 | R, fern-metadata-generator-config |
| `tests/fixtures/client-class-name/expected-flat` | identical | gate | 14 | discriminated-union-v1-wire-keys, fern-metadata-generator-config, flat-reference-link-target×2, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/color.pizza/expected` | identical | gate | 13 | R |
| `tests/fixtures/confluent-kafka-connect/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/contribly-com/expected` | identical | gate | 34 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-placeholder-string-example×6 |
| `tests/fixtures/contribly-com/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/cookie-parameters/expected` | identical | gate | 13 | R |
| `tests/fixtures/cphos-ai-question/expected` | identical | gate | 26 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×11, stream-reference-return-type |
| `tests/fixtures/cradl/expected` | identical | gate | 138 | R, alias-quoted-forward-names×4, closed-empty-object-example×3, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×69, schema-rejected-name-example×9, unsatisfied-body-example-arguments×39 |
| `tests/fixtures/crozier-property-name/expected` | identical | gate | 13 | R |
| `tests/fixtures/crozier-sdk-extensions/expected` | identical | gate | 14 | R, stream-reference-return-type |
| `tests/fixtures/cyberark-conjur-api/expected` | identical | gate | 13 | R |
| `tests/fixtures/cyclonedx-transparency-exchange/expected` | identical | gate | 70 | R, readme-environment-constructor-arguments, schema-rejected-name-example×56 |
| `tests/fixtures/daniweb-connect/expected` | identical | gate | 89 | R, bracket-query-parameter-call-keyword×32, colliding-component-own-class×7, list-path-parameter-example×36, readme-environment-constructor-arguments |
| `tests/fixtures/dashy-route-api/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/dashy-route-api/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/deepsearch-ds-v2/expected` | identical | gate | 20 | R, readme-environment-constructor-arguments, schema-rejected-name-example×6 |
| `tests/fixtures/descope-authzcache/expected` | identical | gate | 13 | R |
| `tests/fixtures/digit-leading-property/expected` | identical | gate | 13 | R |
| `tests/fixtures/dipjyotimetia-friday/expected` | identical | gate | 13 | R |
| `tests/fixtures/discord-com/expected` | identical | gate | 895 | R, readme-environment-constructor-arguments, recursive-alias-named-type, schema-rejected-array-length-example×3, schema-rejected-name-example×865, schema-rejected-number-example×12 |
| `tests/fixtures/discourse.local/expected` | identical | gate | 18 | R, docstring-example-escapes×2, schema-rejected-name-example×3 |
| `tests/fixtures/discriminated-unions/expected` | identical | gate | 13 | R |
| `tests/fixtures/dnd5eapi.co/expected` | identical | gate | 13 | R |
| `tests/fixtures/docu-goapiserver/expected` | identical | gate | 92 | R, readme-environment-constructor-arguments, schema-rejected-name-example×78 |
| `tests/fixtures/dot-ai/expected` | identical | gate | 27 | R, init-type-checking-import-order, schema-rejected-declared-example×9, schema-rejected-name-example×3, stream-reference-return-type |
| `tests/fixtures/dystore-api/expected` | identical | gate | 106 | 2×R, docstring-example-escapes×16, emoji-tag-reference-identifiers×62, readme-environment-constructor-arguments×2 |
| `tests/fixtures/dystore-api/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/ebusd/expected` | identical | gate | 32 | 2×R, schema-rejected-name-example×6 |
| `tests/fixtures/ebusd/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/ecommerce-ai-skills-runtime/expected` | identical | gate | 301 | 2×R, closed-empty-object-example×6, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×40, schema-rejected-array-length-example×18, schema-rejected-name-example×191, schema-rejected-number-example×12, stream-reference-return-type, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/ecommerce-ai-skills-runtime/expected-literals` | identical | gate | 276 | closed-empty-object-example×6, fern-metadata-generator-config, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×40, schema-rejected-array-length-example×18, schema-rejected-name-example×191, schema-rejected-number-example×12, stream-reference-return-type, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/ego-microservices/expected` | identical | gate | 21 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2, schema-rejected-name-example×5 |
| `tests/fixtures/electric-sql/expected` | identical | gate | 15 | R, docstring-example-escapes×2 |
| `tests/fixtures/embedpdf-cloudpdf/expected` | identical | gate | 111 | R, docstring-required-nullable-none×2, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×15, schema-rejected-name-example×74, schema-rejected-number-example×3, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/enum-name-sanitization/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/enum-name-sanitization/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/enum-query-param/expected` | identical | gate | 34 | 2×R, discriminated-union-v1-wire-keys, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, xml-model-response-field-names |
| `tests/fixtures/enum-query-param/expected-default-max-retries` | identical | gate | 6 | fern-metadata-generator-config, sdk-identity-header-prefix×5 |
| `tests/fixtures/enum-query-param/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/enum-receiver-collision/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/enum-receiver-collision/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/eos.local-extra-fields-forbid/expected` | identical | gate | 14 | R, fern-metadata-generator-config |
| `tests/fixtures/eos.local-extra-fields-forbid/expected-flat` | identical | gate | 16 | discriminated-union-v1-wire-keys, fern-metadata-generator-config, flat-reference-link-target×4, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/eos.local/expected` | identical | gate | 13 | R |
| `tests/fixtures/eozilla/expected` | identical | gate | 13 | R |
| `tests/fixtures/eqivo-apostrophe-enums/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/eqivo-apostrophe-enums/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/ere-ps-app/expected` | identical | gate | 62 | R, cyclic-alias-forward-ref×49 |
| `tests/fixtures/error-responses/expected` | identical | gate | 13 | R |
| `tests/fixtures/esp32-streamline-bridge/expected` | identical | gate | 39 | R, schema-rejected-name-example×26 |
| `tests/fixtures/etsi.local-mec010-2_apppkgmgmt/expected` | identical | gate | 19 | R, schema-rejected-name-example×6 |
| `tests/fixtures/exa-gate/expected` | identical | gate | 15 | R, readme-environment-constructor-arguments, stream-reference-return-type |
| `tests/fixtures/f5-appsvcs-templates/expected` | identical | gate | 30 | R, optional-array-request-body×9, reference-anchor-follows-corrected-client×5, schema-rejected-name-example×3 |
| `tests/fixtures/farmvibes-ai/expected` | identical | gate | 50 | 2×R, schema-rejected-name-example×24 |
| `tests/fixtures/farmvibes-ai/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/fergus/expected` | identical | gate | 50 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×18, schema-rejected-name-example×6, schema-rejected-number-example×3, unsatisfied-body-example-arguments×9 |
| `tests/fixtures/fiware-context-generator/expected` | identical | gate | 13 | R |
| `tests/fixtures/flask-example-heroku/expected` | identical | gate | 13 | R |
| `tests/fixtures/fletch-mcp/expected` | identical | gate | 23 | R, readme-environment-constructor-arguments, schema-rejected-number-example×9 |
| `tests/fixtures/flowdapt/expected` | identical | gate | 13 | R |
| `tests/fixtures/folio-mod-authtoken/expected` | identical | gate | 16 | R, schema-rejected-name-example×3 |
| `tests/fixtures/form-bodies/expected` | identical | gate | 16 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2 |
| `tests/fixtures/formbricks/expected` | identical | gate | 28 | R, docstring-required-nullable-none×4, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×4, schema-rejected-name-example×6 |
| `tests/fixtures/frankfurter/expected` | identical | gate | 13 | R |
| `tests/fixtures/free5gc-namf-communication/expected` | identical | gate | 84 | R, multipart-related-content-type×6, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, schema-rejected-name-example×54, unsatisfied-body-example-arguments×9 |
| `tests/fixtures/free5gc-pdu-session/expected` | identical | gate | 923 | R, digit-leading-property-example-keyword×10, multipart-related-content-type×6, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×5, schema-rejected-name-example×813, unsatisfied-body-example-arguments×75 |
| `tests/fixtures/ft-aslan-downite/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/ft-aslan-downite/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/g4brym-download-manager/expected` | identical | gate | 13 | R |
| `tests/fixtures/gambitcomm.local-mimic/expected` | identical | gate | 18 | R, list-path-parameter-example×3, readme-environment-constructor-arguments, reference-heading-escaped-method-name |
| `tests/fixtures/geoserver-oseo-stac/expected` | identical | gate | 74 | 2×R, object-query-parameter-form-style×48 |
| `tests/fixtures/geoserver-oseo-stac/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/get-a-room/expected` | identical | gate | 112 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×78, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/get-a-room/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/go-kratos-casbin-admin/expected` | identical | gate | 13 | R |
| `tests/fixtures/go-kratos-examples-blog/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/go-kratos-examples-blog/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/googleapis-monitoring-v1/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/googleapis-servicebroker/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/googleapis-speech-v2beta1/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/googleapis-speech-v2beta1/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/googleapis-youtubeanalytics-v1/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/googleapis-youtubeanalytics-v1/expected-flat` | identical | gate | 11 | discriminated-union-v1-wire-keys, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/googleapis-youtubeanalytics-v1/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/grantly/expected` | identical | gate | 51 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×23 |
| `tests/fixtures/grantly/expected-literals` | identical | gate | 16 | fern-metadata-generator-config, schema-rejected-name-example×15 |
| `tests/fixtures/groupe-psa/expected` | identical | gate | 35 | 2×R, readme-environment-constructor-arguments, schema-rejected-name-example×8 |
| `tests/fixtures/groupe-psa/expected-literals` | identical | gate | 10 | fern-metadata-generator-config, readme-environment-constructor-arguments, schema-rejected-name-example×8 |
| `tests/fixtures/happy-hamster/expected` | identical | gate | 38 | 2×R, nullable-items-docs, object-query-parameter-form-style×10, readme-environment-constructor-arguments |
| `tests/fixtures/happy-hamster/expected-literals` | identical | gate | 3 | fern-metadata-generator-config, nullable-items-docs, readme-environment-constructor-arguments |
| `tests/fixtures/hasura-metadata/expected` | identical | gate | 32 | 2×R, cyclic-alias-forward-ref×6 |
| `tests/fixtures/hasura-metadata/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/helios-verifiable-api/expected` | identical | gate | 28 | R, schema-rejected-name-example×15 |
| `tests/fixtures/helixdb-http-api/expected` | identical | gate | 24 | R, alias-quoted-forward-names×3, boolean-header-wire-text×6, readme-environment-constructor-arguments, recursive-alias-named-type |
| `tests/fixtures/hse/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/hse/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/http-toolkit/expected` | identical | gate | 13 | R |
| `tests/fixtures/huatuo-node-tree/expected` | identical | gate | 17 | R, schema-rejected-name-example×3, stream-reference-return-type |
| `tests/fixtures/huatuo-node/expected` | identical | gate | 17 | R, schema-rejected-name-example×3, stream-reference-return-type |
| `tests/fixtures/huatuo-server/expected` | identical | gate | 13 | R |
| `tests/fixtures/hubspot-events/expected` | identical | gate | 19 | R, object-query-parameter-form-style×5, readme-environment-constructor-arguments |
| `tests/fixtures/ideaconsult-enanomapper/expected` | identical | gate | 14 | R, bracket-query-parameter-call-keyword |
| `tests/fixtures/ingef-conquery/expected` | identical | gate | 42 | 2×R, dangling-mapping-variant-fields×2, readme-environment-constructor-arguments×2, unlisted-union-variant-example×12 |
| `tests/fixtures/ingef-conquery/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/inline-array-request/expected` | identical | gate | 13 | R |
| `tests/fixtures/inline-request-response/expected` | identical | gate | 13 | R |
| `tests/fixtures/integer-enums/expected` | identical | gate | 18 | R, schema-rejected-number-example×5 |
| `tests/fixtures/jobster-api/expected` | identical | gate | 50 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×22 |
| `tests/fixtures/jobster-api/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/k8s-container-service-provider/expected` | identical | gate | 24 | R, body-query-parameter-value, schema-rejected-name-example×10 |
| `tests/fixtures/khoainats/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/komga/expected` | identical | gate | 42 | R, cyclic-alias-forward-ref×4, multipart-object-required-file-example×5, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×17, self-aliased-variant-value×2 |
| `tests/fixtures/kompaz-web-frontend/expected` | identical | gate | 78 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×2, schema-rejected-name-example×48 |
| `tests/fixtures/kompaz-web-frontend/expected-literals` | identical | gate | 27 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, schema-rejected-name-example×24 |
| `tests/fixtures/konfig-lucca-organization/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/kytos-sdntrace-cp/expected` | identical | gate | 13 | R |
| `tests/fixtures/langchain-agent-protocol/expected` | identical | gate | 54 | R, schema-rejected-name-example×39, stream-reference-return-type×2 |
| `tests/fixtures/langchain-agent-server/expected` | identical | gate | 354 | 2×R, collapsed-anyof-property-description×86, reference-anchor-follows-corrected-client×17, schema-rejected-name-example×215, stream-reference-return-type×5, unsatisfied-body-example-arguments×5 |
| `tests/fixtures/langchain-agent-server/expected-literals` | identical | gate | 71 | collapsed-anyof-property-description×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×17, schema-rejected-name-example×45, stream-reference-return-type×5, unsatisfied-body-example-arguments |
| `tests/fixtures/laposta/expected` | identical | gate | 55 | 2×R, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×12, unsatisfied-body-example-arguments×15 |
| `tests/fixtures/laposta/expected-literals` | identical | gate | 16 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×12, unsatisfied-body-example-arguments×3 |
| `tests/fixtures/letta/expected` | identical | gate | 91 | R, constant-header-docs-arguments, docstring-required-nullable-none×2, multipart-object-required-file-example×3, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×65, schema-rejected-name-example×6 |
| `tests/fixtures/listennotes/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/livepeer-ai-runner/expected` | identical | gate | 24 | R, multipart-object-required-file-example, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×9 |
| `tests/fixtures/loonfs/expected` | identical | gate | 46 | 2×R, closed-empty-object-example×5, schema-rejected-name-example×15 |
| `tests/fixtures/loonfs/expected-literals` | identical | gate | 5 | closed-empty-object-example, fern-metadata-generator-config, schema-rejected-name-example×3 |
| `tests/fixtures/lootlog-battlelog/expected` | identical | gate | 13 | R |
| `tests/fixtures/loris-dataquery/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/maif.local-otoroshi/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/malformed-property-schema/expected` | identical | gate | 13 | R |
| `tests/fixtures/marimo-client-class-name/expected` | identical | gate | 17 | R, fern-metadata-generator-config, schema-rejected-array-length-example×3 |
| `tests/fixtures/marimo-plugins/expected` | identical | gate | 316 | R, docstring-required-nullable-none×78, reference-anchor-follows-corrected-client×163, required-null-json-body×32, schema-rejected-array-length-example×30 |
| `tests/fixtures/marimo/expected` | identical | gate | 16 | R, schema-rejected-array-length-example×3 |
| `tests/fixtures/maximo-wxo-integration/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/mcp-handle/expected` | identical | gate | 40 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×12 |
| `tests/fixtures/mcp-handle/expected-literals` | identical | gate | 13 | fern-metadata-generator-config, schema-rejected-name-example×12 |
| `tests/fixtures/med-anvisa-price/expected` | identical | gate | 13 | R |
| `tests/fixtures/meow-sci-gatos-sim/expected` | identical | gate | 28 | 2×R, stream-reference-return-type×2 |
| `tests/fixtures/meow-sci-gatos-sim/expected-literals` | identical | gate | 3 | fern-metadata-generator-config, stream-reference-return-type×2 |
| `tests/fixtures/mermade-openapi-converter/expected` | identical | gate | 13 | R |
| `tests/fixtures/mi-music/expected` | identical | gate | 28 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×14 |
| `tests/fixtures/microcks.local/expected` | identical | gate | 31 | R, map-query-parameter-example-key×3, object-query-parameter-form-style×3, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×9, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/microsoft-adme-crs-converter/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/microsoft-adme-crs-converter/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/microsoft-adme-seismic/expected` | identical | gate | 70 | R, readme-environment-constructor-arguments, schema-rejected-declared-example×48, schema-rejected-name-example×8 |
| `tests/fixtures/millenium-falcon-challenge/expected` | identical | gate | 13 | R |
| `tests/fixtures/milvus-restful-v2-3/expected` | identical | gate | 117 | R, non-string-client-header-example×92, unsatisfied-body-example-arguments×12 |
| `tests/fixtures/milvus-restful-v2-4/expected` | identical | gate | 105 | R, non-string-client-header-example×92 |
| `tests/fixtures/milvus-vector-operations/expected` | identical | gate | 16 | R, schema-rejected-declared-example×3 |
| `tests/fixtures/mindee-ocr/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/missing-operation-id/expected` | identical | gate | 13 | R |
| `tests/fixtures/mistle-control-plane/expected` | identical | gate | 33 | R, docstring-required-nullable-none×2, reference-anchor-follows-corrected-client×15, schema-rejected-name-example×3 |
| `tests/fixtures/mnahkies-openapi-code-generator-e2e/expected` | identical | gate | 56 | 2×R, boolean-header-wire-text×8, object-query-parameter-form-style×10, reference-anchor-follows-corrected-client×2, schema-rejected-number-example×5, unsatisfied-body-example-arguments×5 |
| `tests/fixtures/mnahkies-openapi-code-generator-e2e/expected-literals` | identical | gate | 9 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, schema-rejected-number-example×5, unsatisfied-body-example-arguments |
| `tests/fixtures/mockserver/expected` | identical | gate | 48 | 2×R, cyclic-alias-forward-ref×8, docstring-example-escapes×14 |
| `tests/fixtures/mockserver/expected-literals` | identical | gate | 3 | docstring-example-escapes×2, fern-metadata-generator-config |
| `tests/fixtures/mosip-esignet/expected` | identical | gate | 17 | R, readme-environment-constructor-arguments, schema-rejected-name-example×3 |
| `tests/fixtures/ndw-accessibility-map/expected` | identical | gate | 13 | R |
| `tests/fixtures/nested-core-imports/expected` | identical | gate | 13 | R |
| `tests/fixtures/netbox.dev/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/netgsm-sms/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/nexmo-messages/expected` | identical | gate | 19 | R, declared-example-over-placeholder×5, readme-environment-constructor-arguments |
| `tests/fixtures/nextgen/expected` | identical | gate | 327 | R, reference-anchor-follows-corrected-client×144, unsatisfied-body-example-arguments×170 |
| `tests/fixtures/nimisampo/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/nimisampo/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/nixtla-timegpt/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/nixtla-timegpt/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/notion-mcp-server/expected` | identical | gate | 149 | 2×R, non-string-client-header-example×94, readme-environment-constructor-arguments×2, schema-rejected-name-example×27 |
| `tests/fixtures/notion-mcp-server/expected-literals` | identical | gate | 22 | fern-metadata-generator-config, non-string-client-header-example×6, schema-rejected-name-example×15 |
| `tests/fixtures/npq-registration/expected` | identical | gate | 24 | R, colliding-enum-member-names×2, object-query-parameter-form-style×3, readme-environment-constructor-arguments, schema-rejected-name-example×5 |
| `tests/fixtures/nvke-controller/expected` | identical | gate | 76 | 2×R, readme-environment-constructor-arguments, schema-rejected-name-example×49 |
| `tests/fixtures/nvke-controller/expected-literals` | identical | gate | 31 | fern-metadata-generator-config, readme-environment-constructor-arguments, schema-rejected-name-example×29 |
| `tests/fixtures/oal-example/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/oauth-client-credentials/expected` | identical | gate | 13 | R |
| `tests/fixtures/offchain-metadata-tools/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/offchain-metadata-tools/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/oip-web-api/expected` | identical | gate | 13 | R |
| `tests/fixtures/ollama-api/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/ollama-api/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/onevoice/expected` | identical | gate | 13 | R |
| `tests/fixtures/onmyshelf-api/expected` | identical | gate | 19 | R, digit-leading-method-reference-identifiers×6 |
| `tests/fixtures/openaire-graph/expected` | identical | gate | 13 | R |
| `tests/fixtures/openapi-generator-allof-extension-parent/expected` | identical | gate | 13 | R |
| `tests/fixtures/openapi-generator-composed-schema-lowering/expected` | identical | gate | 52 | 2×R, reference-anchor-follows-corrected-client×12, stream-reference-return-type×4, unsatisfied-body-example-arguments×10 |
| `tests/fixtures/openapi-generator-composed-schema-lowering/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/openapi-generator-model-deprecated/expected` | identical | gate | 13 | R |
| `tests/fixtures/openapi-generator-oneof-two-primitives/expected` | identical | gate | 18 | R, schema-rejected-placeholder-string-example×5 |
| `tests/fixtures/openapitools-csharp-allof/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/openapitools-csharp-allof/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/openbanking-brasil-directory/expected` | identical | gate | 23 | R, readme-environment-constructor-arguments, schema-rejected-name-example×9 |
| `tests/fixtures/openbanking-brasil-financings-rc8-8/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/openbanking-brasil-financings-rc8-8/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/openbanking.org.uk-account-info-openapi/expected` | identical | gate | 40 | R, colliding-component-own-class×26, readme-environment-constructor-arguments |
| `tests/fixtures/openbankingproject-ch-kundenbeziehung/expected` | identical | gate | 38 | R, readme-environment-constructor-arguments, schema-rejected-name-example×21, schema-rejected-number-example×3 |
| `tests/fixtures/opencodeui/expected` | identical | gate | 21 | R, schema-rejected-name-example×6, stream-reference-return-type×2 |
| `tests/fixtures/openepcis-dpp-ready/expected` | identical | gate | 33 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×10, repeated-credential-example-keyword×6, schema-rejected-name-example×3 |
| `tests/fixtures/openfigi.com/expected` | identical | gate | 36 | 2×R, discriminated-union-v1-wire-keys, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, readme-environment-constructor-arguments×2, root-field-model-wire-object, xml-model-response-field-names |
| `tests/fixtures/openfigi.com/expected-default-max-retries` | identical | gate | 6 | fern-metadata-generator-config, sdk-identity-header-prefix×5 |
| `tests/fixtures/openfigi.com/expected-literals` | identical | gate | 2 | fern-metadata-generator-config, readme-environment-constructor-arguments |
| `tests/fixtures/openfoodfacts-taxonomy-editor/expected` | identical | gate | 18 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×4 |
| `tests/fixtures/openiap-opencore/expected` | identical | gate | 32 | 2×R, readme-environment-constructor-arguments×2, request-alias-reference-parameters×4 |
| `tests/fixtures/openiap-opencore/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/openintegrationhub-secret-service/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/openlinksw-osdb/expected` | identical | gate | 13 | R |
| `tests/fixtures/openparser-ocr/expected` | identical | gate | 59 | 2×R, multipart-object-required-file-example×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×4, reference-heading-escaped-method-name×2, schema-rejected-name-example×23 |
| `tests/fixtures/openparser-ocr/expected-literals` | identical | gate | 14 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×4, reference-heading-escaped-method-name×2, schema-rejected-name-example×7 |
| `tests/fixtures/opentosca-license-engine/expected` | identical | gate | 13 | R |
| `tests/fixtures/operation-id-non-identifier/expected` | identical | gate | 13 | R |
| `tests/fixtures/osparc-director-v2/expected` | identical | gate | 200 | 2×R, collapsed-anyof-property-description×10, schema-rejected-name-example×164 |
| `tests/fixtures/osparc-director-v2/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/osparc-payments/expected` | identical | gate | 13 | R |
| `tests/fixtures/osparc-simcore-webserver/expected` | identical | gate | 490 | R, docstring-required-nullable-none×8, reference-anchor-follows-corrected-client×25, schema-rejected-name-example×441, schema-rejected-number-example×3 |
| `tests/fixtures/otoroshi/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/outreach/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/paloalto-code-technologies/expected` | identical | gate | 13 | R |
| `tests/fixtures/paloalto-cspm-alerts/expected` | identical | gate | 15 | R, body-query-parameter-value, readme-environment-constructor-arguments |
| `tests/fixtures/paloalto-cspm-reports/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/paloalto-cspm-search-manager/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/paloalto-remote-networks/expected` | identical | gate | 47 | R, readme-environment-constructor-arguments, schema-rejected-name-example×33 |
| `tests/fixtures/panoptes/expected` | identical | gate | 13 | R |
| `tests/fixtures/parcelis-api/expected` | identical | gate | 41 | 2×R, readme-environment-constructor-arguments, schema-rejected-name-example×14 |
| `tests/fixtures/parcelis-api/expected-literals` | identical | gate | 16 | fern-metadata-generator-config, readme-environment-constructor-arguments, schema-rejected-name-example×14 |
| `tests/fixtures/paypal-catalog-products/expected` | identical | gate | 15 | R, constant-header-docs-arguments, readme-environment-constructor-arguments |
| `tests/fixtures/peopledatalabs/expected` | identical | gate | 26 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×4, unsatisfied-body-example-arguments×8 |
| `tests/fixtures/portfoliooptimizer.io/expected` | identical | gate | 19 | R, readme-environment-constructor-arguments, schema-rejected-number-example×5 |
| `tests/fixtures/prometheus-x-edge-computing/expected` | identical | gate | 13 | R |
| `tests/fixtures/protoform-conformance/expected` | identical | gate | 13 | R |
| `tests/fixtures/psychic-spec-helpers-testapp/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/psychic-spec-helpers-testapp/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/pydantic-extra-fields/expected` | identical | gate | 14 | R, fern-metadata-generator-config |
| `tests/fixtures/pythinker-cli-web/expected` | identical | gate | 73 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×5, schema-rejected-name-example×40 |
| `tests/fixtures/pythinker-cli-web/expected-literals` | identical | gate | 14 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×5, schema-rejected-name-example×8 |
| `tests/fixtures/qontract-api/expected` | identical | gate | 13 | R |
| `tests/fixtures/qredence-fleet-rlm/expected` | identical | gate | 57 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×2, schema-rejected-name-example×34, sibling-bound-variant-value×6, stream-reference-return-type |
| `tests/fixtures/ramu-shogi/expected` | identical | gate | 70 | R, docstring-required-nullable-none×18, recursive-alias-named-type, reference-anchor-follows-corrected-client×5, schema-rejected-name-example×33 |
| `tests/fixtures/rapidata-identity/expected` | identical | gate | 107 | 2×R, client-package-module-shadow×45, colliding-enum-member-names×2, readme-environment-constructor-arguments×2, schema-rejected-name-example×32 |
| `tests/fixtures/rapidata-identity/expected-literals` | identical | gate | 36 | client-package-module-shadow×7, fern-metadata-generator-config, schema-rejected-name-example×28 |
| `tests/fixtures/raybot/expected` | identical | gate | 16 | R, schema-rejected-declared-example×3 |
| `tests/fixtures/readme-api-application-json/expected` | identical | gate | 13 | R |
| `tests/fixtures/recursive-types/expected` | identical | gate | 13 | R |
| `tests/fixtures/redhat.com-catalog_inventory/expected` | identical | gate | 94 | R, readme-environment-constructor-arguments, schema-rejected-name-example×80 |
| `tests/fixtures/redocly.com-museum/expected` | identical | gate | 17 | R, readme-environment-constructor-arguments, schema-rejected-name-example×3 |
| `tests/fixtures/registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-2e988128/expected` | identical | gate | 36 | 2×R, date-header-constructor-example×3, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-2e988128/expected-literals` | identical | gate | 7 | date-header-constructor-example, fern-metadata-generator-config, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-cea60d72/expected` | identical | gate | 36 | 2×R, date-header-constructor-example×3, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-agentic-commerce-protocol-agentic-commerce-protocol-cea60d72/expected-literals` | identical | gate | 7 | date-header-constructor-example, fern-metadata-generator-config, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-ai-riksarkivet-rask-672f1ef2/expected` | identical | gate | 34 | 2×R, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/registered-literals-ai-riksarkivet-rask-672f1ef2/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-amrc-factoryplus-documentation-be5e3789/expected` | identical | gate | 50 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×22 |
| `tests/fixtures/registered-literals-amrc-factoryplus-documentation-be5e3789/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-2f8c36b9/expected` | identical | gate | 59 | 2×R, multipart-object-required-file-example×4, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×14, schema-rejected-name-example×5, schema-rejected-number-example×3, schema-rejected-placeholder-string-example×5 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-2f8c36b9/expected-literals` | identical | gate | 20 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×14, schema-rejected-name-example, schema-rejected-number-example×3, schema-rejected-placeholder-string-example |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-468bf5ef/expected` | identical | gate | 34 | 2×R, schema-rejected-name-example×8 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-468bf5ef/expected-literals` | identical | gate | 5 | fern-metadata-generator-config, schema-rejected-name-example×4 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-608e22dc/expected` | identical | gate | 40 | 2×R, readme-environment-constructor-arguments×2, unquoted-timestamp-parameter-example×12 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-608e22dc/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-72fccf73/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-72fccf73/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-79291d99/expected` | identical | gate | 179 | 2×R, declared-timestamp-property-example×3, docstring-required-nullable-none×4, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×132, schema-rejected-name-example×12 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-79291d99/expected-literals` | identical | gate | 152 | declared-timestamp-property-example×3, docstring-required-nullable-none×4, fern-metadata-generator-config, reference-anchor-follows-corrected-client×132, schema-rejected-name-example×12 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-7edd79be/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-7edd79be/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-9031af6a/expected` | identical | gate | 126 | 2×R, reference-anchor-follows-corrected-client×18, unsatisfied-body-example-arguments×82 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-9031af6a/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-a0bd29a9/expected` | identical | gate | 262 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×234 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-a0bd29a9/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-cdcf7865/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-cdcf7865/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-d8d536ea/expected` | identical | gate | 1627 | 2×R, declared-example-over-placeholder×117, declared-examples-array-parameter-value×200, length-bounded-datetime-query-offset×276, nullable-items-docs×33, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×59, schema-rejected-declared-example×5, unquoted-timestamp-parameter-example×909 |
| `tests/fixtures/registered-literals-apis-guru-openapi-directory-d8d536ea/expected-literals` | identical | gate | 300 | declared-example-over-placeholder×69, declared-examples-array-parameter-value×40, fern-metadata-generator-config, nullable-items-docs×33, reference-anchor-follows-corrected-client×59, schema-rejected-declared-example, unquoted-timestamp-parameter-example×97 |
| `tests/fixtures/registered-literals-arpicato-messie-messenger-aa02af8d/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-arpicato-messie-messenger-aa02af8d/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-atacan-assemblyai-10ca68af/expected` | identical | gate | 29 | 2×R, readme-environment-constructor-arguments, recursive-alias-named-type×2 |
| `tests/fixtures/registered-literals-atacan-assemblyai-10ca68af/expected-literals` | identical | gate | 2 | fern-metadata-generator-config, readme-environment-constructor-arguments |
| `tests/fixtures/registered-literals-atacan-assemblyai-b306bf44/expected` | identical | gate | 30 | 2×R, readme-environment-constructor-arguments×2, recursive-alias-named-type×2 |
| `tests/fixtures/registered-literals-atacan-assemblyai-b306bf44/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-azure-samples-digitization-4f917fb1/expected` | identical | gate | 34 | 2×R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×7 |
| `tests/fixtures/registered-literals-azure-samples-digitization-4f917fb1/expected-literals` | identical | gate | 9 | fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×7 |
| `tests/fixtures/registered-literals-ballerina-platform-openapi-connectors-97a587f5/expected` | identical | gate | 36 | 2×R, multipart-object-required-file-example, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×4, reference-heading-escaped-method-name, schema-rejected-name-example×3 |
| `tests/fixtures/registered-literals-ballerina-platform-openapi-connectors-97a587f5/expected-literals` | identical | gate | 11 | fern-metadata-generator-config, multipart-object-required-file-example, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×4, reference-heading-escaped-method-name, schema-rejected-name-example×3 |
| `tests/fixtures/registered-literals-blues-notehub-js-9c5b2b63/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-blues-notehub-js-9c5b2b63/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-bytedance-sandboxfusion-0b64b21d/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-bytedance-sandboxfusion-0b64b21d/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-codosseum-org-backend-9fa232be/expected` | identical | gate | 30 | 2×R, readme-environment-constructor-arguments×2, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-codosseum-org-backend-9fa232be/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-confluentinc-schema-registry-sdk-go-aa65c204/expected` | identical | gate | 68 | 2×R, schema-rejected-array-length-example×42 |
| `tests/fixtures/registered-literals-confluentinc-schema-registry-sdk-go-aa65c204/expected-literals` | identical | gate | 43 | fern-metadata-generator-config, schema-rejected-array-length-example×42 |
| `tests/fixtures/registered-literals-core-ncsrd-katana-7ddfc420/expected` | identical | gate | 232 | 2×R, init-type-checking-import-order×2, schema-rejected-name-example×204 |
| `tests/fixtures/registered-literals-core-ncsrd-katana-7ddfc420/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-craftgodotdev-craftgo-d6e4a55a/expected` | identical | gate | 68 | 2×R, escaped-type-shadowing-field×2, multipart-object-required-file-example×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×4, schema-rejected-name-example×27, unsatisfied-body-example-arguments×5 |
| `tests/fixtures/registered-literals-craftgodotdev-craftgo-d6e4a55a/expected-literals` | identical | gate | 13 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×4, schema-rejected-name-example×7, unsatisfied-body-example-arguments |
| `tests/fixtures/registered-literals-crate-works-ro-crate-api-f2457da3/expected` | identical | gate | 37 | 2×R, minimal-worked-call-optional-parameter×5, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-crate-works-ro-crate-api-f2457da3/expected-literals` | identical | gate | 8 | fern-metadata-generator-config, minimal-worked-call-optional-parameter, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-cryptotyson-n8n-skyvern-117c4acb/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-cryptotyson-n8n-skyvern-117c4acb/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-crystalshards-monorepo-b29a3a4e/expected` | identical | gate | 42 | 2×R, declared-example-over-placeholder×6, multipart-object-required-file-example×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×6 |
| `tests/fixtures/registered-literals-crystalshards-monorepo-b29a3a4e/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-cyoda-cyoda-go-5ce9d613/expected` | identical | gate | 175 | 2×R, constant-header-docs-arguments, docstring-example-escapes×8, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×10, schema-rejected-name-example×79, schema-rejected-placeholder-string-example×5, unquoted-timestamp-parameter-example×44 |
| `tests/fixtures/registered-literals-cyoda-cyoda-go-5ce9d613/expected-literals` | identical | gate | 88 | constant-header-docs-arguments, docstring-example-escapes×8, fern-metadata-generator-config, reference-anchor-follows-corrected-client×10, schema-rejected-name-example×23, schema-rejected-placeholder-string-example, unquoted-timestamp-parameter-example×44 |
| `tests/fixtures/registered-literals-darwin-studios-darwin-cli-ee5e2a21/expected` | identical | gate | 37 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×9 |
| `tests/fixtures/registered-literals-darwin-studios-darwin-cli-ee5e2a21/expected-literals` | identical | gate | 10 | fern-metadata-generator-config, schema-rejected-name-example×9 |
| `tests/fixtures/registered-literals-dcp-ai-protocol-dcp-ai-669c2ccb/expected` | identical | gate | 53 | 2×R, closed-empty-object-example×3, readme-environment-constructor-arguments, schema-rejected-declared-example×8, schema-rejected-name-example×10, schema-rejected-number-example×5 |
| `tests/fixtures/registered-literals-dcp-ai-protocol-dcp-ai-669c2ccb/expected-literals` | identical | gate | 12 | closed-empty-object-example×3, fern-metadata-generator-config, readme-environment-constructor-arguments, schema-rejected-declared-example×4, schema-rejected-name-example×2, schema-rejected-number-example |
| `tests/fixtures/registered-literals-debezium-debezium-platform-043f3a5f/expected` | identical | gate | 37 | 2×R, readme-environment-constructor-arguments, unquoted-timestamp-parameter-example×10 |
| `tests/fixtures/registered-literals-debezium-debezium-platform-043f3a5f/expected-literals` | identical | gate | 4 | fern-metadata-generator-config, readme-environment-constructor-arguments, unquoted-timestamp-parameter-example×2 |
| `tests/fixtures/registered-literals-fern-api-docs-5aa6dbf5/expected` | identical | gate | 51 | 2×R, body-query-parameter-value×2, docstring-required-nullable-none×8, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×2, repeated-query-body-example-keyword, unsatisfied-body-example-arguments×10 |
| `tests/fixtures/registered-literals-fern-api-docs-5aa6dbf5/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, repeated-query-body-example-keyword, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/registered-literals-fern-api-docs-74ff1c45/expected` | identical | gate | 51 | 2×R, body-query-parameter-value×2, docstring-required-nullable-none×8, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×2, repeated-query-body-example-keyword, unsatisfied-body-example-arguments×10 |
| `tests/fixtures/registered-literals-fern-api-docs-74ff1c45/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, repeated-query-body-example-keyword, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/registered-literals-fossology-fossology-rest-dotnet-7da1db69/expected` | identical | gate | 67 | 2×R, boolean-header-wire-text×8, constant-header-docs-arguments×2, multipart-object-required-file-example×3, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×27 |
| `tests/fixtures/registered-literals-fossology-fossology-rest-dotnet-7da1db69/expected-literals` | identical | gate | 36 | boolean-header-wire-text×4, constant-header-docs-arguments×2, fern-metadata-generator-config, multipart-object-required-file-example, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×27 |
| `tests/fixtures/registered-literals-francineo-easa-dxcomponents-fc03fd3c/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-francineo-easa-dxcomponents-fc03fd3c/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-geoserver-geoserver-b34cf587/expected` | identical | gate | 62 | 2×R, object-query-parameter-form-style×36 |
| `tests/fixtures/registered-literals-geoserver-geoserver-b34cf587/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-gk0wk-openapi-thrift-cc8bee73/expected` | identical | gate | 57 | 2×R, docstring-required-nullable-none×2, reference-anchor-follows-corrected-client×9, schema-rejected-declared-example×3, schema-rejected-name-example×17 |
| `tests/fixtures/registered-literals-gk0wk-openapi-thrift-cc8bee73/expected-literals` | identical | gate | 32 | docstring-required-nullable-none×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×9, schema-rejected-declared-example×3, schema-rejected-name-example×17 |
| `tests/fixtures/registered-literals-gleez-nats-http-gateway-e8767ae7/expected` | identical | gate | 36 | 2×R, boolean-header-wire-text×2, readme-environment-constructor-arguments×2, stream-reference-return-type×6 |
| `tests/fixtures/registered-literals-gleez-nats-http-gateway-e8767ae7/expected-literals` | identical | gate | 3 | boolean-header-wire-text×2, fern-metadata-generator-config |
| `tests/fixtures/registered-literals-gravitlauncher-launcher-e883f698/expected` | identical | gate | 60 | 2×R, multipart-object-required-file-example, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client, schema-rejected-name-example×30 |
| `tests/fixtures/registered-literals-gravitlauncher-launcher-e883f698/expected-literals` | identical | gate | 9 | fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client, schema-rejected-name-example×6 |
| `tests/fixtures/registered-literals-halo-dev-halo-6e341cac/expected` | identical | gate | 39 | 2×R, multipart-object-required-file-example×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×4, schema-rejected-name-example×5 |
| `tests/fixtures/registered-literals-halo-dev-halo-6e341cac/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×4, schema-rejected-name-example |
| `tests/fixtures/registered-literals-halo-dev-halo-7e48a553/expected` | identical | gate | 102 | 2×R, multipart-object-required-file-example×6, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×22, schema-rejected-name-example×34, unsatisfied-body-example-arguments×12 |
| `tests/fixtures/registered-literals-halo-dev-halo-7e48a553/expected-literals` | identical | gate | 29 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×22, schema-rejected-name-example×6 |
| `tests/fixtures/registered-literals-hardonian-reach-f36ad5db/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-hardonian-reach-f36ad5db/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-hashgraph-guardian-63ba2735/expected` | identical | gate | 143 | 2×R, binary-json-body-example×3, declared-example-over-placeholder×10, docstring-required-nullable-none×82, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×5, request-alias-reference-parameters×15 |
| `tests/fixtures/registered-literals-hashgraph-guardian-63ba2735/expected-literals` | identical | gate | 36 | binary-json-body-example×3, declared-example-over-placeholder×10, docstring-required-nullable-none×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×5, request-alias-reference-parameters×15 |
| `tests/fixtures/registered-literals-hey-api-hey-api-30fbd0e5/expected` | identical | gate | 144 | 2×R, binary-json-body-example×5, readme-environment-constructor-arguments×2, schema-rejected-name-example×111 |
| `tests/fixtures/registered-literals-hey-api-hey-api-30fbd0e5/expected-literals` | identical | gate | 77 | binary-json-body-example, fern-metadata-generator-config, schema-rejected-name-example×75 |
| `tests/fixtures/registered-literals-i-am-bee-agentstack-7d68b3f8/expected` | identical | gate | 286 | 2×R, empty-object-query-example×5, multipart-object-required-file-example×2, object-query-parameter-form-style×6, reference-anchor-follows-corrected-client×9, schema-rejected-name-example×238 |
| `tests/fixtures/registered-literals-i-am-bee-agentstack-7d68b3f8/expected-literals` | identical | gate | 65 | empty-object-query-example, fern-metadata-generator-config, reference-anchor-follows-corrected-client×9, schema-rejected-name-example×54 |
| `tests/fixtures/registered-literals-ihulsbus-cookbook-0ac7df49/expected` | identical | gate | 214 | 2×R, declared-example-over-placeholder×5, multipart-object-required-file-example, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×3, schema-rejected-name-example×177 |
| `tests/fixtures/registered-literals-ihulsbus-cookbook-0ac7df49/expected-literals` | identical | gate | 51 | declared-example-over-placeholder, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×3, schema-rejected-name-example×45 |
| `tests/fixtures/registered-literals-jentic-jentic-public-apis-2011299d/expected` | identical | gate | 29 | 2×R, readme-environment-constructor-arguments, recursive-alias-named-type×2 |
| `tests/fixtures/registered-literals-jentic-jentic-public-apis-2011299d/expected-literals` | identical | gate | 2 | fern-metadata-generator-config, readme-environment-constructor-arguments |
| `tests/fixtures/registered-literals-jentic-jentic-public-apis-a96f8580/expected` | identical | gate | 44 | 2×R, declared-example-over-placeholder×3, multipart-object-required-file-example×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×11 |
| `tests/fixtures/registered-literals-jentic-jentic-public-apis-a96f8580/expected-literals` | identical | gate | 15 | declared-example-over-placeholder×3, fern-metadata-generator-config, reference-anchor-follows-corrected-client×11 |
| `tests/fixtures/registered-literals-jhuapl-dtnma-dtnma-tools-de4dc81f/expected` | identical | gate | 50 | 2×R, schema-rejected-name-example×24 |
| `tests/fixtures/registered-literals-jhuapl-dtnma-dtnma-tools-de4dc81f/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-koala73-worldmonitor-35041bfc/expected` | identical | gate | 42 | 2×R, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×6, repeated-credential-example-keyword×8 |
| `tests/fixtures/registered-literals-koala73-worldmonitor-35041bfc/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-konfig-dev-konfig-1115ef92/expected` | identical | gate | 42 | 2×R, bracket-query-parameter-call-keyword×14, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-konfig-dev-konfig-1115ef92/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-konfig-dev-konfig-614a2b05/expected` | identical | gate | 44 | 2×R, declared-example-over-placeholder×3, multipart-object-required-file-example×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×11 |
| `tests/fixtures/registered-literals-konfig-dev-konfig-614a2b05/expected-literals` | identical | gate | 15 | declared-example-over-placeholder×3, fern-metadata-generator-config, reference-anchor-follows-corrected-client×11 |
| `tests/fixtures/registered-literals-konfig-dev-konfig-75888823/expected` | identical | gate | 39 | 2×R, closed-empty-object-example×11, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-konfig-dev-konfig-75888823/expected-literals` | identical | gate | 12 | closed-empty-object-example×11, fern-metadata-generator-config |
| `tests/fixtures/registered-literals-konfig-sdks-openapi-examples-63042193/expected` | identical | gate | 180 | 2×R, declared-example-over-placeholder×25, object-query-parameter-form-style×14, readme-environment-constructor-arguments×2, schema-rejected-name-example×113 |
| `tests/fixtures/registered-literals-konfig-sdks-openapi-examples-63042193/expected-literals` | identical | gate | 47 | declared-example-over-placeholder×5, fern-metadata-generator-config, schema-rejected-name-example×41 |
| `tests/fixtures/registered-literals-kong-developer-konghq-com-d58ac8e1/expected` | identical | gate | 35 | 2×R, minimal-worked-call-optional-parameter×3, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-kong-developer-konghq-com-d58ac8e1/expected-literals` | identical | gate | 10 | fern-metadata-generator-config, minimal-worked-call-optional-parameter×3, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-landing-ai-ade-cli-d11fa644/expected` | identical | gate | 41 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×5, unsatisfied-body-example-arguments×8 |
| `tests/fixtures/registered-literals-landing-ai-ade-cli-d11fa644/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-malach-it-boruta-server-26683af5/expected` | identical | gate | 72 | 2×R, bracket-query-parameter-call-keyword, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×3, schema-rejected-name-example×30, stream-reference-return-type, unsatisfied-body-example-arguments×10 |
| `tests/fixtures/registered-literals-malach-it-boruta-server-26683af5/expected-literals` | identical | gate | 15 | bracket-query-parameter-call-keyword, fern-metadata-generator-config, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×3, schema-rejected-name-example×6, stream-reference-return-type, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/registered-literals-marcelo-earth-generative-manim-8e1e6b29/expected` | identical | gate | 29 | 2×R, docstring-example-escapes×2, stream-reference-return-type |
| `tests/fixtures/registered-literals-marcelo-earth-generative-manim-8e1e6b29/expected-literals` | identical | gate | 4 | docstring-example-escapes×2, fern-metadata-generator-config, stream-reference-return-type |
| `tests/fixtures/registered-literals-medizininformatik-initiative-dataportal-backend-4d419c8a/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-medizininformatik-initiative-dataportal-backend-4d419c8a/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-mithileshchellappan-pushboy-4ff65943/expected` | identical | gate | 40 | 2×R, reference-anchor-follows-corrected-client×4, unsatisfied-body-example-arguments×10 |
| `tests/fixtures/registered-literals-mithileshchellappan-pushboy-4ff65943/expected-literals` | identical | gate | 7 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×4, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/registered-literals-msgbyte-tianji-1843a239/expected` | identical | gate | 584 | 2×R, docstring-required-nullable-none×22, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×15, reference-heading-escaped-method-name×7, schema-rejected-name-example×513 |
| `tests/fixtures/registered-literals-msgbyte-tianji-1843a239/expected-literals` | identical | gate | 347 | docstring-required-nullable-none×22, fern-metadata-generator-config, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×15, reference-heading-escaped-method-name×7, schema-rejected-name-example×301 |
| `tests/fixtures/registered-literals-neilthomas89440-crypto-inferna-next-24442375/expected` | identical | gate | 81 | 2×R, schema-rejected-name-example×55 |
| `tests/fixtures/registered-literals-neilthomas89440-crypto-inferna-next-24442375/expected-literals` | identical | gate | 24 | fern-metadata-generator-config, schema-rejected-name-example×23 |
| `tests/fixtures/registered-literals-neo773-macgamingdb-2af442ce/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-neo773-macgamingdb-2af442ce/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-nextcloud-client-sdks-adbf3118/expected` | identical | gate | 524 | 2×R, non-string-client-header-example×496, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-nextcloud-client-sdks-adbf3118/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-observation-management-service-ewms-workflow-management-service-2b4dea85/expected` | identical | gate | 32 | 2×R, docstring-required-nullable-none×4, reference-anchor-follows-corrected-client×2 |
| `tests/fixtures/registered-literals-observation-management-service-ewms-workflow-management-service-2b4dea85/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-openapitools-openapi-generator-3d039741/expected` | identical | gate | 32 | 2×R, stream-reference-return-type×6 |
| `tests/fixtures/registered-literals-openapitools-openapi-generator-3d039741/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-openapitools-openapi-generator-83482829/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-openapitools-openapi-generator-83482829/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-openapitools-openapi-generator-98d94419/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-openapitools-openapi-generator-98d94419/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-openbanking-brasil-areadesenvolvedor-7fb4ca57/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-openbanking-brasil-areadesenvolvedor-7fb4ca57/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-opengeospatial-t17-api-d166-ffbd86a7/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-opengeospatial-t17-api-d166-ffbd86a7/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-openresponses-openresponses-d598753c/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-openresponses-openresponses-d598753c/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-openresponses-openresponses-ee8c96e1/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-openresponses-openresponses-ee8c96e1/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-pai-os-paios-413656b4/expected` | identical | gate | 43 | 2×R, bracket-query-parameter-call-keyword, declared-example-over-placeholder, multipart-object-required-file-example×5, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×8 |
| `tests/fixtures/registered-literals-pai-os-paios-413656b4/expected-literals` | identical | gate | 12 | bracket-query-parameter-call-keyword, declared-example-over-placeholder, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×8 |
| `tests/fixtures/registered-literals-radio-aktywne-jasmine-bf07beed/expected` | identical | gate | 64 | 2×R, binary-body-example×6, schema-rejected-name-example×30, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-radio-aktywne-jasmine-bf07beed/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-radio-aktywne-magnolia-f02e99f9/expected` | identical | gate | 64 | 2×R, binary-body-example×6, schema-rejected-name-example×30, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-radio-aktywne-magnolia-f02e99f9/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-rd-alliance-metadata-catalog-v2-c5da87bb/expected` | identical | gate | 36 | 2×R, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/registered-literals-rd-alliance-metadata-catalog-v2-c5da87bb/expected-literals` | identical | gate | 9 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/registered-literals-resemble-ai-resemble-mcp-48c5814b/expected` | identical | gate | 220 | 2×R, declared-example-over-placeholder, multipart-object-required-file-example×10, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×19, schema-rejected-name-example×162 |
| `tests/fixtures/registered-literals-resemble-ai-resemble-mcp-48c5814b/expected-literals` | identical | gate | 111 | declared-example-over-placeholder, fern-metadata-generator-config, reference-anchor-follows-corrected-client×19, schema-rejected-name-example×90 |
| `tests/fixtures/registered-literals-revertinc-revert-698ea54a/expected` | identical | gate | 31 | 2×R, request-alias-reference-parameters×5 |
| `tests/fixtures/registered-literals-revertinc-revert-698ea54a/expected-literals` | identical | gate | 6 | fern-metadata-generator-config, request-alias-reference-parameters×5 |
| `tests/fixtures/registered-literals-samepage-network-openai-samepage-bea1554a/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-samepage-network-openai-samepage-bea1554a/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-seekstorm-seekstorm-b73096c4/expected` | identical | gate | 41 | 2×R, declared-example-over-placeholder×10, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-seekstorm-seekstorm-b73096c4/expected-literals` | identical | gate | 8 | declared-example-over-placeholder×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×5 |
| `tests/fixtures/registered-literals-siafoundation-walletd-f03d7dc2/expected` | identical | gate | 248 | 2×R, object-path-parameter-docstring-example×4, reference-anchor-follows-corrected-client×10, schema-rejected-name-example×208 |
| `tests/fixtures/registered-literals-siafoundation-walletd-f03d7dc2/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-skyvern-ai-skyvern-7989ab3e/expected` | identical | gate | 82 | 2×R, multipart-object-required-file-example, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×44, schema-rejected-name-example×9 |
| `tests/fixtures/registered-literals-skyvern-ai-skyvern-7989ab3e/expected-literals` | identical | gate | 55 | fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×44, schema-rejected-name-example×9 |
| `tests/fixtures/registered-literals-skyvern-ai-skyvern-a61ee2be/expected` | identical | gate | 66 | 2×R, multipart-object-required-file-example, reference-anchor-follows-corrected-client×39 |
| `tests/fixtures/registered-literals-skyvern-ai-skyvern-a61ee2be/expected-literals` | identical | gate | 41 | fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×39 |
| `tests/fixtures/registered-literals-stripe-sync-engine-0fb02347/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-stripe-sync-engine-0fb02347/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-stripe-sync-engine-7f4c6ed5/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-stripe-sync-engine-7f4c6ed5/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-sumup-sumup-openapi-b1d4ab06/expected` | identical | gate | 32 | 2×R, bracket-query-parameter-call-keyword×5, readme-environment-constructor-arguments |
| `tests/fixtures/registered-literals-sumup-sumup-openapi-b1d4ab06/expected-literals` | identical | gate | 7 | bracket-query-parameter-call-keyword×5, fern-metadata-generator-config, readme-environment-constructor-arguments |
| `tests/fixtures/registered-literals-teunmooij-payload-tools-7296685e/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-teunmooij-payload-tools-7296685e/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-teunmooij-payload-tools-ecbf9ccc/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/registered-literals-teunmooij-payload-tools-ecbf9ccc/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-touk-nussknacker-895f3518/expected` | identical | gate | 90 | 2×R, cyclic-alias-forward-ref×36, init-type-checking-import-order×2, reference-anchor-follows-corrected-client×2, schema-rejected-name-example×18, stream-reference-return-type, unsatisfied-body-example-arguments×5 |
| `tests/fixtures/registered-literals-touk-nussknacker-895f3518/expected-literals` | identical | gate | 13 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×2, schema-rejected-name-example×8, stream-reference-return-type, unsatisfied-body-example-arguments |
| `tests/fixtures/registered-literals-tranphita-skyvern-0f3a701b/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-tranphita-skyvern-0f3a701b/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-trueblocks-trueblocks-core-2a176f14/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/registered-literals-trueblocks-trueblocks-core-2a176f14/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-truefoundry-trueforge-09fcb1c2/expected` | identical | gate | 63 | 2×R, schema-rejected-name-example×35, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-truefoundry-trueforge-09fcb1c2/expected-literals` | identical | gate | 10 | fern-metadata-generator-config, schema-rejected-name-example×7, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-truefoundry-trueforge-e259dee6/expected` | identical | gate | 63 | 2×R, schema-rejected-name-example×35, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-truefoundry-trueforge-e259dee6/expected-literals` | identical | gate | 10 | fern-metadata-generator-config, schema-rejected-name-example×7, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-tryagi-assemblyai-215ec23d/expected` | identical | gate | 40 | 2×R, optional-raw-body-example-argument×9, readme-environment-constructor-arguments×2, recursive-alias-named-type×2, reference-anchor-follows-corrected-client |
| `tests/fixtures/registered-literals-tryagi-assemblyai-215ec23d/expected-literals` | identical | gate | 3 | fern-metadata-generator-config, optional-raw-body-example-argument, reference-anchor-follows-corrected-client |
| `tests/fixtures/registered-literals-webr0m-teldrive-nodejs-bb74a9e2/expected` | identical | gate | 366 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×338 |
| `tests/fixtures/registered-literals-webr0m-teldrive-nodejs-bb74a9e2/expected-literals` | identical | gate | 147 | fern-metadata-generator-config, schema-rejected-name-example×146 |
| `tests/fixtures/registered-literals-whatwatt-ch-whatwatt-go-documentation-29ffa265/expected` | identical | gate | 30 | 2×R, readme-environment-constructor-arguments×2, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-whatwatt-ch-whatwatt-go-documentation-29ffa265/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-whatwatt-ch-whatwatt-go-documentation-4cd56f72/expected` | identical | gate | 30 | 2×R, readme-environment-constructor-arguments×2, stream-reference-return-type×2 |
| `tests/fixtures/registered-literals-whatwatt-ch-whatwatt-go-documentation-4cd56f72/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/registered-literals-workera-ai-langfuse-sdk-61c2ac58/expected` | identical | gate | 34 | 2×R, nullable-items-docs×8 |
| `tests/fixtures/registered-literals-workera-ai-langfuse-sdk-61c2ac58/expected-literals` | identical | gate | 9 | fern-metadata-generator-config, nullable-items-docs×8 |
| `tests/fixtures/registered-literals-zalando-incubator-agentic-identity-broker-c7fb9242/expected` | identical | gate | 74 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×46 |
| `tests/fixtures/registered-literals-zalando-incubator-agentic-identity-broker-c7fb9242/expected-literals` | identical | gate | 27 | fern-metadata-generator-config, schema-rejected-name-example×26 |
| `tests/fixtures/remeasured-arawa-workspace-0c8259f6/expected` | identical | gate | 134 | 2×R, boolean-header-wire-text×2, bracket-query-parameter-call-keyword×8, non-string-client-header-example×64, readme-constructor-required-header×34 |
| `tests/fixtures/remeasured-arawa-workspace-0c8259f6/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/remeasured-clencyc-mozillafestivalbackend-b2264b38/expected` | identical | gate | 40 | 2×R, multipart-object-required-file-example×4, reference-anchor-follows-corrected-client×10 |
| `tests/fixtures/remeasured-clencyc-mozillafestivalbackend-b2264b38/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/remeasured-grafikart-filemanager-element-e36a74ce/expected` | identical | gate | 32 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×4 |
| `tests/fixtures/remeasured-grafikart-filemanager-element-e36a74ce/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/remeasured-hashicorp-terraform-plugin-codegen-openapi-1f6aea4c/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/remeasured-hashicorp-terraform-plugin-codegen-openapi-1f6aea4c/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/remeasured-membrane-api-gateway-8340f5da/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/remeasured-membrane-api-gateway-8340f5da/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/reverb.com/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/rgb-lightning-node/expected` | identical | gate | 39 | 2×R, anyof-path-param-schema-example×3, multipart-object-required-file-example, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×7 |
| `tests/fixtures/rgb-lightning-node/expected-literals` | identical | gate | 12 | anyof-path-param-schema-example×3, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×7 |
| `tests/fixtures/rice-shower/expected` | identical | gate | 58 | 2×R, docstring-required-nullable-none×8, reference-anchor-follows-corrected-client×12, required-query-array-example×12 |
| `tests/fixtures/rice-shower/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/rs-server/expected` | identical | gate | 70 | 2×R, docstring-required-nullable-none×8, empty-root-security-optional-credential×16, reference-anchor-follows-corrected-client×8, schema-rejected-array-length-example×12 |
| `tests/fixtures/rs-server/expected-literals` | identical | gate | 29 | docstring-required-nullable-none×8, fern-metadata-generator-config, reference-anchor-follows-corrected-client×8, schema-rejected-array-length-example×12 |
| `tests/fixtures/rta-in-japan-twitter/expected` | identical | gate | 30 | 2×R, docstring-example-escapes×4 |
| `tests/fixtures/rta-in-japan-twitter/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/sac-backend/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/scaleapi-llm-engine/expected` | identical | gate | 54 | 2×R, docstring-required-nullable-none×2, reference-anchor-follows-corrected-client×18, schema-rejected-number-example×6, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/scaleapi-llm-engine/expected-literals` | identical | gate | 29 | docstring-required-nullable-none×2, fern-metadata-generator-config, reference-anchor-follows-corrected-client×18, schema-rejected-number-example×6, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/schema-constraints/expected` | identical | gate | 13 | R |
| `tests/fixtures/seldon-wrapper/expected` | identical | gate | 212 | 2×R, empty-object-query-example×30, form-json-encoded-field×28, object-query-parameter-form-style×26, reference-anchor-follows-corrected-client×22, unsatisfied-body-example-arguments×80 |
| `tests/fixtures/seldon-wrapper/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/servers-webhooks/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/sftpgo/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/short-io/expected` | identical | gate | 32 | R, readme-environment-constructor-arguments, schema-rejected-array-length-example×3, schema-rejected-name-example×15 |
| `tests/fixtures/sigstore-rekor/expected` | identical | gate | 16 | R, schema-rejected-name-example×3 |
| `tests/fixtures/sim-logs/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/sim-tables/expected` | identical | gate | 62 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×42, schema-rejected-array-length-example×6 |
| `tests/fixtures/skool-entry/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/skool/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/slurmdb-rest/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/sourcefuse-bpmn-service/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/sourcefuse-bpmn-service/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/spdustin-nws-api/expected` | identical | gate | 63 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×32, schema-rejected-number-example×3 |
| `tests/fixtures/spdustin-nws-api/expected-literals` | identical | gate | 32 | fern-metadata-generator-config, schema-rejected-name-example×28, schema-rejected-number-example×3 |
| `tests/fixtures/speech-ai-forge/expected` | identical | gate | 40 | 2×R, multipart-object-required-file-example×6, reference-anchor-follows-corrected-client×8 |
| `tests/fixtures/speech-ai-forge/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/spendesk/expected` | identical | gate | 20 | R, readme-environment-constructor-arguments, schema-rejected-name-example×6 |
| `tests/fixtures/spezillm-openai/expected` | identical | gate | 60 | 2×R, bracket-query-parameter-call-keyword×9, declared-example-over-placeholder, multipart-object-required-file-example×6, object-query-parameter-form-style×6, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×10 |
| `tests/fixtures/spezillm-openai/expected-literals` | identical | gate | 23 | bracket-query-parameter-call-keyword×9, declared-example-over-placeholder, fern-metadata-generator-config, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×10 |
| `tests/fixtures/squareup.com/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/sse-streaming/expected` | identical | gate | 14 | R, stream-reference-return-type |
| `tests/fixtures/standrig/expected` | identical | gate | 29 | R, closed-empty-object-example×9, schema-rejected-name-example×3, schema-rejected-number-example×3, stream-reference-return-type |
| `tests/fixtures/steaminputdb/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/steaminputdb/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/stellastra-com/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/strapi-rest-api/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/subsloth/expected` | identical | gate | 28 | 2×R, readme-environment-constructor-arguments×2 |
| `tests/fixtures/subsloth/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/supabase-api-v1/expected` | identical | gate | 91 | 2×R, anyof-path-param-schema-example×28, init-type-checking-import-order×2, multipart-object-required-file-example, readme-environment-constructor-arguments×2, recursive-alias-named-type×2, reference-anchor-follows-corrected-client×15, schema-rejected-declared-example×3, schema-rejected-name-example×6, text-response-optional-query-examples×6 |
| `tests/fixtures/supabase-api-v1/expected-literals` | identical | gate | 56 | anyof-path-param-schema-example×24, fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×15, schema-rejected-declared-example×3, schema-rejected-name-example×6, text-response-optional-query-examples×6 |
| `tests/fixtures/svix-webhooks/expected` | identical | gate | 13 | R |
| `tests/fixtures/swagger-parser-null-types/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/swagger-parser-null-types/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/swagger-petstore-distribution/expected-flat` | identical | gate | 31 | discriminated-union-v1-wire-keys, flat-reference-link-target×19, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, readme-environment-constructor-arguments, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/swagger-petstore-organization/expected-flat` | identical | gate | 79 | discriminated-union-v1-wire-keys, flat-reference-link-target×19, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, readme-client-class-casing×48, readme-environment-constructor-arguments, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/swagger-petstore/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/swagger-petstore/expected-flat` | identical | gate | 31 | discriminated-union-v1-wire-keys, flat-reference-link-target×19, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, readme-environment-constructor-arguments, root-field-model-wire-object, sdk-identity-header-prefix×3, xml-model-response-field-names |
| `tests/fixtures/synthwerk-llm/expected` | identical | gate | 42 | 2×R, schema-rejected-name-example×14, stream-reference-return-type×2 |
| `tests/fixtures/synthwerk-llm/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/tag-based-grouping/expected` | identical | gate | 13 | R |
| `tests/fixtures/tally/expected` | identical | gate | 20 | R, readme-environment-constructor-arguments, schema-rejected-name-example×6 |
| `tests/fixtures/tamoss/expected` | identical | gate | 259 | R, docstring-example-escapes×12, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×32, schema-rejected-name-example×195, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/thrivecart/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/timelyapp-entry/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/timelyapp/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/tlon-notes/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/tooljet-microsoft-teams/expected` | identical | gate | 210 | 2×R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×4, schema-rejected-array-length-example×5, schema-rejected-name-example×174 |
| `tests/fixtures/tooljet-microsoft-teams/expected-literals` | identical | gate | 53 | fern-metadata-generator-config, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×4, schema-rejected-array-length-example×5, schema-rejected-name-example×42 |
| `tests/fixtures/torrentarr/expected` | identical | gate | 16 | R, readme-environment-constructor-arguments, stream-reference-return-type×2 |
| `tests/fixtures/traccar.org/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/trpc-openapi-app-router/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/trpc-openapi-app-router/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/truefoundry-trueforge-5adde28/expected` | identical | gate | 36 | R, schema-rejected-name-example×21, stream-reference-return-type×2 |
| `tests/fixtures/truefoundry-trueforge/expected` | identical | gate | 33 | R, schema-rejected-name-example×18, stream-reference-return-type×2 |
| `tests/fixtures/truefoundry-trueforge/expected-flat` | identical | gate | 84 | discriminated-union-v1-wire-keys, flat-reference-link-target×53, form-object-field-exploded, list-path-parameter-simple-style, multipart-related-content-type, object-path-parameter-simple-style, object-query-parameter-form-style, root-field-model-wire-object, schema-rejected-name-example×18, sdk-identity-header-prefix×3, stream-reference-return-type×2, xml-model-response-field-names |
| `tests/fixtures/tryagi-assemblyai/expected` | identical | gate | 40 | 2×R, optional-raw-body-example-argument×9, readme-environment-constructor-arguments×2, recursive-alias-named-type×2, reference-anchor-follows-corrected-client |
| `tests/fixtures/tryagi-assemblyai/expected-literals` | identical | gate | 3 | fern-metadata-generator-config, optional-raw-body-example-argument, reference-anchor-follows-corrected-client |
| `tests/fixtures/tuxedo-dapp/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/tuxedo-dapp/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/twilio.com-twilio_messaging_v1/expected` | identical | gate | 160 | R, readme-environment-constructor-arguments, schema-rejected-name-example×146 |
| `tests/fixtures/twilio.com-twilio_voice_v1/expected` | identical | gate | 89 | R, readme-environment-constructor-arguments, schema-rejected-name-example×75 |
| `tests/fixtures/typescript-service-template/expected` | identical | gate | 16 | R, schema-rejected-name-example×3 |
| `tests/fixtures/ummaya-agent-delegation/expected` | identical | gate | 37 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×9 |
| `tests/fixtures/ummaya-agent-delegation/expected-literals` | identical | gate | 2 | fern-metadata-generator-config, schema-rejected-name-example |
| `tests/fixtures/vellum-gateway/expected` | identical | gate | 24 | R, schema-rejected-name-example×11 |
| `tests/fixtures/viskit-studio/expected` | identical | gate | 33 | R, reference-anchor-follows-corrected-client×5, schema-rejected-array-length-example×9, schema-rejected-name-example×6 |
| `tests/fixtures/vocode-core/expected` | identical | gate | 135 | 2×R, readme-environment-constructor-arguments×2, schema-rejected-name-example×107 |
| `tests/fixtures/vocode-core/expected-literals` | identical | gate | 32 | fern-metadata-generator-config, schema-rejected-name-example×31 |
| `tests/fixtures/volview-backend-contract/expected` | identical | gate | 15 | R, multipart-object-required-file-example, reference-anchor-follows-corrected-client |
| `tests/fixtures/vtex-marketplace-protocol/expected` | identical | gate | 126 | 2×R, docstring-required-nullable-none×20, non-string-client-header-example×64, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×8, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/vtex-marketplace-protocol/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/vtex-pricing/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/waylay-queries/expected` | identical | gate | 15 | R, body-query-parameter-value, readme-environment-constructor-arguments |
| `tests/fixtures/webflow-v2/expected` | identical | gate | 41 | 2×R, docstring-example-escapes×2, init-type-checking-import-order×2, markdown-omitted-required-argument×2, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×4, unsatisfied-body-example-arguments×3 |
| `tests/fixtures/webflow-v2/expected-literals` | identical | gate | 12 | docstring-example-escapes×2, fern-metadata-generator-config, markdown-omitted-required-argument×2, reference-anchor-follows-corrected-client×4, unsatisfied-body-example-arguments×3 |
| `tests/fixtures/wiim-httpapi/expected` | identical | gate | 26 | 2×R |
| `tests/fixtures/wiim-httpapi/expected-literals` | identical | gate | 1 | fern-metadata-generator-config |
| `tests/fixtures/withsecure-gdpr-subject-rights/expected` | identical | gate | 13 | R |
| `tests/fixtures/worldcoin-signup-sequencer/expected` | identical | gate | 25 | R, readme-environment-constructor-arguments, schema-rejected-name-example×11 |
| `tests/fixtures/writeonly-fields/expected` | identical | gate | 13 | R |
| `tests/fixtures/xero.com-xero-payroll-au/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/xfsc-oidc-identity-resolver/expected` | identical | gate | 30 | R, readme-environment-constructor-arguments, schema-rejected-name-example×16 |
| `tests/fixtures/yourbrand-ticketing/expected` | identical | gate | 23 | R, readme-environment-constructor-arguments, schema-rejected-placeholder-string-example×9 |
| `tests/fixtures/ziptax-node/expected` | identical | gate | 14 | R, readme-environment-constructor-arguments |
| `tests/fixtures/zoonk/expected` | identical | gate | 107 | R, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client, schema-rejected-name-example×87, stream-reference-return-type×2, unsatisfied-body-example-arguments×3 |
| `tests/fixtures/zulip-jentic-entry/expected` | identical | gate | 126 | R, form-json-encoded-field×104, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/zulip-jentic/expected` | identical | gate | 126 | R, form-json-encoded-field×104, readme-environment-constructor-arguments, reference-anchor-follows-corrected-client×2, unsatisfied-body-example-arguments×6 |
| `tests/fixtures/zulip/expected` | identical | gate | 300 | 2×R, form-json-encoded-field×238, multipart-object-required-file-example, readme-environment-constructor-arguments×2, reference-anchor-follows-corrected-client×23, unsatisfied-body-example-arguments×10 |
| `tests/fixtures/zulip/expected-literals` | identical | gate | 27 | fern-metadata-generator-config, multipart-object-required-file-example, reference-anchor-follows-corrected-client×23, unsatisfied-body-example-arguments×2 |
| `tests/fixtures/zylon-private-gpt/expected` | identical | gate | 35 | 2×R, multipart-object-required-file-example×2, reference-anchor-follows-corrected-client×5, stream-reference-return-type×2 |
| `tests/fixtures/zylon-private-gpt/expected-literals` | identical | gate | 8 | fern-metadata-generator-config, reference-anchor-follows-corrected-client×5, stream-reference-return-type×2 |
