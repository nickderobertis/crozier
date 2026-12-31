# Combination population screen

This record re-acquires the candidate populations the earlier combination searches could not screen, and screens every candidate of the 22 combination keys below for its complete trigger and an admissible licence, with crozier's own census and no Fern. Its table, [`screen.tsv`](screen.tsv), is the input the four combination proof nodes generate from: one row per candidate and key, read only through `tools/witness-search/population_screen.py`'s `read_screen`, which declares the columns and admitted values and refuses a malformed, duplicate or self-contradicting row. The screen itself runs no Fern, registers no corpus row and changes no generator source; the certified screens of its pending documents, and the rows registered from them, are in the [measurement record](../../byte-match-ledger-measurements/README.md). The [ledger-remainders record](../witness-search-ledger-remainders/README.md) stays as history; the coverage report's `search incomplete` reasons now cite this one.

A `certified-screen-pending` row is an exact trigger over admissible bytes, not a witness: its certified-pair generation and complete comparison are the proof nodes' work. The exact bytes of every such row are kept on this host in `${XDG_CACHE_HOME:-$HOME/.cache}/crozier/witness-populations/<sha256>` (`population_screen.py cached <sha256>` prints the path); elsewhere they are re-fetched from the row's `source`. That is a raw.githubusercontent.com URL pinned at a commit, except where the publisher has moved a registered corpus row's bytes off GitHub: such a row's `source` is the URL `tests/fixtures/corpus-sources.tsv` records for the same SHA-256, and its `document` and licence keep naming the repository, path and commit that were screened.

### Settlement at closeout

<<<<<<< HEAD
Every `certified-screen-pending` candidate is settled in [`settlement.tsv`](settlement.tsv), one row per document (`sha256`, `document`, the `keys` it is pending for, `outcome`, `detail`); `screen.tsv` keeps the screen's own status, a function of licence and trigger alone. `outcome` is `byte-matched`, `differing`, `both-refuse` or `unsettled`, read from [`comparisons.tsv`](../../byte-match-ledger-measurements/comparisons.tsv): `crozier compare` over the finished tree against the document's tree in the certified-tree store, in both enum modes. Of the 3,467 pending documents, 218 had a stored pair tree: 176 byte-match and 42 differ, their causes in [`causes.tsv`](../../byte-match-ledger-measurements/causes.tsv). 14 are refused by Fern at the pair and by crozier for the matching reason, which is parity, not a gap (manager ruling a10); each row's `detail` names both refusals. The other 3,235 stay `unsettled`: untested documents, not known mismatches, whose certified generation the user left to the next version upgrade (manager rulings a17, a132); [`docs/byte-match-ledger.tsv`](../../byte-match-ledger.tsv) carries one `residual-ruled` row per key they leave unsettled. A byte-matched row's `detail` records its registration decision (manager ruling a18): registered as a corpus row where its key had no registered byte-matching witness, else `byte-matched, unregistered: key already witnessed by corpus row N`.
=======
Every `certified-screen-pending` candidate is settled in [`settlement.tsv`](settlement.tsv), one row per document (`sha256`, `document`, the `keys` it is pending for, `outcome`, `detail`); `screen.tsv` keeps the screen's own status, a function of licence and trigger alone. `outcome` is `byte-matched`, `differing`, `both-refuse` or `unsettled`, read from [`comparisons.tsv`](../../byte-match-ledger-measurements/comparisons.tsv): `crozier compare` over the finished tree against the document's tree in the certified-tree store, in both enum modes. Of the 3,467 pending documents, 258 had a stored pair tree: 206 byte-match and 52 differ, their causes in [`causes.tsv`](../../byte-match-ledger-measurements/causes.tsv). 14 are refused by Fern at the pair and by crozier for the matching reason, which is parity, not a gap (manager ruling a10); each row's `detail` names both refusals. The other 3,195 stay `unsettled`: untested documents, not known mismatches, whose certified generation the user left to the next version upgrade (manager rulings a17, a132); [`docs/byte-match-ledger.tsv`](../../byte-match-ledger.tsv) carries one `residual-ruled` row per key they leave unsettled. A byte-matched row's `detail` records its registration decision (manager ruling a18): registered as a corpus row where its key had no registered byte-matching witness, else `byte-matched, unregistered: key already witnessed by corpus row N`.
>>>>>>> cf75433f8f

## Populations

| population | what was read | documents screened | unfetchable entries |
|---|---|---:|---:|
| `registered` | every registered corpus row's committed source document (`tests/fixtures/corpus-sources.tsv`) | 405 | 0 |
| `apis-guru` | every `openapi.*` document of the pinned APIs.guru archive, `APIs-guru/openapi-directory` at `f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49`; this is where the earlier census's archive declarations come from | 1970 | 0 |
| `github` | every recorded GitHub code-search identity whose exact bytes this host now holds, recovered from the shared response cache or re-fetched at its commit, and this search's code-search hits fetched the same way | 57356 | 1388 |
| `sourcegraph` | every recorded Sourcegraph identity on github.com whose exact bytes this host now holds, recovered or re-fetched the same way | 9011 | 33 |
| `archive` | the APIs.guru served-index versions that have no document at the archive pin (`witness-search-apis.guru/unread-responses.jsonl`) | 0 | 0 |
| `handed-off` | every handed-off document `docs/fern-measurements/handed-off/documents.tsv` names by repository, path and commit | 131 | 0 |


A candidate is a document whose bytes the key's census selector declares, or one the earlier [named census](../witness-search-ledger-remainders/census.tsv) already listed for the key; every one of that census's 749 rows has a row here, as has every candidate the earlier combination searches' named censuses list (below), or a line of [removed.tsv](removed.tsv) where its document was verified gone ([below](#unreachable-candidates-and-the-shape-search)). The table above counts the first pass, [population.tsv](population.tsv). The archive's documents are named `<provider>[/<service>]/<version>`, the archive path less `APIs/` and the file name, since one service carries several versions.

## Earlier named censuses

Each earlier combination search's census lists candidates of these keys: [`witness-search-interaction-operation-combinations`](../witness-search-interaction-operation-combinations/census.tsv), [`witness-search-interaction-schema-combinations`](../witness-search-interaction-schema-combinations/census.tsv), [`witness-search-operation-combinations-bodies-responses`](../witness-search-operation-combinations-bodies-responses/census.tsv), [`witness-search-operation-combinations-parameters`](../witness-search-operation-combinations-parameters/census.tsv), [`witness-search-schema-combinations-models-unions-refs`](../witness-search-schema-combinations-models-unions-refs/census.tsv), [`witness-search-operation-combinations`](../witness-search-operation-combinations/census.tsv.gz), beside the ledger-remainders one. Read as this table names them, they list 13613 (key, candidate) pairs, and every one has a row or was verified gone. A GitHub or Sourcegraph document one names was planned at the commit and SHA-256 the census read it at ([census-identities.tsv](census-identities.tsv); a census row that kept no digest takes the one a candidate ledger read at that commit, else is pinned by the commit alone) and fetched through the guarded raw lane; where it was refused or never reached, its row is `unfetchable:<reason>` naming what was tried. A candidate named by SHA-256 alone takes the rows of the bytes held under that digest, or the row of the planned identity pinned to it; 172 rows name one that neither reaches, as `sha256:<hex>` in both `document` and `source` (under `github`: the earlier search read them from the retained raw-GitHub response cache), each `unfetchable:` with why no source is known. Two kinds of listing owe no row and are counted here only: 2 (key, fixture) pairs over 2 hand-written fixtures under `tests/fixtures/`, which are crozier's authored documents and no real-API candidate of any population here, and 4 pairs over 1 screened non-public inputs that kept no digest, which no row could name.

## Verdicts

| key | verdict | certified-screen-pending | `registered` | `apis-guru` | `github` | `sourcegraph` | `archive` | `handed-off` | `authored` | rejected-trigger | rejected-licence | unfetchable |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `combo-allof-unresolved-nested-pointer` | `exhausted` | 3 | 0 | 3 | 26 | 8 | 0 | 0 | 3 | 10 | 24 | 0 |
| `combo-anyof-beside-properties` | `witness` | 5 | 14 | 23 | 1905 | 822 | 0 | 4 | 390 | 2754 | 7 | 3 |
| `combo-array-defs-pointer` | `exhausted` | 0 | 1 | 0 | 83 | 27 | 0 | 0 | 9 | 107 | 3 | 1 |
| `combo-array-unresolved-nested-pointer` | `search-incomplete` | 4 | 1 | 6 | 814 | 31 | 0 | 1 | 9 | 0 | 63 | 794 |
| `combo-body-property-named-as-path-param` | `search-incomplete` | 3283 | 44 | 410 | 6266 | 1119 | 0 | 16 | 1563 | 1917 | 2567 | 88 |
| `combo-header-array-accepted-placements` | `search-incomplete` | 43 | 2 | 2 | 1408 | 61 | 0 | 0 | 1115 | 87 | 50 | 1313 |
| `combo-header-string-default` | `search-incomplete` | 109 | 15 | 54 | 1476 | 321 | 0 | 9 | 1116 | 1473 | 293 | 0 |
| `combo-map-beside-oneof` | `search-incomplete` | 13 | 10 | 3 | 1210 | 173 | 0 | 8 | 316 | 994 | 26 | 382 |
| `combo-map-unresolved-nested-pointer` | `exhausted` | 0 | 0 | 2 | 18 | 7 | 0 | 0 | 0 | 9 | 17 | 1 |
| `combo-nullable-allof-parent-own-property` | `witness` | 2 | 2 | 2 | 44 | 38 | 0 | 1 | 7 | 85 | 0 | 0 |
| `combo-property-anyof-composed-sibling` | `search-incomplete` | 158 | 3 | 1 | 266 | 24 | 0 | 0 | 14 | 0 | 31 | 111 |
| `combo-property-defs-pointer` | `exhausted` | 0 | 1 | 0 | 83 | 22 | 0 | 0 | 13 | 102 | 3 | 1 |
| `combo-property-unresolved-nested-pointer` | `search-incomplete` | 4 | 1 | 7 | 876 | 31 | 0 | 1 | 13 | 0 | 69 | 853 |
| `combo-query-param-inline-object` | `search-incomplete` | 60 | 5 | 33 | 4326 | 132 | 0 | 3 | 344 | 3054 | 29 | 1376 |
| `combo-request-unresolved-nested-pointer` | `search-incomplete` | 4 | 1 | 0 | 856 | 32 | 0 | 0 | 10 | 0 | 26 | 869 |
| `combo-required-query-array-enum-items` | `search-incomplete` | 36 | 9 | 25 | 844 | 250 | 0 | 5 | 255 | 1034 | 63 | 0 |
| `combo-response-unresolved-nested-pointer` | `search-incomplete` | 7 | 2 | 0 | 859 | 28 | 0 | 0 | 10 | 0 | 23 | 869 |
| `combo-success-anyof-nullable` | `search-incomplete` | 309 | 6 | 13 | 2989 | 79 | 0 | 2 | 326 | 2455 | 252 | 73 |
| `combo-success-oneof-nullable` | `search-incomplete` | 101 | 3 | 13 | 2816 | 24 | 0 | 1 | 301 | 2494 | 189 | 73 |
| `combo-tag-only-operation-id` | `search-incomplete` | 18 | 1 | 1 | 10 | 6 | 0 | 0 | 5 | 0 | 0 | 0 |
| `combo-unrequired-tag-anyof-reference` | `search-incomplete` | 197 | 32 | 51 | 2997 | 751 | 0 | 12 | 180 | 3414 | 232 | 0 |
| `combo-unrequired-tag-oneof-reference` | `search-incomplete` | 540 | 64 | 74 | 9029 | 1612 | 0 | 33 | 638 | 9665 | 602 | 5 |


A key reads `exhausted` where every candidate row is settled, or is `unfetchable` for a reason no fetch can answer (its pinned commit answers HTTP 404, 410 or 451, or its bytes parse as no document), and those are at most 5% of its rows; a certified-screen-pending document counts as settled only where both the pair and crozier refuse it (manager ruling a17 of the spec-pool search). It reads `witness` where a pending document byte-matches the pair and is the registered corpus row [registrations.tsv](../../byte-match-ledger-measurements/registrations.tsv) credits the key to, and every other candidate is settled by the same rule. The population columns count candidate rows; the last three count rows by status.

| key | verdict | why |
|---|---|---|
| `combo-allof-unresolved-nested-pointer` | `exhausted` | every candidate is settled (40 rows; 3 pending documents both refuse), and 0 are permanently unfetchable |
| `combo-anyof-beside-properties` | `witness` | corpus row 7310 `comfy-org-kling-lip-sync` declares the whole combination and byte-matches the pair in both enum modes; every candidate is settled (3155 rows), and 3 are permanently unfetchable |
| `combo-array-defs-pointer` | `exhausted` | every candidate is settled (119 rows; 0 pending documents both refuse), and 1 are permanently unfetchable |
| `combo-array-unresolved-nested-pointer` | `search-incomplete` | 4 certified-screen-pending documents are unsettled |
<<<<<<< HEAD
| `combo-body-property-named-as-path-param` | `search-incomplete` | 3168 certified-screen-pending documents are unsettled |
| `combo-header-array-accepted-placements` | `search-incomplete` | 36 certified-screen-pending documents are unsettled |
| `combo-header-string-default` | `search-incomplete` | 106 certified-screen-pending documents are unsettled |
=======
| `combo-body-property-named-as-path-param` | `search-incomplete` | 3120 certified-screen-pending documents are unsettled |
| `combo-header-array-accepted-placements` | `search-incomplete` | 36 certified-screen-pending documents are unsettled |
| `combo-header-string-default` | `search-incomplete` | 104 certified-screen-pending documents are unsettled |
>>>>>>> cf75433f8f
| `combo-map-beside-oneof` | `search-incomplete` | 8 certified-screen-pending documents are unsettled |
| `combo-map-unresolved-nested-pointer` | `exhausted` | every candidate is settled (26 rows; 0 pending documents both refuse), and 1 are permanently unfetchable |
| `combo-nullable-allof-parent-own-property` | `witness` | corpus row 7311 `roblox-toolbox-service` declares the whole combination and byte-matches the pair in both enum modes; every candidate is settled (94 rows), and 0 are permanently unfetchable |
| `combo-property-anyof-composed-sibling` | `search-incomplete` | 146 certified-screen-pending documents are unsettled |
| `combo-property-defs-pointer` | `exhausted` | every candidate is settled (118 rows; 0 pending documents both refuse), and 1 are permanently unfetchable |
| `combo-property-unresolved-nested-pointer` | `search-incomplete` | 1 certified-screen-pending documents are unsettled |
<<<<<<< HEAD
| `combo-query-param-inline-object` | `search-incomplete` | 56 certified-screen-pending documents are unsettled |
=======
| `combo-query-param-inline-object` | `search-incomplete` | 53 certified-screen-pending documents are unsettled |
>>>>>>> cf75433f8f
| `combo-request-unresolved-nested-pointer` | `search-incomplete` | 4 certified-screen-pending documents are unsettled |
| `combo-required-query-array-enum-items` | `search-incomplete` | 32 certified-screen-pending documents are unsettled |
| `combo-response-unresolved-nested-pointer` | `search-incomplete` | 5 certified-screen-pending documents are unsettled |
| `combo-success-anyof-nullable` | `search-incomplete` | 248 certified-screen-pending documents are unsettled |
| `combo-success-oneof-nullable` | `search-incomplete` | 87 certified-screen-pending documents are unsettled |
| `combo-tag-only-operation-id` | `search-incomplete` | 1 certified-screen-pending documents differ from the pair (manager ruling a9) |
| `combo-unrequired-tag-anyof-reference` | `search-incomplete` | 148 certified-screen-pending documents are unsettled |
| `combo-unrequired-tag-oneof-reference` | `search-incomplete` | 459 certified-screen-pending documents are unsettled |

## Unreachable candidates and the shape search

The keys in this section stayed undecided because most of their candidates answered HTTP 404 at the recorded commit. Each such candidate was asked for again, live, by `witness-populations-reachability.py`: the repository API for its repository; where that exists, the document at its recorded commit once more and at its default branch's head. **Repository not found** is a 404 from that API; **document gone** is a repository that exists where neither commit holds the document. Both are out of the inventory, one line per key and candidate with every answer in [removed.tsv](removed.tsv). **Recovered** is a document the default branch still holds: it stays, pinned to the commit it was read at. Every answer is in [reachability/verifications.jsonl](reachability/verifications.jsonl). A key outside this section that lists the same document keeps its own row as it was.

| key | verdict | verified | removed | repository not found | document gone | recovered | new from the search | inventory now | settled | unfetchable | unprocessed |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `combo-allof-unresolved-nested-pointer` | `exhausted` | 387 | 377 | 373 | 4 | 10 | 2 | 40 | 40 | 0 | 0 |
| `combo-anyof-beside-properties` | `witness` | 545 | 516 | 504 | 12 | 29 | 138 | 3158 | 3155 | 3 | 0 |
| `combo-array-defs-pointer` | `exhausted` | 794 | 772 | 762 | 10 | 22 | 40 | 120 | 119 | 1 | 0 |
| `combo-map-unresolved-nested-pointer` | `exhausted` | 314 | 304 | 299 | 5 | 10 | 0 | 27 | 26 | 1 | 0 |
| `combo-nullable-allof-parent-own-property` | `witness` | 6 | 6 | 0 | 6 | 0 | 30 | 94 | 94 | 0 | 0 |
| `combo-property-defs-pointer` | `exhausted` | 853 | 830 | 820 | 10 | 23 | 40 | 119 | 118 | 1 | 0 |


The search for new candidates asked for each key's own trigger spelling (`SHAPES` in `witness-populations-build.py`): regular expressions on Sourcegraph, which match the pointer itself, and phrases on GitHub code search, which matches words. Every page GitHub serves was read for a query it counts at 1,000 results or fewer; a larger one is `partitioned`: recorded, not paged. Documents a population already names were screened before and are not new, and this repository's own files are authored probes or copies of registered sources, no candidates; every other hit was fetched at the search's commit and screened for these keys only ([shape-identities.tsv](shape-identities.tsv), [continuation.tsv](continuation.tsv)). *New documents* counts a query's hits no population named; *candidates added* those whose bytes declare the key.

| key | source | query | outcome | hits | documents read | new documents | candidates added |
|---|---|---|---|---:|---:|---:|---:|
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" filename:openapi.json `` | answered, outstanding-index-truncation | 1103 | 773 | 304 | 0 |
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" filename:openapi.yaml `` | partitioned | 1882 | 0 | 0 | 0 |
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" filename:openapi.yml `` | answered | 547 | 506 | 331 | 0 |
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" filename:swagger.json `` | answered | 199 | 199 | 108 | 1 |
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" filename:swagger.yaml `` | answered | 303 | 303 | 186 | 0 |
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" path:openapi language:JSON `` | answered | 26 | 26 | 7 | 0 |
| `combo-allof-unresolved-nested-pointer` | github-code-search | `` "allOf" "$ref" "components/schemas" "definitions" path:openapi language:YAML `` | answered | 19 | 19 | 13 | 0 |
| `combo-allof-unresolved-nested-pointer` | sourcegraph | `` file:\.(ya?ml\|json)$ (/allOf[\"']?:/ AND /[\"']?\$ref[\"']?:\s*[\"']?#\/components\/schemas\/[^\/\"'\s]+\//) archived:yes patternType:standard count:all type:file `` | answered (a Sourcegraph backend was unavailable each time) | 151 | 159 | 92 | 1 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" filename:openapi.json `` | partitioned | 10320 | 0 | 0 | 0 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" filename:openapi.yaml `` | partitioned | 4208 | 0 | 0 | 0 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" filename:openapi.yml `` | answered | 364 | 346 | 145 | 14 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" filename:swagger.json `` | answered | 226 | 226 | 68 | 1 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" filename:swagger.yaml `` | answered | 451 | 451 | 142 | 3 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" path:openapi language:JSON `` | answered | 100 | 100 | 39 | 0 |
| `combo-anyof-beside-properties` | github-code-search | `` "anyOf" "properties" "required" "const" path:openapi language:YAML `` | answered | 57 | 57 | 40 | 0 |
| `combo-anyof-beside-properties` | sourcegraph | `` file:\.(ya?ml\|json)$ (/openapi[\"']?:\s*[\"']?3\./ AND /anyOf[\"']?:\s*(\[\s*\{\|-)\s*[\"']?[A-Za-z][\s\S]{0,600}?(const[\"']?:\|enum[\"']?:\s*(\[\s*[^,\]]+\]\|-[^\n]+\n\s*[^\s-]))/) archived:yes patternType:standard count:all type:file `` | answered (a Sourcegraph backend was unavailable each time) | 641 | 805 | 458 | 37 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" filename:openapi.json `` | answered | 290 | 290 | 199 | 32 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" filename:openapi.yaml `` | answered | 431 | 431 | 279 | 4 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" filename:openapi.yml `` | answered | 6 | 6 | 0 | 0 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" filename:swagger.json `` | answered | 2 | 2 | 1 | 0 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" filename:swagger.yaml `` | answered | 0 | 0 | 0 | 0 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" path:openapi language:JSON `` | answered | 2 | 2 | 1 | 0 |
| `combo-array-defs-pointer` | github-code-search | `` "items" "$ref" "components/schemas" "$defs" path:openapi language:YAML `` | answered | 6 | 6 | 5 | 0 |
| `combo-array-defs-pointer` | sourcegraph | `` file:\.(ya?ml\|json)$ /items[\"']?:\s*\{?\s*[\"']?\$ref[\"']?:\s*[\"']?#\/components\/schemas\/[^\/\"'\s]+\/([^\"'\s]+\/)?\$defs\// archived:yes patternType:standard count:all type:file `` | answered | 10 | 10 | 7 | 7 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" filename:openapi.json `` | partitioned | 1816 | 0 | 0 | 0 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" filename:openapi.yaml `` | partitioned | 3360 | 0 | 0 | 0 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" filename:openapi.yml `` | answered | 846 | 810 | 592 | 0 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" filename:swagger.json `` | answered | 242 | 242 | 171 | 0 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" filename:swagger.yaml `` | answered | 339 | 339 | 240 | 0 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" path:openapi language:JSON `` | answered | 45 | 45 | 17 | 0 |
| `combo-map-unresolved-nested-pointer` | github-code-search | `` "additionalProperties" "$ref" "components/schemas" "definitions" path:openapi language:YAML `` | partitioned | 1444 | 0 | 0 | 0 |
| `combo-map-unresolved-nested-pointer` | sourcegraph | `` file:\.(ya?ml\|json)$ /additionalProperties[\"']?:\s*\{?\s*[\"']?\$ref[\"']?:\s*[\"']?#\/components\/schemas\/[^\/\"'\s]+\// archived:yes patternType:standard count:all type:file `` | answered | 9 | 9 | 7 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" filename:openapi.json `` | answered | 20 | 20 | 19 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" filename:openapi.yaml `` | partitioned | 14288 | 0 | 0 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" filename:openapi.yml `` | partitioned | 1024 | 0 | 0 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" filename:swagger.json `` | answered | 8 | 8 | 8 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" filename:swagger.yaml `` | partitioned | 1980 | 0 | 0 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" path:openapi language:JSON `` | answered | 2 | 2 | 2 | 0 |
| `combo-nullable-allof-parent-own-property` | github-code-search | `` "allOf" "$ref" "nullable: true" "type: object" path:openapi language:YAML `` | answered | 372 | 355 | 259 | 0 |
| `combo-nullable-allof-parent-own-property` | sourcegraph | `` file:\.(ya?ml\|json)$ (/allOf[\"']?:\s*(\[\s*\{\|-)\s*[\"']?\$ref[\"']?:\s*[\"']?#\/components\/schemas\// AND /(?m)^( {6}( {6})?[\"']?\|( {8}( {8})?\|\t{4})\")nullable[\"']?:\s*true/) archived:yes patternType:standard count:all type:file `` | answered (a Sourcegraph backend was unavailable each time) | 1564 | 1580 | 1114 | 30 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" filename:openapi.json `` | answered | 326 | 326 | 231 | 32 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" filename:openapi.yaml `` | answered | 459 | 452 | 293 | 6 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" filename:openapi.yml `` | answered | 8 | 8 | 0 | 0 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" filename:swagger.json `` | answered | 2 | 2 | 1 | 0 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" filename:swagger.yaml `` | answered | 0 | 0 | 0 | 0 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" path:openapi language:JSON `` | answered | 2 | 2 | 1 | 0 |
| `combo-property-defs-pointer` | github-code-search | `` "properties" "$ref" "components/schemas" "$defs" path:openapi language:YAML `` | answered | 7 | 7 | 6 | 0 |
| `combo-property-defs-pointer` | sourcegraph | `` file:\.(ya?ml\|json)$ /[\"']?\$ref[\"']?:\s*[\"']?#\/components\/schemas\/[^\/\"'\s]+\/([^\"'\s]+\/)?\$defs\// archived:yes patternType:standard count:all type:file `` | answered (a Sourcegraph backend was unavailable each time) | 20 | 20 | 15 | 6 |


It spent 4548 raw-lane downloads (HTTP 200 4449, HTTP 404 99; 2.53 h at the lane's 2 s spacing), 1105 core REST requests, whose lowest reported allowance was 3162 of 5000 (63%), and 98 code-search requests, whose lowest was 5 of 10 (50%).

## How a row is read

* **trigger** — each key's sites are found in the parsed document, and each site's conditions are judged in order: the census selector's own conditions first, then the earlier search's `needs` (placement, requiredness, tag and default, pointer shape) or, for the five arm keys, the arm's condition as its `combination-cooccurrence.tsv` audit row states it. `exact` is a site meeting every condition; otherwise `partial:<condition>` names the first condition the furthest site misses, and `absent` means no site exists. Nested pointers are resolved by crozier's own component-pointer walk (the census's `local_schema_pointer_target`), which follows schema keywords only. The conditions are `CONDITIONS` in the reader, listed below.
* **licence** — read as `witness_screen.py` reads one (JSON read as JSON): the document's own `info.license` decides wherever it says anything. Only a document declaring none falls back: to the corpus row's recorded grant for a registered one, to nothing for an APIs.guru archive copy (an aggregation is no publisher grant), and to its repository's licence file at the pinned commit for a GitHub, Sourcegraph or handed-off one — read from the shared response cache, fetched through the guarded raw lane only for an exact trigger, and otherwise left `unread:`.
* **status** — `unfetchable:<reason>` where neither could be read; `rejected-trigger` for a `partial:` or `absent` trigger; for an exact one, `certified-screen-pending` under an admissible licence and `rejected-licence` under an inadmissible one. The reader refuses any other pairing.

### Trigger conditions

| key | conditions, in the order judged |
|---|---|
| `combo-allof-unresolved-nested-pointer` | `pointer-not-a-nested-component-pointer`, `nested-pointer-resolves` |
| `combo-anyof-beside-properties` | `no-properties-beside-anyof`, `a-member-is-a-reference`, `members-share-no-one-valued-tag-property`, `no-property-beside-the-tag` |
| `combo-array-defs-pointer` | `items-owner-not-type-array`, `pointer-not-through-a-defs-member`, `defs-pointer-does-not-resolve`, `defs-pointer-not-through-a-properties-segment` |
| `combo-array-unresolved-nested-pointer` | `items-owner-not-type-array`, `pointer-not-a-nested-component-pointer`, `nested-pointer-resolves` |
| `combo-body-property-named-as-path-param` | `no-path-parameter`, `body-writes-no-object-properties`, `no-body-property-named-as-a-path-parameter` |
| `combo-header-array-accepted-placements` | `schema-not-type-array`, `items-are-a-reference`, `items-not-type-string` |
| `combo-header-string-default` | `schema-declares-no-default`, `default-not-a-string`, `required-header-not-type-string`, `header-is-client-managed`, `header-not-on-every-operation` |
| `combo-map-beside-oneof` | `no-additional-properties-beside-oneof`, `additional-properties-neither-a-schema-nor-true`, `properties-declared-beside-the-map` |
| `combo-map-unresolved-nested-pointer` | `map-owner-not-type-object`, `pointer-not-a-nested-component-pointer`, `nested-pointer-resolves` |
| `combo-nullable-allof-parent-own-property` | `not-type-object`, `no-allof-reference-to-a-nullable-parent`, `no-own-property-declared`, `no-own-property-shares-a-nullable-parent-property-name` |
| `combo-property-anyof-composed-sibling` | `anyof-has-fewer-than-two-non-null-members`, `no-anyof-member-is-a-oneof` |
| `combo-property-defs-pointer` | `pointer-not-through-a-defs-member`, `defs-pointer-does-not-resolve`, `defs-pointer-not-through-a-properties-segment` |
| `combo-property-unresolved-nested-pointer` | `pointer-not-a-nested-component-pointer`, `nested-pointer-resolves` |
| `combo-query-param-inline-object` | `schema-is-a-reference`, `schema-not-primary-type-object`, `schema-declares-no-properties`, `parameter-not-required` |
| `combo-request-unresolved-nested-pointer` | `pointer-not-a-nested-component-pointer`, `nested-pointer-resolves` |
| `combo-required-query-array-enum-items` | `parameter-not-required`, `schema-not-primary-type-array`, `items-not-a-reference`, `items-target-declares-no-string-enum` |
| `combo-response-unresolved-nested-pointer` | `pointer-not-a-nested-component-pointer`, `nested-pointer-resolves` |
| `combo-success-anyof-nullable` | `anyof-success-schema-not-nullable` |
| `combo-success-oneof-nullable` | `oneof-success-schema-not-nullable` |
| `combo-tag-only-operation-id` | `operation-id-not-its-first-tag-and-underscores` |
| `combo-unrequired-tag-anyof-reference` | `no-member-is-a-reference`, `no-referenced-member-declares-a-string-enum-property`, `members-share-no-one-valued-tag-property`, `every-member-requires-its-tag` |
| `combo-unrequired-tag-oneof-reference` | `no-member-is-a-reference`, `no-referenced-member-declares-a-string-enum-property`, `union-declares-a-discriminator`, `members-share-no-one-valued-tag-property`, `every-member-requires-its-tag` |


## Registered rows on an aggregation's grant alone

38 registered corpus rows declare no `info.license` and record only an aggregation's grant (or are copied from an aggregation and record no publisher's). Under the ruling corpus rows 223 and 224 were withdrawn on, an aggregation's grant is no publisher grant, so this screen reads each one `inadmissible:` wherever it is a candidate. No corpus row is changed here: whether these rows stay registered is a decision taken to the user.

| row | corpus name | spec | aggregator |
|---|---|---|---|
| 114 | `daniweb-connect` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/daniweb.com/4/openapi.yaml | APIs-guru/openapi-directory |
| 115 | `chaingateway-io` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/chaingateway.io/1.0/openapi.yaml | APIs-guru/openapi-directory |
| 116 | `hubspot-events` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/hubapi.com/events/v3/openapi.yaml | APIs-guru/openapi-directory |
| 119 | `strapi-rest-api` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/strapi.io/strapi-rest-api/5.0.0/openapi.json | jentic/jentic-public-apis |
| 120 | `listennotes` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/listennotes.com/2.0/openapi.yaml | APIs-guru/openapi-directory |
| 121 | `vtex-pricing` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/vtex.local/Pricing-API/1.0/openapi.yaml | APIs-guru/openapi-directory |
| 128 | `agco-ats` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/agco-ats.com/main/v1/openapi.json | jentic/jentic-public-apis |
| 131 | `short-io` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/short.io/main/1.0.0/openapi.json | jentic/jentic-public-apis |
| 147 | `thrivecart` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/thrivecart.com/main/1.0.0/openapi.json | jentic/jentic-public-apis |
| 149 | `fergus` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/fergus.com/fergus-api/v1/openapi.json | jentic/jentic-public-apis |
| 152 | `nextgen` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/nextgen.com/main/1.0/meta/import/input-entry.json | jentic/jentic-public-apis |
| 154 | `skool` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/skool.com/main/1.0.0/openapi.json | jentic/jentic-public-apis |
| 155 | `spendesk` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/spendesk.com/main/1.0.0/openapi.json | jentic/jentic-public-apis |
| 156 | `billie` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/billie.io/main/2.0.0/openapi.json | jentic/jentic-public-apis |
| 157 | `alma-france` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/alma_france_api/main/1.0.0/openapi.json | jentic/jentic-public-apis |
| 158 | `outreach` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/outreach.io/main/2.0/openapi.json | jentic/jentic-public-apis |
| 160 | `billie-entry` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/billie.io/main/2.0.0/meta/import/input-entry.json | jentic/jentic-public-apis |
| 161 | `skool-entry` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/skool.com/main/1.0.0/meta/import/input-entry.json | jentic/jentic-public-apis |
| 163 | `cradl` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/cradl.ai/main/2026-01-28T09%3A00%3A46Z/openapi.json | jentic/jentic-public-apis |
| 193 | `nexmo-messages` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/nexmo.com/messages-olympus/1.4.0/openapi.yaml | APIs-guru/openapi-directory |
| 195 | `mindee-ocr` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/mindee.com/main/0.1.0/openapi.json | jentic/jentic-public-apis |
| 230 | `peopledatalabs` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/peopledatalabs.com/main/5.0/openapi.json | jentic/jentic-public-apis |
| 3479 | `vtex-marketplace-protocol` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/vtex.local/Marketplace-Protocol/1.0/openapi.yaml | APIs-guru/openapi-directory |
| 4000 | `stellastra-com` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/stellastra.com/1.0/openapi.yaml | APIs-guru/openapi-directory |
| 4001 | `contribly-com` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/contribly.com/1.0.0/openapi.yaml | APIs-guru/openapi-directory |
| 4010 | `azure-databox-management` | https://raw.githubusercontent.com/jentic/jentic-public-apis/047e4ec2befca70c4bcdd05f162b2c005fc7cdfe/apis/openapi/azure.com/databoxmanagementclient/2019-09-01/openapi.json | jentic/jentic-public-apis |
| 5300 | `eqivo-apostrophe-enums` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/github.com/v0.1/openapi.yaml | APIs-guru/openapi-directory |
| 5371 | `seldon-wrapper` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/seldon.local/wrapper/0.1/openapi.yaml | APIs-guru/openapi-directory |
| 5502 | `registered-literals-apis-guru-openapi-directory-9031af6a` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/journy.io/1.0.0/openapi.yaml | APIs-guru/openapi-directory |
| 5503 | `registered-literals-apis-guru-openapi-directory-7edd79be` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/keyserv.solutions/1.4.5/openapi.yaml | APIs-guru/openapi-directory |
| 5504 | `registered-literals-apis-guru-openapi-directory-72fccf73` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/nexmo.com/external-accounts/0.1.5/openapi.yaml | APIs-guru/openapi-directory |
| 5505 | `registered-literals-apis-guru-openapi-directory-468bf5ef` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/openaq.local/2.0.0/openapi.yaml | APIs-guru/openapi-directory |
| 5507 | `registered-literals-apis-guru-openapi-directory-a0bd29a9` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/visualstudio.com/v1/openapi.yaml | APIs-guru/openapi-directory |
| 5542 | `registered-literals-jentic-jentic-public-apis-a96f8580` | https://raw.githubusercontent.com/jentic/jentic-public-apis/eb9d12a2684b0fbcb5aecf51e8ae54dba0929743/apis/openapi/ironcladapp.com/ironclad/1/openapi.json | jentic/jentic-public-apis |
| 5600 | `registered-literals-apis-guru-openapi-directory-d8d536ea` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/unicourt.com/1.0.0/openapi.yaml | APIs-guru/openapi-directory |
| 5615 | `registered-literals-jentic-jentic-public-apis-2011299d` | https://raw.githubusercontent.com/jentic/jentic-public-apis/c72e13e0f80e71997209aba985eff6ef34869cd7/apis/openapi/assemblyai.com/main/1.3.4/meta/import/input-bundle.json | jentic/jentic-public-apis |
| 5618 | `registered-literals-apis-guru-openapi-directory-608e22dc` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/nexmo.com/subaccounts/1.0.8/openapi.yaml | APIs-guru/openapi-directory |
| 5619 | `registered-literals-apis-guru-openapi-directory-79291d99` | https://raw.githubusercontent.com/APIs-guru/openapi-directory/f04b8d0bcd39c52e1cf3ad7a5fe744709832ae49/APIs/plaid.com/2020-09-14_1.345.1/openapi.yaml | APIs-guru/openapi-directory |


## Missing populations

| population | what could not be had, what was tried, and why it failed |
|---|---|
| `github` | 0 of the 61321 planned GitHub documents were never fetched. The earlier acquisition's bytes were not retained on this host, so two paced acquisitions asked for them again: the first spent a manager-ruled bound of about six hours on the highest-ranked identities, and the spec-pool re-download (the user's, ruled by the manager as about 40 hours of paced fetching) asked every identity the first left unasked. 1456 fetched ones were refused (refused-http-404 1456). 713 of the planned documents are this search's own code-search hits, of which 701 were fetched. Each refused document its recorded hits tie to a key, and each unfetched hit, is a candidate the table keeps; with the earlier named censuses' refused, unreached and digest-only candidates (above) they are 6557 `unfetchable:<reason>` rows naming what was tried: a refused document under the keys its recorded hits match by field name (as the plan ranks it) with the SHA-256 the ledger recorded, a hit under the key whose query found it with `-`. A ledger document never asked that no earlier census lists is tied to a key only by the plan's field-name ranking: by the manager's ruling those heuristic associations, while never asked, are counted (per key, in the table below) rather than listed, and owe no row. |
| `sourcegraph` | 0 of the 10823 planned Sourcegraph documents were never fetched, on the same terms (asked by the same two acquisitions); 43 fetched ones were refused, and are 159 `unfetchable:<reason>` rows of the table on the same terms. The anonymous Sourcegraph search answered 29602 matches, which name no content digest to pin a fetch to, so none was planned. |
| `archive` | 98 served-index versions were acquired by an earlier run from mutable `api.apis.guru` URLs; 20 are byte-identical to registered corpus sources and are screened under `registered`, and the other 78 were not retained on this host. No immutable source names their bytes, so they were not re-fetched. |
| `handed-off` | 2 of the 146 handed-off documents record bytes only, with no repository, path or commit; their bytes were not retained on this host (not in the tree, the preflight cache or the response cache), so nothing names a source to fetch them from. |


What each population above could not give is missing for every key; a key's count of zero pending candidates stands only beside these rows, and a key reads `exhausted` only where its own unfetchable rows are permanent and few (the Verdicts section).

| key | population | what stays missing |
|---|---|---|
| `combo-allof-unresolved-nested-pointer` | github | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-allof-unresolved-nested-pointer` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-allof-unresolved-nested-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-allof-unresolved-nested-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-anyof-beside-properties` | github | 1 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-anyof-beside-properties` | sourcegraph | 1 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-anyof-beside-properties` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-anyof-beside-properties` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-array-defs-pointer` | github | 1 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-array-defs-pointer` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-array-defs-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-array-defs-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-array-unresolved-nested-pointer` | github | 767 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-array-unresolved-nested-pointer` | sourcegraph | 19 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-array-unresolved-nested-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-array-unresolved-nested-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-body-property-named-as-path-param` | github | 38 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-body-property-named-as-path-param` | sourcegraph | 7 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-body-property-named-as-path-param` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-body-property-named-as-path-param` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-header-array-accepted-placements` | github | 1266 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-header-array-accepted-placements` | sourcegraph | 27 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-header-array-accepted-placements` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-header-array-accepted-placements` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-header-string-default` | github | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-header-string-default` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-header-string-default` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-header-string-default` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-map-beside-oneof` | github | 354 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-map-beside-oneof` | sourcegraph | 17 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-map-beside-oneof` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-map-beside-oneof` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-map-unresolved-nested-pointer` | github | 1 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-map-unresolved-nested-pointer` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-map-unresolved-nested-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-map-unresolved-nested-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-nullable-allof-parent-own-property` | github | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-nullable-allof-parent-own-property` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-nullable-allof-parent-own-property` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-nullable-allof-parent-own-property` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-property-anyof-composed-sibling` | github | 101 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-property-anyof-composed-sibling` | sourcegraph | 4 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-property-anyof-composed-sibling` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-property-anyof-composed-sibling` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-property-defs-pointer` | github | 1 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-property-defs-pointer` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-property-defs-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-property-defs-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-property-unresolved-nested-pointer` | github | 824 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-property-unresolved-nested-pointer` | sourcegraph | 19 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-property-unresolved-nested-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-property-unresolved-nested-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-query-param-inline-object` | github | 1286 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-query-param-inline-object` | sourcegraph | 27 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-query-param-inline-object` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-query-param-inline-object` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-request-unresolved-nested-pointer` | github | 840 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-request-unresolved-nested-pointer` | sourcegraph | 19 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-request-unresolved-nested-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-request-unresolved-nested-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-required-query-array-enum-items` | github | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-required-query-array-enum-items` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-required-query-array-enum-items` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-required-query-array-enum-items` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-response-unresolved-nested-pointer` | github | 840 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-response-unresolved-nested-pointer` | sourcegraph | 19 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-response-unresolved-nested-pointer` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-response-unresolved-nested-pointer` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-success-anyof-nullable` | github | 30 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-success-anyof-nullable` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-success-anyof-nullable` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-success-anyof-nullable` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-success-oneof-nullable` | github | 30 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-success-oneof-nullable` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-success-oneof-nullable` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-success-oneof-nullable` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-tag-only-operation-id` | github | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-tag-only-operation-id` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-tag-only-operation-id` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-tag-only-operation-id` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-unrequired-tag-anyof-reference` | github | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-unrequired-tag-anyof-reference` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-unrequired-tag-anyof-reference` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-unrequired-tag-anyof-reference` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |
| `combo-unrequired-tag-oneof-reference` | github | 5 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-unrequired-tag-oneof-reference` | sourcegraph | 0 candidate rows permanently unfetchable (the pinned commit gone, or bytes no parser reads); 0 ledger documents tied to the key by field name alone never asked (counted, not listed) |
| `combo-unrequired-tag-oneof-reference` | archive | 78 served-index versions not retained on this host, behind mutable URLs |
| `combo-unrequired-tag-oneof-reference` | handed-off | 2 bytes-only documents not retained on this host, with no source recorded |


## Requests

**GitHub code search** — 32 requests, every one through `tools/witness-search/rate_limit_guard.py` and the shared response cache ([search/rate-limit-calls.jsonl](search/rate-limit-calls.jsonl)), for page 1 of each key's `path:openapi` YAML and JSON queries: 15 answered, 21 reported over 1,000 results and were recorded as partitions this bounded pass did not page, and 4 keys name no schema field a code search can spell ([search/queries.jsonl.gz](search/queries.jsonl.gz)). They yielded 713 new blob-pinned identities. The lowest remaining allowance any call reported was 8 of 10 (80%); no call fell below the guard's 40% floor, and it paused 0 times for the floor. It paused 30 times for its spacing (one code-search request per 30 s, 899 s in all, [search/index-pacing-waits.jsonl](search/index-pacing-waits.jsonl)). No core or contents REST request was made.

| at | bucket | status | remaining | limit |
|---|---|---|---:|---:|
| 2026-11-13 05:46 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:46 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:47 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:47 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:48 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:48 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:49 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:49 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:50 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:51 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:51 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:52 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:52 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:53 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:53 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:54 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:54 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:55 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:55 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:56 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:57 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:57 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:58 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:58 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 05:59 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 05:59 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 06:00 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 06:00 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 06:03 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 06:03 UTC | code_search | 200 | 8 | 10 |
| 2026-11-13 06:04 UTC | code_search | 200 | 9 | 10 |
| 2026-11-13 06:04 UTC | code_search | 200 | 8 | 10 |


Each pause the guard took on the code-search bucket, with the allowance it last reported:

| paused at | cause | seconds | remaining allowance |
|---|---|---:|---:|
| 2026-11-13 05:46 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:47 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:47 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:48 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:48 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:49 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:49 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:50 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:50 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:51 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:52 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:52 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:53 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:53 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:54 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:54 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:55 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:55 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:56 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:57 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:57 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:58 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:58 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 05:59 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 05:59 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 06:00 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 06:00 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 06:03 UTC | spacing | 30 | 9 of 10 |
| 2026-11-13 06:04 UTC | spacing | 30 | 8 of 10 |
| 2026-11-13 06:04 UTC | spacing | 30 | 9 of 10 |


**Sourcegraph** — 2 anonymous search requests through the guard's paced lane, HTTP 200, HTTP 200. The first was the one attempt the manager allowed; the second was an unintended repeat by a re-run of the search command before it learned to skip a recorded answer, and asked the same query.


**Raw lane** — 54309 exact-commit downloads from raw.githubusercontent.com between 2026-11-13 05:45 UTC and 2026-12-22 18:44 UTC, through the acquirer's paced raw lane (2 s spacing; the host publishes no allowance, so no remaining figure exists to log), each logged with its status and digest in [acquisition/raw-github-calls.jsonl](acquisition/raw-github-calls.jsonl): HTTP 200 52804, HTTP 404 1503, HTTP 500 1, HTTP 503 1. It paused 54174 times for its spacing. Every answer was written to the shared response cache. Each planned identity it reached is in [acquisition/acquisitions.jsonl](acquisition/acquisitions.jsonl) with how its bytes were had: raw 52905, refused-http-0 80, refused-http-404 1801, refused-http-500 1, shared-cache 2801, store 36524.


## Reproduce

```sh
# The acquisition plan from the committed ledgers, and the bounded live search.
uv run --locked --all-packages python tools/witness-search/witness-populations-build.py identities \
  --output docs/openapi-surface/witness-search-combination-populations/identities.tsv.gz
GITHUB_TOKEN=... uv run --locked --all-packages python tools/witness-search/witness-populations-build.py search \
  --evidence docs/openapi-surface/witness-search-combination-populations/search \
  --identities docs/openapi-surface/witness-search-combination-populations/identities.tsv.gz \
  --output docs/openapi-surface/witness-search-combination-populations/search-identities.tsv
# Every GitHub and Sourcegraph document the earlier named censuses list, at the commit they read it at.
uv run --locked --all-packages python tools/witness-search/witness-populations-build.py census \
  --output docs/openapi-surface/witness-search-combination-populations/census-identities.tsv
# Exact bytes into the host store: the store, the shared cache, then the paced raw lane, by rank.
uv run --locked --all-packages python tools/witness-search/population_screen.py acquire \
  --identities <plan> --evidence docs/openapi-surface/witness-search-combination-populations/acquisition \
  --budget-seconds <seconds>
# The manifest, the screen and this README.
uv run --locked --all-packages python tools/witness-search/witness-populations-build.py manifest \
  --identities docs/openapi-surface/witness-search-combination-populations/identities.tsv.gz \
  --identities docs/openapi-surface/witness-search-combination-populations/search-identities.tsv \
  --identities docs/openapi-surface/witness-search-combination-populations/census-identities.tsv \
  --archive <extracted openapi-directory tree>
uv run --locked --all-packages python tools/witness-search/population_screen.py screen --workers 8 --fetch-licence
# The second pass: verify what a fetch refused, search for new candidates, and screen both for its keys.
GITHUB_TOKEN=... uv run --locked --all-packages python tools/witness-search/witness-populations-reachability.py --key <key>...
GITHUB_TOKEN=... uv run --locked --all-packages python tools/witness-search/witness-populations-build.py shapes \
  --evidence docs/openapi-surface/witness-search-combination-populations/shape-search \
  --output docs/openapi-surface/witness-search-combination-populations/shape-identities.tsv
uv run --locked --all-packages python tools/witness-search/population_screen.py acquire \
  --identities docs/openapi-surface/witness-search-combination-populations/shape-identities.tsv \
  --evidence docs/openapi-surface/witness-search-combination-populations/shape-acquisition
uv run --locked --all-packages python tools/witness-search/witness-populations-build.py continuation
uv run --locked --all-packages python tools/witness-search/population_screen.py screen --fetch-licence \
  --manifest docs/openapi-surface/witness-search-combination-populations/continuation.tsv \
  --onto docs/openapi-surface/witness-search-combination-populations/population.tsv --key <key>...
uv run --locked --all-packages python tools/witness-search/witness-populations-record.py
# The suite holds this README to its evidence (`--check` exits 1 when it is stale).
uv run --locked --all-packages python tools/witness-search/witness-populations-record.py --check
```
