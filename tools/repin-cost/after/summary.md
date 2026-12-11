# Repin cost — `base-carries:27ff7dc6455505147f59fd3b0b3aa2d06141091d,8cbca1f51b1a6a5702cb8e9ddc9db06f21d45a73` until 2026-12-11T16:13:09+00:00

- Census tier version 2: `surface-census:test-census`, `surface-census:test-reach`, `surface-census:test-reach-portable`, `surface-reach:test-ports`.
- Changes: 54 (54 with a PR, 50 merged); CI runs 214, failed 61.
- Census-tier CI failures: 30 (0.56 per change, 20 changes hit); runner 8455.5 min, elapsed 3747.5 min, CI retry wait (failed run's end to the branch's next CI run's start) 14458.3 min, 1 with no next CI run by the cutoff (unresolved, not counted) (cycle 18205.8 min, median 309.6 per failure).
- Failed CI runs whose census classification is unavailable (a failed job's log expired): 0; they are not counted as census failures, nor as no failure.
- Census-failed journal publications: 7 (the attempt's recorded end to the branch's next attempt's recorded start): 7 observed, 3759.6 min (median 297.6); 0 unresolved (no next publication by the cutoff); 23 census failures had no journal publication.
- Publication attempts 165 (census-failed 7); re-dispatches 173 (after a census failure 16, after a derived conflict 15).
- Derived-table conflicts: 18 (10 changes), wait to next attempt 16538.6 min (median 396.7 per conflict), 11 of them also conflicting in code; code-only conflicts 1.
- Exposure: 54 eligible changes; 49 exposed to every landing from their start (#778, #781, #785, #790, #791, #793, #794, #796, #799, #808, #854, #855, #857, #858, #868, #871, #872, #875, #876, #879, #957, #958, #968, #969, #970, #973, #977, #979, #980, #1003, #1004, #1006, #1007, #1008, #1011, #1013, #1015, #1017, #1037, #1038, #1040, #1041, #1044, #1045, #1046, #1071, #1072, #1073, #1076), 5 adopting late, 0 whose start is unavailable.

Per kind (a failure naming several kinds counts once under each; its minutes are split evenly between them):

| kind | events | changes | runner min | elapsed min | wait min (CI retry; for a conflict, to the next attempt) | cycle min | publication attempts | publication interval min (observed / unresolved) | re-dispatches |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `census-unattributed` | 1 | 1 | 240.2 | 102.7 | 68.7 | 171.4 | 0 | n/a | 0 |
| `derived-conflict` | 18 | 10 | 0.0 | 0.0 | 16538.6 | 16538.6 | 0 | n/a | 15 |
| `measured-count` | 29 | 19 | 6898.2 | 3098.3 | 9427.7 | 12526.0 | 7 | 2674.8 (7 / 0) | 16 |
| `other-artifact:docs/openapi-surface/golden-reach-witnesses/outstanding.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/residual-attribution.json` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-combination-populations/census-identities.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-combination-populations/population.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-combination-populations/screen.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-combinations-schemas/certified.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-fixture-only-bodies-paths/census.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-fixture-only-schemas-continuation/arm-unscreened.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-fixture-only-schemas-continuation/census.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-fixture-only-schemas-continuation/known-declarers.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-fixture-only-schemas/arm-unread.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-fixture-only-schemas/census.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-operation-combinations/controls/combo-form-urlencoded-beside-json-body/region-union.json` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-operation-combinations/controls/combo-multipart-beside-json-body/region-union.json` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-operation-combinations/controls/combo-octet-stream-body-header-param/region-union.json` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-operation-combinations/controls/combo-paginated-grouped-operation/region-union.json` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:docs/openapi-surface/witness-search-parameter-combinations-certified/outcomes.tsv` | 1 | 1 | 21.8 | 8.9 | 3.2 | 12.1 | 0 | n/a | 0 |
| `other-artifact:task:` | 1 | 1 | 223.7 | 82.7 | 53.3 | 136.0 | 0 | n/a | 0 |
| `other-artifact:task:ci-journeys:test,surface-reach:test-lock` | 1 | 1 | 216.1 | 78.6 | 85.0 | 163.6 | 0 | n/a | 0 |
| `port-digest` | 3 | 2 | 293.3 | 114.9 | 1546.6 | 1661.5 | 0 | n/a | 3 |
| `site-anchor` | 8 | 5 | 1024.1 | 431.5 | 3415.1 | 3846.6 | 1 | 1084.8 (1 / 0) | 7 |

| artifact outside the census | CI failures | conflicts | changes | cycle min | runner min |
| --- | --- | --- | --- | --- | --- |
| `docs/openapi-surface/golden-reach-witnesses/outstanding.tsv` | 1 | 10 | 7 | 2143.5 | 21.8 |
| `docs/openapi-surface/residual-attribution.json` | 1 | 13 | 7 | 1303.3 | 21.8 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-paginated-grouped-operation/region-union.json` | 1 | 5 | 5 | 478.8 | 21.8 |
| `tests/fixtures/departures-ledger.tsv` | 0 | 2 | 2 | 294.0 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-multipart-beside-json-body/region-union.json` | 1 | 5 | 5 | 218.1 | 21.8 |
| `task:ci-journeys:test,surface-reach:test-lock` | 1 | 0 | 1 | 163.6 | 216.1 |
| `task:` | 1 | 0 | 1 | 136.0 | 223.7 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-form-urlencoded-beside-json-body/region-union.json` | 1 | 3 | 4 | 57.1 | 21.8 |
| `docs/fern-measurements/cases.tsv` | 0 | 2 | 2 | 47.5 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-oas31-grouped-response/region-union.json` | 0 | 3 | 3 | 45.0 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-oas31-root-response/region-union.json` | 0 | 3 | 3 | 45.0 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-query-param-anyof/region-union.json` | 0 | 3 | 3 | 45.0 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-query-param-array-inline-enum-items/region-union.json` | 0 | 3 | 3 | 45.0 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-query-param-array-ref-enum-items/region-union.json` | 0 | 3 | 3 | 45.0 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-query-param-oneof/region-union.json` | 0 | 3 | 3 | 45.0 | 0.0 |
| `docs/openapi-surface/witness-search-combinations-schemas/certified.tsv` | 1 | 1 | 2 | 44.5 | 21.8 |
| `docs/openapi-surface/witness-search-operation-combinations/controls/combo-octet-stream-body-header-param/region-union.json` | 1 | 2 | 3 | 38.7 | 21.8 |
| `docs/openapi-surface/scenario-proof-index.tsv` | 0 | 1 | 1 | 28.9 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/interaction-region-review.tsv` | 0 | 1 | 1 | 14.9 | 0.0 |
| `docs/openapi-surface/witness-search-operation-combinations/outstanding-candidates.tsv` | 0 | 1 | 1 | 14.9 | 0.0 |
| `tests/fixtures/compared-goldens.json` | 0 | 1 | 1 | 14.9 | 0.0 |
| `docs/openapi-surface/witness-search-combination-populations/census-identities.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-combination-populations/population.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-combination-populations/screen.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-fixture-only-bodies-paths/census.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-fixture-only-schemas-continuation/arm-unscreened.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-fixture-only-schemas-continuation/census.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-fixture-only-schemas-continuation/known-declarers.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-fixture-only-schemas/arm-unread.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-fixture-only-schemas/census.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |
| `docs/openapi-surface/witness-search-parameter-combinations-certified/outcomes.tsv` | 1 | 0 | 1 | 12.1 | 21.8 |

Examined and excluded from every total: 238 (122 whose base lacks a required commit; 116 without a pull request); see excluded.tsv.

GitHub: 22 uncached calls, 392 cache hits.
