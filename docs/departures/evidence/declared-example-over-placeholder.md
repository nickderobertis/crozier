# `declared-example-over-placeholder`

**Kind:** `usefulness`, granted by design-review ruling 2
(`falsy-property-example`, decided 2026-11-01): crozier keeps the example the
API's author declared where the certified pair discards it for a placeholder of
its own. This node applies the same ruling's principle to two further handed-off
causes, `example-enum-member` and the kept sub-rules of `example-value-source`
(`ruling-applied:falsy-property-example` in
[`example-values.tsv`](../../fern-measurements/handed-off/example-values.tsv)).

A declared scalar its own schema rejects is not kept: where Fern's placeholder
satisfies the schema crozier writes it, matching Fern (the apifox lab's
`bucket=""` beneath `minLength: 3`, corpus row
`registered-literals-gk0wk-openapi-thrift-cc8bee73`, is Fern's
`bucket="bucket"`), and otherwise
[`schema-rejected-declared-example`](schema-rejected-declared-example.md)
repairs it, as Fern's own invalid placeholder is repaired (the same lab's
`request_id=""` and Fern's `"X-Request-Id"`, both beneath `format: uuid`).

## The input

Three crozier-authored documents, each with the certified pair's fresh tree
(Fern CLI 5.163.1, `fernapi/fern-python-sdk` 5.41.3, generated through
`tools/fern-goldens/fern-references.py generate measurements`) beside it:

- [`falsy-property-example/openapi.yml`](../../fern-measurements/handed-off/example-values/falsy-property-example/openapi.yml):
  `POST /buoys` takes a required header `X-Survey-Ref` declaring `example: ""`
  and a multipart body whose parts declare `label: ""`, `depth_metres: 0` and
  `harbour: north-basin`.
- [`example-enum-member/openapi.yml`](../../fern-measurements/handed-off/example-values/example-enum-member/openapi.yml):
  the body's `kinds` array names `AlertKind`, an enum of `*`, `beacon_lit`,
  `beacon_out` declaring `example: beacon_lit`.
- [`example-value-source/openapi.yml`](../../fern-measurements/handed-off/example-values/example-value-source/openapi.yml):
  a multipart part `title` (`example: Lizard Point`), a query parameter
  `scale` (`example: "1:25000"`) on an operation answering `application/pdf`,
  and a path parameter `harbourSlug` (`example: cornwall/porthleven`) beside
  `berthRef`, whose schema is `{}`.

## Both outputs and the declared value

`reference.md`, the certified pair's line first and crozier's second (the same
pairs appear in `README.md` and both docstrings of each method):

```text
falsy-property-example   survey_ref="X-Survey-Ref",   survey_ref="",            declared ""
                         label="label",               label="",                 declared ""
                         depth_metres=1,              depth_metres=0,           declared 0
                         harbour="harbour",           harbour="north-basin",    declared north-basin
example-enum-member      AlertKind.ALL                AlertKind.BEACON_LIT      declared beacon_lit
                         "*"   (literals)             "beacon_lit"   (literals)
example-value-source     title="title",               title="Lizard Point",     declared Lizard Point
                         scale="scale",               scale="1:25000",          declared 1:25000
                         harbour_slug="harbourSlug",  harbour_slug="cornwall/porthleven"
```

On both sides each value has the argument's annotated type (a `str`, an `int`
or a member of the argument's enum, read off the generated signatures; no call
was executed): no binding defect is claimed either way. The certified pair's values are synthesized from
the argument's name (or its enum's first member); crozier's are the values the
document declares, which the ruling keeps. Synthesized placeholders never count
as more useful.

## The shapes the four open handed-off items added

The same principle covers four further shapes, each in the measurements above
or in [`R4/openapi.yml`](../../fern-measurements/handed-off/example-values/R4/openapi.yml), the certified pair's line(s) first:

```text
importer-declined body  request=[StoreLine(), StoreLine()]          request=[StoreLine(item_id="6f1c2a3e-…", crates=4)]   declared: the body's named example
                        request={"string": {"key": "value"}}       request={"0": {"entry": "oiled hinges", …}, "1": …}
                        request=[{"key": "value"}, {"key": "value"}] request=[0, {"entry": "swept deck"}]
multipart object part   label="label"                               label="spring refit"                          declared: task.label example
falsy examples map      (q left out; search_keepers())              q="" (search_keepers(q=""))                   declared: examples {blank: {value: ""}}
union property          match="match"                               match=["depth"]                               declared: [depth]
```

The first three come from operations answering `text/plain` (`removeGalleyStores`,
`appendGalleyLog`, `amendGalleyLog`), where the certified pair's importer
builds no example and its fallback writes placeholders; the region rule
admits Fern's `request=` only when it holds nothing but those placeholders
(no keyword argument, strings `string`/`key`/`value`, numbers `1`/`1000000`),
and crozier's only when its every string and number is one the operation's
body examples declare. The real witnesses are ihulsbus's `delete_recipe_amounts`
and SeekStorm's `index_document`/`update_document` (runZero's `import_task.name`,
unicourt's `q`).

## The rule

`declared_values::declared_example_over_placeholder` admits a worked-example
argument line only where Fern writes the argument's wire name, `1`,
`1000000`, `1.1` or `True`, and crozier writes exactly the literal the source
document declares for that argument in one of the shapes above; or an enum list
item where Fern names the enum's first member and crozier the member its schema
declares as its example. The `multipart-object-required-file-example` region
tolerates exactly these lines beside the file it corrects. The crozier-e2e test
`handed_off_example_values::declared_value_departures_hold_only_their_lines`
shows an adjacent unexplained change still fails.

## An urlencoded form answering no JSON

peach-payments' `checkout_generation_initiate_payment` posts `Checkout` urlencoded
and answers `text/html`, so the certified pair imports no example and writes its
placeholders: the header's camelCase name (`referer`) and each form part's name or
constraint-sized sample (`mandarin` for `minLength: 8`). The author declared
`https://mydemostore.com` and `OrderNo453432`; crozier keeps those by ruling 2's
principle (`non-json-body-property-example`, recorded `ruling-applied:falsy-property-example`).

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.

## A free-form object property's declared `examples[0]`

Measured at the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0, on
witness `60cc3990` (fieldflow's `examples/n8n_openapi.yaml`, `python-enums`).
Its `credential.data` and `workflow.connections` are `type: object` with no
other keyword and an OpenAPI 3.1 `examples` array:

```yaml
data:
  type: object
  writeOnly: true
  examples:
    - token: ada612vad6fa5df4adf5a5dsf4389adsf76da7s
connections:
  type: object
  examples:
    - Jira: {main: [[{node: Jira, type: main, index: 0}]]}
```

The pair writes its free-form placeholder for both, `data={"key": "value"}` and
`connections={"key": "value"}` (`create_a_credential`; `create_a_workflow` and
`update_a_workflow`, sync and async, and `reference.md`); crozier writes the
declared `examples[0]`. A free-form object accepts every object, so both values
are valid; crozier's is the one the author declared. The region rule
`kept_free_form_object_example` pairs each `<name>={…}` argument of the two
files, on one line or wrapped, and admits crozier's only where Fern's is
exactly `{"key": "value"}`, the property is free-form, and crozier's value is
the literal of that property's declared first example.

```text
$ crozier compare <dir>/crozier.yml   # reference: the pair's cached 60cc3990 tree
  reference.md:113 declared-example-over-placeholder
  reference.md:1185 declared-example-over-placeholder
  reference.md:1348 declared-example-over-placeholder
  src/fern/credential/client.py:77 declared-example-over-placeholder
  src/fern/credential/client.py:220 declared-example-over-placeholder
  src/fern/workflow/client.py:169 declared-example-over-placeholder
  src/fern/workflow/client.py:300 declared-example-over-placeholder
  src/fern/workflow/client.py:723 declared-example-over-placeholder
  src/fern/workflow/client.py:870 declared-example-over-placeholder
Totals: 1 matched, 0 mismatched, 0 could not check
```


## A multipart part's examples array, and a scalar map's examples[0]

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) disregards two
more kinds of declared value.

- **A multipart part's `examples` array.** A part that declares an OpenAPI 3.1
  `examples` array and no `example` gets the pair's wire-name placeholder.
  Mistral's `AudioTranscriptionRequest.model` (`examples: [voxtral-mini-latest,
  voxtral-mini-2507]`, in two of atacan/MistralAPI's descriptions) is written
  `model="model"`. crozier writes `model="voxtral-mini-latest"`. The part is
  `type: string`, so the entry is valid for it.
- **A string or boolean map's `examples[0]`.** A map whose values are one plain
  scalar type gets the pair's placeholder for that type. Open Wearables'
  `BulkProviderSettingsUpdate.providers` (`additionalProperties: {type:
  boolean}`) is written `providers={"key": True}`. crozier writes the declared
  `{"apple": True, "garmin": True, "polar": False, "suunto": True}`.

Every value in crozier's map must be of the map's type, or the rule refuses it.
It also refuses a map of any other value type. The cases are
`a_multipart_part_s_examples_array_is_kept_only_where_it_declares_no_example`
and `a_boolean_map_argument_keeps_its_declared_example_over_the_pair_s_placeholder`
in `src/departures/declared_values.rs`.

## A required nullable property's examples array

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) reads no value
from an OpenAPI 3.1 `examples` array on a required property that admits null.
Mistral's `ChatCompletionRequest.model` (`anyOf: [string, null]`, `examples:
[mistral-small-latest]`) and `FIMCompletionRequest.model` (`examples:
[codestral-2405]`) show this. The pair's `reference.md` passes `model=None`, and
its `chat/client.py` and `fim/client.py` docstrings leave the argument out.
crozier passes the declared string in every writer. That string is valid for
the property's string member, and `model` is a keyword of both methods.

A property that declares its own `example` is not covered, because the pair
reads that value itself. An optional property is not covered either, and the
rule never applies outside a docstring or `reference.md`. The case is
`a_required_nullable_property_s_examples_array_is_kept_over_none_and_omission`
in `src/departures/declared_values.rs`.

## A union property's whole-number example in its docstring spelling

Better Stack's `CreateAutomationTokenRequest.expiresInDays` is an `anyOf` of
one-value number enums (`[30]`, `[90]`, `[180]`, `[365]`) exampled `90`. The
certified pair passes its number placeholder `1.1`, which no alternative
admits. crozier passes the declared `90`. The docstring writer spells a whole
number for a `float` field with a fraction, so the value reads `90` in
`reference.md` and `90.0` in the `tokens/client.py` docstrings. The rule
accepts both spellings of the declared integer and no other number. The case is
`a_union_property_s_whole_number_example_is_kept_in_its_docstring_float_spelling`.

## A declined operation's whole worked call

The cached witness `8d4010ac4d90…` (gap
`example-value:8d4010ac4d90/declared-operation-examples-vs-placeholders`,
classified crozier-more-useful) is hyperdx's v2 API. `POST /api/v2/dashboards`
and `PUT /api/v2/dashboards/{id}` declare request body `examples`
(`simpleTimeSeriesDashboard`, `updateDashboard`), and the `{id}` path
parameter declares `example: 65f5e4a3b9e77c001a567890`. The certified pair's
`reference.md` and `dashboards/client.py` docstrings use none of them. They
write its IR fallback instead: `name="name"`, `id="id"`, and two
`TileInput(name="name", x=23, y=1, w=24, h=1)` items. Here `x=23` and `w=24`
are `TileBase`'s maxima. Why the importer declines these examples cannot be
read from the document. crozier writes the first declared body example and
the parameter example (`name="API Monitoring Dashboard"`,
`id="65f5e4a3b9e77c001a567890"`, its tiles, tags and filters), importing the
classes they construct (`FilterInput_QueryExpression`).

`declared_call_over_fallback` claims the whole worked call (`client.….method(`
through the line closing it, paired by its identical opening line) under four
conditions:

- Fern's side holds only placeholders: strings that are a keyword it passes, a
  property name or `string`/`key`/`value`, and whole numbers.
- Every literal on crozier's side is a value or key that some operation's body
  or parameter examples declare.
- At least one of crozier's literals is such a declared string that is not a
  keyword.
- It is the last resort: no line or added rule explains the call's differing
  lines, and no other rule's region applies anywhere in the file.

Once the call is replaced, `replaced_call_imports` claims a pair of
`from <module> import …` lines that differ only by names crozier's snippet no
longer uses and Fern's uses. It applies only where Fern's snippet is the
fallback: its worked calls pass placeholders alone, and at least one string.
A pure reordering, and an import pair another rule's line recogniser
explains, are refused.

## A multipart `[]` property's declared array

Uploadcare's `create_files_group` docstrings (witness `2af57889ca35…`) pass
`files=["files[]"]`, the wire name as a placeholder. crozier passes the body
example's `files[]` array (two file UUIDs) under the same keyword.
`bracket_array_block` claims the block pair. Fern's block holds exactly
`["<wire>"]`, and crozier's holds exactly the declared strings, at the same
indent and in the same differing run. reference.md's `files_array=` spelling
of the same call is `bracket-query-parameter-call-keyword`'s.

## A typeless restatement of a parent's scalar property

nexmo-messages' `send_message` body is a `oneOf` whose SMS arm is an `allOf`
of `$ref: Text` and an inline member restating `text` with a description
alone. `Text` declares `text: {type: string, example: "Nexmo Verification
code: 12345.<br />Valid for 10 minutes."}` inside its own `allOf`, beside
`$ref: baseMessageType`. The certified pair types the restated field
`typing.Any` and its worked call passes `text={"key": "value"}`. A request
validator checks the body against every `allOf` member, so `Text`'s string
rejects that object. crozier keeps the field `typing.Any`, as the pair types
it, and passes the declared string in `README.md`, `reference.md` and the
`client.py` docstrings.

The rule claims the argument line only when Fern's value is the free-form
placeholder and crozier's is the scalar example a referenced parent declares
for that property inside its own `allOf`, and the restating member gives the
property no type, reference or example of its own. A parent declaring an
object there keeps the placeholder. The cases are
`a_typeless_restatement_keeps_the_scalar_its_all_of_parent_declares` in
`src/departures/declared_values.rs` and the journey
`gap_ledger_examples::a_typeless_restatement_passes_the_scalar_its_all_of_parent_declares`.

## A multipart date-time part's declared instant (#1052)

ImmichFrame's asset upload declares `fileCreatedAt` and `fileModifiedAt`,
`format: date-time` parts with the example `2024-01-01T00:00:00.000Z`. The
certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0, through
`tools/fern-goldens/fern-references.py generate departure-evidence`) writes its
placeholder for the crozier-authored `MULTIPART_DATETIME_PARTS` document of
[`gap_ledger_departures_c2.rs`](../../../crates/crozier-e2e/tests/e2e/gap_ledger_departures_c2.rs),
`datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")`, wrapped over
three lines in a docstring; crozier passes the declared instant, in either
layout. Both values are valid date-times, so this is ruling 2's usefulness
departure, not a correction. A part whose own `pattern` or length bound rejects
its example keeps the placeholder
(`a_multipart_datetime_part_keeps_only_the_valid_instant_it_declares` in
`src/departures/declared_values.rs`).

The same calls leave out the required file part on the pair's side, which
`multipart-object-required-file-example` accounts for, and the two compose on
one call. `tests/support/worked_calls_validate.py` shows the
pair's docstring calls do not bind and crozier's do:

```text
docstring_0: raised before it sent a request: TypeError: AssetsClient.upload_asset() missing 1 required keyword-only argument: 'asset_data'
```

`crozier compare` against that tree, and against ImmichFrame's certified tree
in both enum modes, matches. The journeys are
`a_multipart_datetime_example_composes_with_the_required_file_argument` and
`a_multipart_datetime_example_is_kept_in_a_wrapped_docstring_call`.

The committed measurement for #1052 is `docs/fern-measurements/worked-examples/multipart-datetime-parts/`: the certified pair's tree in both enum modes (Fern CLI 5.216.0, fern-python-sdk 5.42.0), held whole by the `worked_examples` journey of that case and recorded in the departures ledger.

## Byte-match ledger gaps it closes at the certified pair

Closeout re-took each gap below on crozier at `e6dedc24d9` (`cargo build
--release`) against the certified-tree store's Fern tree at Fern CLI 5.216.0 /
fern-python-sdk 5.42.0, from a scratch directory outside the checkout whose
`crozier.yml` names the retained document and whose `reference.command` copies
the stored tree: `crozier compare crozier.yml --diff-dir diffs --json
report.json`. Each mode now matches, and this departure accounts for the lines
that differed ([the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)).

| gap | document | mode | exit | files compared | differing | this departure's occurrences |
| --- | --- | --- | --- | --- | --- | --- |
| `example-value:d4160960180c/declared-datetime-form-part-example` | immichFrame/ImmichFrame/ImmichFrame.Core/OpenAPIs/immich-openapi-specs.json (`d4160960180c`) | python-enums | 0 | 444 | 0 | 2 (reference.md:4376, reference.md:4377) |
| `example-value:d4160960180c/declared-datetime-form-part-example` | immichFrame/ImmichFrame/ImmichFrame.Core/OpenAPIs/immich-openapi-specs.json (`d4160960180c`) | literals | 0 | 443 | 0 | 2 (reference.md:4376, reference.md:4377) |

The same two arguments also differ in `src/fern/assets/client.py`'s
`upload_asset` docstring call (lines 125-130). That call is the region
`multipart-object-required-file-example` claims (line 124), whose rule admits a
kept declared example beside the added file as the call's one other
difference, so those lines are this departure as well.

## A sole required nullable argument

Tuturuuu's backend API (sha256 prefix `59112914`) patches a default workspace with one
property, `workspaceId`, required, `oneOf` a UUID and null, with an `examples` list. The
stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) calls
`client.update_current_user_default_workspace()` in the docstring and passes
`workspace_id=None` in `reference.md`. crozier passes the declared UUID in both, by the
ruling above. The docstring's call then opens and closes on lines of its own, which the
rule reads together with the argument.

The journey
`comparison_rules::a_sole_required_nullable_argument_passes_its_declared_example` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:59112914ae06/sole-required-nullable-example-argument`.
