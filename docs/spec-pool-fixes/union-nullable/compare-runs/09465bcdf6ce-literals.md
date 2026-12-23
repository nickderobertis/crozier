## Waves `09465bcdf6ce` literals
`crozier compare` (branch head `736e0c3b94`) exit 3: status mismatched; files compared 343; differing 5; only in reference 0; only in crozier 0; departures applied 64

> File-level arrows list every spec-pool group row (`<group>:<cause>`) whose `files` column names the file (a file-name match, brace patterns expanded, not a judgement). The line check below counts the changed lines naming an identifier of this group's causes; every other changed line is another group's (see `../README.md`).

- differing: `reference.md` -> examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, multipart-misc:query-array-items-ref-to-parameter-object
- differing: `src/fern/addresses/client.py` -> allof:single-ref-allof-error-body-not-unified, examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, multipart-misc:query-array-items-ref-to-parameter-object, union-nullable:nullable-anyof-allof-scalar-alias-subclassed  [names union-nullable]
- differing: `src/fern/transactions/client.py` -> allof:single-ref-allof-error-body-not-unified, examples:optional-param-ref-to-allof-alias-minimal-call-unrecognised, multipart-misc:query-array-items-ref-to-parameter-object, union-nullable:nullable-anyof-allof-scalar-alias-subclassed  [names union-nullable]
- differing: `src/fern/transactions/raw_client.py` -> allof:single-ref-allof-error-body-not-unified, multipart-misc:query-array-items-ref-to-parameter-object, union-nullable:nullable-anyof-allof-scalar-alias-subclassed  [names union-nullable]
- differing: `src/fern/transactions/types/calculate_tx_fee_response.py` -> multipart-misc:sequence-property-schema-typed-optional-any

union-nullable line check (changed `-`/`+` lines naming the cause's identifiers):
- `nullable-anyof-allof-scalar-alias-subclassed`: 0

departures applied (id file:line):
- fern-metadata-generator-config .fern/metadata.json:5
- readme-environment-constructor-arguments README.md:56
- reference-anchor-follows-corrected-client reference.md:503
- schema-rejected-name-example reference.md:540
- reference-anchor-follows-corrected-client reference.md:594
- schema-rejected-name-example reference.md:631
- reference-anchor-follows-corrected-client reference.md:685
- reference-anchor-follows-corrected-client reference.md:758
- reference-anchor-follows-corrected-client reference.md:847
- reference-anchor-follows-corrected-client reference.md:928
- reference-anchor-follows-corrected-client reference.md:1001
- reference-anchor-follows-corrected-client reference.md:1074
- reference-anchor-follows-corrected-client reference.md:1147
- reference-anchor-follows-corrected-client reference.md:1220
- reference-anchor-follows-corrected-client reference.md:1293
- reference-anchor-follows-corrected-client reference.md:1375
- reference-anchor-follows-corrected-client reference.md:1457
- schema-rejected-declared-example reference.md:1576
- schema-rejected-declared-example reference.md:1895
- schema-rejected-declared-example reference.md:2239
- schema-rejected-declared-example reference.md:2448
- schema-rejected-name-example reference.md:4431
- reference-anchor-follows-corrected-client reference.md:5700
- read-only-request-example-field reference.md:5737
- reference-anchor-follows-corrected-client reference.md:5781
- reference-anchor-follows-corrected-client reference.md:5862
- reference-anchor-follows-corrected-client reference.md:5943
- reference-anchor-follows-corrected-client reference.md:6026
- reference-anchor-follows-corrected-client reference.md:6105
- reference-anchor-follows-corrected-client reference.md:6187
- reference-anchor-follows-corrected-client reference.md:6260
- reference-anchor-follows-corrected-client reference.md:6359
- schema-rejected-name-example reference.md:6633
- schema-rejected-name-example src/fern/addresses/client.py:304
- schema-rejected-name-example src/fern/addresses/client.py:349
- schema-rejected-name-example src/fern/addresses/client.py:1098
- schema-rejected-name-example src/fern/addresses/client.py:1151
- read-only-request-example-field src/fern/assets/client.py:68
- read-only-request-example-field src/fern/assets/client.py:453
- schema-rejected-declared-example src/fern/blocks/client.py:61
- schema-rejected-declared-example src/fern/blocks/client.py:207
- schema-rejected-declared-example src/fern/blocks/client.py:352
- schema-rejected-declared-example src/fern/blocks/client.py:444
- schema-rejected-declared-example src/fern/blocks/client.py:592
- schema-rejected-declared-example src/fern/blocks/client.py:770
- schema-rejected-declared-example src/fern/blocks/client.py:957
- schema-rejected-declared-example src/fern/blocks/client.py:1075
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
- schema-rejected-name-example src/fern/leasing/client.py:124
- schema-rejected-name-example src/fern/leasing/client.py:295
- schema-rejected-name-example src/fern/transactions/client.py:529
- schema-rejected-name-example src/fern/transactions/client.py:1274
