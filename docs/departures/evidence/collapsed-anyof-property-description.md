# `collapsed-anyof-property-description`

**Kind:** `richer-documentation`. An object property declaring a description
beside an `anyOf` of two inline string alternatives that both sides type as one
`str`: Fern keeps the first alternative's schema and documents nothing, crozier
documents the property's own description.

## The input

[`marina-skipper-refs/openapi.yml`](../../fern-measurements/examples-docs/marina-skipper-refs/openapi.yml),
a crozier-authored document whose `CharterBooking` (posted as a flattened body)
and `Charter` (returned as a model) each declare the required property
`skipper: {anyOf: [{type: string, format: uuid}, {type: string}], description:
"The skipper's ID or licence number."}`. The real LangChain agent server API
declares the same shape on `assistant_id` of `RunCreateStateful`,
`RunCreateStateless`, `CronCreate` and `ThreadCronCreate`.

## Fern's output

Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3, in the workspace
`tools/fern-goldens/generate-fern-fixture.sh` scaffolds, exits 0; the
comment-stripped tree is the case's `fern-expected/`. `types/charter.py:10`
declares `skipper: str`, both `book_charter` docstrings list `skipper : str`
with no description (`charters/client.py:39`, `:119`), and `reference.md:40`
reads ``**skipper:** `str` ``. The new pair documents this property exactly as
the previous one (Fern CLI 5.67.1, fern-python-sdk 5.20.0) did: the departure
holds unchanged.

The registered `langchain-agent-server` golden, regenerated at this pair, does
the same for `assistant_id`, which its source declares as `{"anyOf": [{"type":
"string", "format": "uuid", "title": "Assistant Id"}, {"type": "string",
"title": "Graph Id"}], "description": "The assistant ID or graph name to run.
…"}`: `types/run_create_stateful.py:24` and `types/run_create_stateless.py:20`
declare a bare `assistant_id: str`, and `reference.md` lines 3574 and 3774 read
``**assistant_id:** `str` `` with no text after the type.

## Both sides are valid; crozier's documents the declared description

Re-run at this pair over `marina-skipper-refs`:

```text
fern     types/charter.py:10   skipper: str
crozier  types/charter.py:10   skipper: str = pydantic.Field()
crozier  types/charter.py:12   The skipper's ID or licence number.
fern     reference.md:40       **skipper:** `str`
crozier  reference.md:40       **skipper:** `str` — The skipper's ID or licence number.
crozier  charters/client.py:40     The skipper's ID or licence number.
```

The source declares the description on the property, not on its first
alternative:

```text
Charter skipper description: "The skipper's ID or licence number." | first member description: None
```

Validating with each tree's own model (`Charter.model_validate`, Python 3.12,
pydantic 2.14.1), both accept `{"skipper": "LIC-2231", "vessel": "Tern"}` as a
`str` and both reject a body without `skipper` (`ValidationError`): the type and
requiredness are identical, and crozier's adds only the specification's text.

```text
fern accepts 'LIC-2231' str
fern rejects a body without skipper: ValidationError
crozier accepts 'LIC-2231' str
crozier rejects a body without skipper: ValidationError
```

## The parity rule

On an aligned pair of lines, the rule accepts a `reference.md` parameter row
that Fern ends bare and crozier ends with the property's description, and a
model field Fern declares `<name>: <type>` that crozier declares
`<name>: <type> = pydantic.Field()`. On lines only crozier writes, it accepts
the description lines under a docstring's `<name> : <type>` entry, and the
docstring block (with the blank line after it) that follows such a model field,
when their text is that description. Each needs the parsed source document to
declare such a property: an `anyOf`/`oneOf` of two or more inline non-null
scalar alternatives, the first undescribed, with the description on the
property. `examples_docs_measurements_match_fern` and
`examples_docs_cases_fail_on_an_adjacent_unexplained_byte` in
`crates/crozier-e2e/tests/e2e/examples_docs.rs` hold the case, and
`langchain_agent_server_matches_fern_output` holds the registered golden; the line ledger
is recorded from `src/parity.rs`, never hand-edited.

## A sole reference member's description

The ledger row `output:7d4bb105b61b/single-ref-anyof-sibling-description`
widened the entry. wso2's OpenAI document (witness `7d4bb105b61b…`,
`wso2/api-platform/llm-provider-specs/openai/openapi.yaml`) declares
`FileSearchTool.filters` as `anyOf: [{$ref: Filters, description: A filter to
apply.}]` and `WebSearchPreviewTool.user_location` the same way over
`ApproximateLocation` ("The user's location"). the certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0) types the field the
referenced class and drops the description beside the `$ref`; crozier keeps it:

```text
-     filters: typing.Optional[Filters] = None
+     filters: typing.Optional[Filters] = pydantic.Field(default=None)
+     """
+     A filter to apply.
+     """
```

Measured with `crozier compare` against the pair's cached `python-enums` tree,
those lines are reported as `collapsed-anyof-property-description`
(`src/fern/types/file_search_tool.py:37`–`:40`,
`web_search_preview_tool.py:22`–`:26`); the comparison's remaining differences
are other ledger rows: `Totals: 0 matched, 1 mismatched, 0 could not check`.
The rule also reads a property describing nothing itself whose `anyOf`/`oneOf`
is one `$ref` member carrying a `description`, and accepts Fern's `<name>:
<type> = None` against crozier's `<name>: <type> =
pydantic.Field(default=None)` with the docstring block after it. Its unit test
is `collapsed_anyof_property_description_admits_a_sole_reference_members_description`;
the end-to-end journey is
`gap_ledger_departures_c2::a_sole_reference_members_description_is_kept_as_a_catalogued_departure`
in `crates/crozier-e2e/tests/e2e/gap_ledger_departures_c2.rs`.
## A variant's described discriminant

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) leaves a second
declared description off the same way. The ctrlX OS network manager document
(gap ledger witnesses `898b849bffad…` and `92449b4027e9…`) declares `TaskPing`
as `allOf: [$ref Task, $ref TaskPing_allOf]`, `Task` discriminating on
`action` and `TaskPing_allOf.action` a one-value `enum: [ping]` described `The
ping task`. The pair's `types/task_ping.py:17` reads a bare `action: str`;
crozier types it `str` too and documents the description beneath it, as for
the collapsed `anyOf`. The rule admits it when the parsed source declares such a
variant: an `allOf` holding a `$ref` to a base whose `discriminator.propertyName`
names the property beside a member redeclaring it as a described one-value
`enum` (`collapsed_anyof_property_description_admits_a_variant_discriminant_description`
in `src/departures.rs`).

## A property whose Python name differs

A document (sha256 prefix `f2c880b5`) describes a required property whose `anyOf` of
number constants collapses to one Python type, and whose wire name is not its Python
name. The stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0)
writes the `typing_extensions.Annotated[…]` field with its aliases and no description.
crozier writes `description=` in the same `pydantic.Field` and the docstring. Both parse
alike; the text is the document's own.

The journey `comparison_rules::an_aliased_collapsed_property_keeps_its_description`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:f2c880b5c7cd/aliased-collapsed-anyof-description`.
