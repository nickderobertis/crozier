# `emoji-tag-reference-identifiers`

**Kind:** `fern-defect`. A tag whose name holds a character no Python
identifier admits: Fern's `README.md` and `reference.md` spell its client
accessor, source link and imports with the raw character, although its own
package names the module by an identifier.

## The input

[`marina-emoji-tag/openapi.yml`](../../fern-measurements/examples-docs/marina-emoji-tag/openapi.yml),
a crozier-authored document declaring the tags `Moorings` and
`🚧 Legacy endpoints` at its top level, and two operations tagged with the
second. The real dystore API tags its unsupported operations
`⚠️ Not supported yet` the same way.

## Fern's output

Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3, in the workspace
`tools/fern-goldens/generate-fern-fixture.sh` scaffolds, exits 0; the
comment-stripped tree is the case's `fern-expected/`. The package's module is
`src/fern/legacy_endpoints/`, and its client exposes `legacy_endpoints`
(`src/fern/client.py` line 91). Yet `README.md` calls
`client.🚧_legacy_endpoints.list_legacy_moorings(...)` (lines 43, 63, 80, 97,
128 and 143), and `reference.md` writes `client.🚧_legacy_endpoints.` with the
link `src/fern/🚧_legacy_endpoints/client.py` for both operations (lines 3 and
60) and in both calls (lines 22 and 79).

## Why it is a defect

Running each tree's first `README.md` usage block with its own package on
`PYTHONPATH` (Python 3.12, `httpx`, `pydantic` 2.14.1; the base URL pointed at
a closed local port):

```text
fern     client.🚧_legacy_endpoints.list_legacy_moorings(
         SyntaxError: invalid character '🚧' (U+1F6A7)                     exit 1
crozier  client.legacy_endpoints.list_legacy_moorings(
         httpx.ConnectError: [Errno 111] Connection refused               exit 1
```

Fern's documented call does not compile, so it cannot reach the method; the
same call through crozier's documented accessor is valid Python, resolves the
method and sends the request (`inspect.signature(...).bind(include="buoys")`
binds). Of the links each `reference.md` writes:

```text
fern     src/fern/🚧_legacy_endpoints/client.py   missing
crozier  src/fern/legacy_endpoints/client.py      exists
```

The docs contradict the generated code, a defect under the defect rule. In the
dystore golden (`tests/fixtures/dystore-api/expected/`), generated from a
document tagged `⚠️ Not supported yet`, the README's snippets name no such
operation at this pair, but `reference.md` writes the raw spelling in 13 usage
blocks (the first at line 5544, `client.⚠️_not_supported_yet.get_user_orders(`)
and their links (line 5509 onward); compiling the first fails with
`SyntaxError: invalid character '⚠' (U+26A0)`.

## crozier's output

crozier writes the same tree but for those lines: every occurrence of the raw
spelling in `README.md` and `reference.md` is the module identifier its package
defines, `legacy_endpoints`.

## The parity rule

The rule accepts one aligned line pair of `README.md` or `reference.md` when
the parsed source document has an operation tag whose words, lowered and joined
by `_`, hold a character no Python identifier admits, the identifier left once
those characters and the surrounding `_` are removed names a module crozier's
package holds (`src/<package>/<module>/client.py`), and Fern's line is
crozier's with every occurrence of that identifier replaced by the raw
spelling. `examples_docs_measurements_match_fern` and
`examples_docs_cases_fail_on_an_adjacent_unexplained_byte` in
`crates/crozier-e2e/tests/e2e/examples_docs.rs` hold the case; the line ledger
is recorded from `src/parity.rs`, never hand-edited.

## A method named from a summary

The ledger row `output:a93ff7eaeecc/non-identifier-method-name-reference`
widened the entry. gaggiuino's local profiler document (witness
`a93ff7eaeecc…`) declares two operations without an `operationId` summarised
`Get the haUserId → notify service mapping` and `Update the haUserId → notify
service mapping`. Both sides' `orders/client.py` define
`get_the_ha_user_id_notify_service_mapping` and
`update_the_ha_user_id_notify_service_mapping`, and the certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0)'s own docstring
examples call them so; its `reference.md` keeps the arrow:

```text
- <details><summary><code>client.orders.<a href="src/fern/orders/client.py">get_the_ha_user_id→_notify_service_mapping</a>() -> NotifyMappingView</code></summary>
+ <details><summary><code>client.orders.<a href="src/fern/orders/client.py#L784-L808">get_the_ha_user_id_notify_service_mapping</a>() -> NotifyMappingView</code></summary>
- client.orders.get_the_ha_user_id→_notify_service_mapping()
+ client.orders.get_the_ha_user_id_notify_service_mapping()
```

The documented call is not valid Python and names no method the client
defines, so the heading's link finds no lines to anchor. Measured with `crozier
compare` against the pair's cached `python-enums` tree, the four lines are
reported as `emoji-tag-reference-identifiers` (`reference.md:6163`, `:6184`,
`:6212`, `:6247`); the comparison's remaining difference is another ledger row
(the streaming docstring's wrap): `Totals: 0 matched, 1 mismatched, 0 could not
check`.

The rule accepts such a line when crozier's names a method its clients define
(a heading's range taken out when it is exactly the method's lines), Fern's is
crozier's with every occurrence of that name replaced by a spelling holding
characters no identifier admits, those characters each appear in the
`summary` of an operation without an `operationId`, and dropping them (with
the doubled `_` they leave) from Fern's spelling gives crozier's name. Its
unit test is
`emoji_tag_reference_identifiers_admit_a_summary_named_method_spelt_raw`; the
end-to-end journey is
`gap_ledger_departures_c2::a_summary_named_methods_identifier_is_kept_in_the_reference_as_a_catalogued_departure`,
which also checks the client defines the method crozier's documented call
names.
