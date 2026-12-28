# Superseded hand-written fixtures

Authored documents, each with the complete tree the certified pair generated
from it, that were hand-written proofs until a registered real specification
proved the same shape. They no longer count as hand-written proofs (none
carries an `evidence.toml`), and are kept unchanged only because tests,
measurements or a departure's evidence read them as inputs. Each is a
[`cases.tsv`](../cases.tsv) measurement case, `superseded-fixtures/<fixture>`,
so the measurements family regenerates its tree at every certified pair and
the cases overlaying it keep a refreshed base.

| fixture | superseded as a proof of | by |
|---|---|---|
| `buoy-depth-response` | `response-without-description-blank-line`, and `response-description`'s `push_return_doc` arm | corpus row 4200, `amrc-acs-directory` |
| `compass-member-notes` | `enum-value-description-extension-dropped` | corpus row 7303, `tryagi-assemblyai` |
| `depot-bin-ledger` | `operation-id-untagged-list-or-set` | corpus row 4212, `ollama-api` |
| `described-scalar-bodies` | `request-body-described-inline-scalar` | corpus row 4210, `tuxedo-dapp` |
| `event-stream-event-dispatch` | `media-type-event-stream-event-dispatch`, and `media-type-event-stream`'s `raw_stream_method` and `sse_event_dispatch` arms | corpus row 4207, `synthwerk-llm` |
| `ferry-berth-desk` | `operation-id-hyphenated-tag-method` | corpus row 4208, `parcelis-api` |
| `gallery-plaque-groups` | `camel-case-tag-group-and-prefix` | corpus row 4206, `kompaz-web-frontend` |
| `kiln-form-mode` | `media-type-form-urlencoded`'s `hoist_form_object` arm | corpus row 4201, `ummaya-agent-delegation` |
| `kiln-variant-trigger` | `allof`'s `prop_type_ref` arm | corpus row 7313, `mcuapi` |
| `multipart-request-name` | `request-body-content`'s `validate_ir` arm | corpus row 4204, `openparser-ocr` |
| `multipart-nullable-array` | `format-binary`'s `hoist_form_object` `nullable_binary` arm | corpus row 4202, `speech-ai-forge`, and corpus row 4007, `dipjyotimetia-friday` |
| `patch-inline-nullable-unrequired-props-omit` | `patch-inline-nullable-unrequired-props-omit` | corpus row 4209, `blufiles-api` |
| `pottery-commission` | `allof-body-example-id-field-order` | corpus row 4205, `jobster-api` |
| `request-alias` | `request-body-content`'s `resolve_form_object_alias` arm | corpus row 4203, `openiap-opencore` |
| `request-example-deprecated` | `request-example-deprecated-property` | corpus row 4301, `nixtla-timegpt` |
| `request-example-nulls` | `request-example-nested-null` | corpus row 2801, `dystore-api` |
| `artefact-catalogue` | `allof-overlapping-ref-parents-flattened` | corpus row 5504, `registered-literals-apis-guru-openapi-directory-72fccf73` |
| `nullable-observer-notes` | `nullable-anyof-member-description-dropped` | corpus row 5539, `registered-literals-hey-api-hey-api-30fbd0e5`, and corpus row 5547, `registered-literals-landing-ai-ade-cli-d11fa644` |
| `reservoir-ledger` | `property-ref-to-nullable-component-annotation` | corpus row 5554, `registered-literals-nextcloud-client-sdks-adbf3118` |
| `undiscriminated-ref-oneof-sibling-properties-dropped` | `undiscriminated-ref-oneof-sibling-properties-dropped` | corpus row 5515, `registered-literals-openapitools-openapi-generator-98d94419` |
| `vineyard-cellar-glossary` | `schema-sdk-group-name` | corpus row 7303, `tryagi-assemblyai` |
