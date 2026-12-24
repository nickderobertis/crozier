# Spec-pool fixes: the Cortexware agent-trace causes

Resolutions of the three output differences the spec-pool witness search
recorded between crozier and the certified pair (Fern CLI 5.216.0 with
fern-python-sdk 5.42.0) in one document,
`Cortexware-Romania/profa.ai.agent-trace:web/public/generated/api/openapi.yml@6f88f96e169c`
(sha256 `fa08d30f1984e480be0b413de20bfc6e0c96b90f109067b45d58013ace144c3c`, a
Langfuse deployment's). It is a point-in-time record: nothing re-runs it, and
no file here holds Fern output. No Fern ran.

## Causes and resolutions

The e2e journeys are in `crates/crozier-e2e/tests/e2e/spec_pool_cortexware.rs`,
each over a small authored spec in both enum modes.

| Cause | Modes | Resolution | Commit | e2e journey | Seen failing on |
| --- | --- | --- | --- | --- | --- |
| `empty-object-example-omitted`: a nested model's optional property with no `type`, given `{}` by the request example, was left out of the worked call (`status={}`). | both | Matched. `{}` is passed for a field typed directly as unknown. An optional *model* given `{}` is still left out, and a free-form map still takes the pair's placeholder. | `b8dc414961` (`src/emit.rs`) | `an_empty_object_example_of_an_untyped_property_is_passed` | crozier at `33adfacaf9` |
| `inherited-example-field-order`: `reference.md` worked a union variant's inherited `id` and `timestamp` before its own `body`. | both | Matched before this run. The pair's docstrings do pass the inherited fields first, so the journey holds both orders. | `8c7a85024d` (#808, v0.0.162) | `a_union_variant_s_reference_example_passes_its_inherited_fields_after_its_own` | the v0.0.161 release |
| `query-union-member-nullability`: `reference.md` documents a query array of nullable items as `Optional[Union[Optional[str], Sequence[Optional[str]]]]`, a type the generated signature does not have. | both | Fern defect, corrected: the catalogued departure [`nullable-items-docs`](../../departures/evidence/nullable-items-docs.md) (seven `reference.md` lines below). | `7616752cff` (#416) | `a_nullable_item_query_array_is_documented_by_its_signature_s_type` | crozier mutated to write the pair's type |

## The document at the branch head

`crozier compare` (`e2e` profile build of `b8dc414961`'s `src/`) against the pair's
tree in the certified-tree store. The document came from the spec-pool archive.

```yaml
reference:
  command: cp -R '~/.cache/crozier/certified-trees/fern-5.216.0_python-5.42.0/fa08d30f1984…/<mode>/tree/.' "$CROZIER_REFERENCE_OUTPUT"
generators:
  python:
    spec: ./openapi.yml
    output: ./out
    enum-type: python-enums   # or literals
    package-name: fern
    project-name: default_package_name
```

No file differs in either mode. At `33adfacaf9`, `reference.md` and
`src/fern/opentelemetry/client.py` differed in both.

### python-enums

```text
crozier compare report

crozier.yml
  python: matched (layout packaged, 352 file(s) compared)
    intended departures applied (20):
      reference.md:4177 nullable-items-docs
      reference.md:4515 nullable-items-docs
      reference.md:7451 nullable-items-docs
      reference.md:7539 nullable-items-docs
      reference.md:7968 nullable-items-docs
      reference.md:8323 nullable-items-docs
      reference.md:8347 nullable-items-docs
      src/fern/core/client_wrapper.py:38 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:39 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:40 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:41 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:42 sdk-identity-header-prefix
      src/fern/core/http_client.py:4 form-object-field-exploded
      src/fern/core/http_client.py:424 multipart-related-content-type
      src/fern/core/jsonable_encoder.py:79 root-field-model-wire-object
      src/fern/core/jsonable_encoder.py:132 object-path-parameter-simple-style
      src/fern/core/jsonable_encoder.py:167 list-path-parameter-simple-style
      src/fern/core/pydantic_utilities.py:291 discriminated-union-v1-wire-keys
      src/fern/core/pydantic_utilities.py:336 xml-model-response-field-names
      src/fern/core/query_encoder.py:5 object-query-parameter-form-style

Totals: 1 matched, 0 mismatched, 0 could not check
Result: every checked generator matched the reference (1 of 1, exit 0)
```

### literals

```text
crozier compare report

crozier.yml
  python: matched (layout packaged, 351 file(s) compared)
    intended departures applied (21):
      .fern/metadata.json:5 fern-metadata-generator-config
      reference.md:4177 nullable-items-docs
      reference.md:4515 nullable-items-docs
      reference.md:7451 nullable-items-docs
      reference.md:7539 nullable-items-docs
      reference.md:7968 nullable-items-docs
      reference.md:8323 nullable-items-docs
      reference.md:8347 nullable-items-docs
      src/fern/core/client_wrapper.py:38 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:39 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:40 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:41 sdk-identity-header-prefix
      src/fern/core/client_wrapper.py:42 sdk-identity-header-prefix
      src/fern/core/http_client.py:4 form-object-field-exploded
      src/fern/core/http_client.py:424 multipart-related-content-type
      src/fern/core/jsonable_encoder.py:79 root-field-model-wire-object
      src/fern/core/jsonable_encoder.py:132 object-path-parameter-simple-style
      src/fern/core/jsonable_encoder.py:167 list-path-parameter-simple-style
      src/fern/core/pydantic_utilities.py:291 discriminated-union-v1-wire-keys
      src/fern/core/pydantic_utilities.py:336 xml-model-response-field-names
      src/fern/core/query_encoder.py:5 object-query-parameter-form-style

Totals: 1 matched, 0 mismatched, 0 could not check
Result: every checked generator matched the reference (1 of 1, exit 0)
```

## Reach over the other documents

Release builds of crozier at `33adfacaf9` and with the fix each generated 1,097
specs in both enum modes: every OpenAPI document under `tests/fixtures/`,
`docs/fern-measurements/` and `crates/`, and the 204 pool documents with a tree
in the certified-tree store. The two trees were compared with `diff -r`. Only
`fa08d30f1984` changed, by its `status={}` lines and the line range they move;
every other document's output was byte-identical, or refused by both builds.
The build measured passed `{}` for an *alias* of unknown too. No document
exercises that, so the committed condition is narrowed to the direct shape
measured, and it can only change a subset of those outputs.

## Goldens

- The whole `crozier-e2e` suite, which holds each comparison to its ledger rows:
  1441 tests run, 1441 passed, 668 skipped (`#[ignore]`d). That includes all 437
  `*_matches_fern_output` goldens.
- The same comparisons re-run with `CROZIER_RECORD_DEPARTURES`, with
  `crozier-nested-discriminator-tests`: 684 tests passed, recording 1,539
  comparisons and 42,377 applied departures. Each comparison's recorded set
  equals its `tests/fixtures/departures-ledger.tsv` rows, so the ledger is the
  line-by-line list. This change leaves the ledger as it was.
- The six trees only the `sdk_env_*` journeys compare were each checked with
  `crozier compare`: all six match, no file differing. Those runs compare whole
  trees where the journeys compare named files, so they apply more departures
  than the ledger lists.

[`goldens.tsv`](goldens.tsv) lists all 1,545 comparisons with their result.
