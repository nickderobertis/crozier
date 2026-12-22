## lqepoch `de9197232b2e` python_enums
`crozier compare` exit 3: status mismatched; files compared 189; differing 11; only in reference 17; only in crozier 9; departures applied 31

> File-level arrows list every spec-pool group row (`<group>:<cause>`) whose `files` column names the file (a file-name match, not a judgement). The line check below counts the changed lines naming an identifier of this group's causes; every other changed line is another group's (see `../README.md`).

- differing: `reference.md` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- differing: `src/fern/__init__.py` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- differing: `src/fern/client.py` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- differing: `src/fern/raw_client.py` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- differing: `src/fern/types/__init__.py` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- differing: `src/fern/types/bar_coverage_gap_v1.py` -> naming-remote:remote-component-name-collision-not-prefixed
- differing: `src/fern/types/bar_coverage_segment_v1.py` -> naming-remote:remote-component-name-collision-not-prefixed
- differing: `src/fern/types/bar_row_v1.py` -> naming-remote:remote-component-name-collision-not-prefixed, union-nullable:allof-scalar-ref-anyof-pattern-member-subclassed  [names union-nullable]
- differing: `src/fern/types/exact_decimal_string.py` -> naming-remote:remote-component-name-collision-not-prefixed
- differing: `src/fern/types/remote_query_summary_schema_id.py` -> naming-remote:enum-member-name-digit-token-dot-split
- differing: `src/fern/types/utc_timestamp.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/adjustment.py` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/allow_daily_downgrade.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/asset_class.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/cursor.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/end.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/limit.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/provider_mode.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/resolution.py` -> naming-remote:remote-component-name-collision-not-prefixed, naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/schemas_bars_response_v1.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/schemas_bars_response_v1adjustment.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/schemas_bars_response_v1effective_resolution.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/schemas_bars_response_v1requested_resolution.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/schemas_exact_decimal_string.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/schemas_utc_timestamp.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_reference: `src/fern/types/session_scope.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/start.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_reference: `src/fern/types/symbol.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_crozier: `src/fern/types/get_market_bars_v1request_adjustment.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_crozier: `src/fern/types/get_market_bars_v1request_asset_class.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_crozier: `src/fern/types/get_market_bars_v1request_provider_mode.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_crozier: `src/fern/types/get_market_bars_v1request_resolution.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_crozier: `src/fern/types/get_market_bars_v1request_session_scope.py` -> naming-remote:remote-property-pointer-parameter-not-named-type
- only_in_crozier: `src/fern/types/get_market_bars_v1response.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_crozier: `src/fern/types/get_market_bars_v1response_adjustment.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_crozier: `src/fern/types/get_market_bars_v1response_effective_resolution.py` -> naming-remote:remote-component-name-collision-not-prefixed
- only_in_crozier: `src/fern/types/get_market_bars_v1response_requested_resolution.py` -> naming-remote:remote-component-name-collision-not-prefixed

union-nullable line check (changed `-`/`+` lines naming the cause's identifiers):
- `allof-scalar-ref-anyof-pattern-member-subclassed`: 0
- `own-property-overridden-by-allof-oneof-branch-merge`: 0

departures applied (id file:line):
- readme-environment-constructor-arguments README.md:56
- reference-anchor-follows-corrected-client reference.md:2
- reference-anchor-follows-corrected-client reference.md:51
- reference-anchor-follows-corrected-client reference.md:100
- schema-rejected-name-example reference.md:138
- reference-anchor-follows-corrected-client reference.md:191
- schema-rejected-name-example reference.md:227
- reference-anchor-follows-corrected-client reference.md:427
- reference-anchor-follows-corrected-client reference.md:544
- reference-anchor-follows-corrected-client reference.md:629
- reference-anchor-follows-corrected-client reference.md:692
- reference-anchor-follows-corrected-client reference.md:755
- reference-anchor-follows-corrected-client reference.md:804
- reference-anchor-follows-corrected-client reference.md:853
- schema-rejected-name-example src/fern/client.py:217
- schema-rejected-name-example src/fern/client.py:252
- schema-rejected-name-example src/fern/client.py:851
- schema-rejected-name-example src/fern/client.py:894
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
