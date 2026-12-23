## hearthchain `4fbb31b4d457` literals
`crozier compare` (branch head `455ec6ae4a`) exit 3: status mismatched; files compared 235; differing 7; only in reference 0; only in crozier 0; departures applied 64

> File-level arrows list every spec-pool group row (`<group>:<cause>`) whose `files` column names the file (a file-name match, brace patterns expanded, not a judgement). The line check below counts the changed lines naming an identifier of this group's causes; every other changed line is another group's (see `../README.md`).

- differing: `reference.md` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised
- differing: `src/fern/addresses/client.py` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised
- differing: `src/fern/blocks/client.py` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised
- differing: `src/fern/debug/client.py` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised
- differing: `src/fern/leasing/client.py` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised
- differing: `src/fern/transactions/client.py` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised
- differing: `src/fern/utils/client.py` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, examples:single-ref-allof-sibling-example-ignored, examples:wrapped-docstring-call-departure-unrecognised

union-nullable line check (changed `-`/`+` lines naming the cause's identifiers):
- `oneof-branch-allof-ref-parent-properties-not-merged`: 0

departures applied (id file:line):
- fern-metadata-generator-config .fern/metadata.json:5
- readme-environment-constructor-arguments README.md:56
- reference-anchor-follows-corrected-client reference.md:576
- reference-anchor-follows-corrected-client reference.md:668
- reference-anchor-follows-corrected-client reference.md:759
- reference-anchor-follows-corrected-client reference.md:832
- reference-anchor-follows-corrected-client reference.md:914
- reference-anchor-follows-corrected-client reference.md:987
- reference-anchor-follows-corrected-client reference.md:3748
- reference-anchor-follows-corrected-client reference.md:3838
- reference-anchor-follows-corrected-client reference.md:3901
- reference-anchor-follows-corrected-client reference.md:3964
- reference-anchor-follows-corrected-client reference.md:4037
- schema-rejected-name-example reference.md:4079
- allof-required-body-argument reference.md:4081
- reference-anchor-follows-corrected-client reference.md:4119
- schema-rejected-name-example reference.md:4163
- allof-required-body-argument reference.md:4165
- reference-anchor-follows-corrected-client reference.md:4203
- schema-rejected-name-example reference.md:4246
- allof-required-body-argument reference.md:4248
- reference-anchor-follows-corrected-client reference.md:4294
- schema-rejected-name-example reference.md:4336
- allof-required-body-argument reference.md:4338
- reference-anchor-follows-corrected-client reference.md:4376
- reference-anchor-follows-corrected-client reference.md:4451
- reference-anchor-follows-corrected-client reference.md:4852
- schema-rejected-name-example reference.md:4894
- allof-required-body-argument reference.md:4896
- reference-anchor-follows-corrected-client reference.md:4935
- read-only-request-example-field reference.md:4972
- reference-anchor-follows-corrected-client reference.md:5016
- reference-anchor-follows-corrected-client reference.md:5100
- reference-anchor-follows-corrected-client reference.md:5182
- reference-anchor-follows-corrected-client reference.md:5255
- reference-anchor-follows-corrected-client reference.md:5330
- reference-anchor-follows-corrected-client reference.md:5405
- reference-anchor-follows-corrected-client reference.md:5478
- reference-anchor-follows-corrected-client reference.md:6149
- schema-rejected-name-example reference.md:6191
- allof-required-body-argument reference.md:6193
- reference-anchor-follows-corrected-client reference.md:6231
- reference-anchor-follows-corrected-client reference.md:6294
- reference-anchor-follows-corrected-client reference.md:6367
- reference-anchor-follows-corrected-client reference.md:6430
- reference-anchor-follows-corrected-client reference.md:6493
- reference-anchor-follows-corrected-client reference.md:6566
- reference-anchor-follows-corrected-client reference.md:6648
- reference-anchor-follows-corrected-client reference.md:6711
- read-only-request-example-field src/fern/assets/client.py:70
- read-only-request-example-field src/fern/assets/client.py:395
- sdk-identity-header-prefix src/fern/core/client_wrapper.py:36
- sdk-identity-header-prefix src/fern/core/client_wrapper.py:37
- sdk-identity-header-prefix src/fern/core/client_wrapper.py:38
- sdk-identity-header-prefix src/fern/core/client_wrapper.py:39
- sdk-identity-header-prefix src/fern/core/client_wrapper.py:40
- form-object-field-exploded src/fern/core/http_client.py:4
- multipart-related-content-type src/fern/core/http_client.py:424
- root-field-model-wire-object src/fern/core/jsonable_encoder.py:79
- object-path-parameter-simple-style src/fern/core/jsonable_encoder.py:132
- list-path-parameter-simple-style src/fern/core/jsonable_encoder.py:167
- discriminated-union-v1-wire-keys src/fern/core/pydantic_utilities.py:291
- xml-model-response-field-names src/fern/core/pydantic_utilities.py:336
- object-query-parameter-form-style src/fern/core/query_encoder.py:5
