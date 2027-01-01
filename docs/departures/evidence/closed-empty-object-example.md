# `closed-empty-object-example`

**Kind:** `fern-defect`. Fern's usage example passes a required argument whose
schema admits only `{}` the value `{"key": "value"}`, which that schema rejects.

## The input

The hand-written fixture
[`closed-empty-inline-objects`](../../fern-measurements/superseded-fixtures/closed-empty-inline-objects/openapi.yml),
a crozier-authored document whose `scheduleFiring` request body requires
`profile`, declared `{type: object, additionalProperties: false}` with no
`properties` and no `example`.

## Fern's output

Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3 (the certified pair), in
the workspace [`../../openapi-surface/probes/AGENTS.md`](../../openapi-surface/probes/AGENTS.md#re-running-one)
prescribes, generates the tree committed, comment-stripped, as the fixture's
[`fern-expected/`](../../fern-measurements/superseded-fixtures/closed-empty-inline-objects/fern-expected/).
It types `profile` `typing.Dict[str, typing.Any]` and examples it as the
free-form placeholder:

- `README.md` lines 45–47 and 68–70 (the sync and async snippets) and
  `reference.md` lines 24–26 write `profile={` / `"key": "value"` / `},`;
- `src/fern/firings/client.py` lines 65 and 167 (the sync and async method
  docstrings) write `profile={"key": "value"},`.

An explicit `example: {}` on the property did not change it at the previous
certified pair (Fern wrote the same placeholder); that variant is not
re-measured at this one.

## Why it is a defect

The value is invalid for its own schema:

```text
$ uv run --no-project --with jsonschema python -c '
import jsonschema
s = {"type": "object", "additionalProperties": False}
for v in ({"key": "value"}, {}):
    try: jsonschema.validate(v, s); print(v, "valid")
    except jsonschema.ValidationError as e: print(v, "INVALID:", e.message)'
{'key': 'value'} INVALID: Additional properties are not allowed ('key' was unexpected)
{} valid
```

A snippet that sends it sends a body the API's own description forbids. An
example value invalid for its own schema is a defect under the defect rule. An
*open* object's `{"key": "value"}` is valid for its schema, so it stays Fern
behaviour and keeps matching.

## crozier's output

`crozier generate python --spec openapi.yml --package-name fern --project-name
default_package_name` writes the same tree but for those lines, where it passes
`profile={},` on one line. `crozier compare` over the two reports the README's
and `reference.md`'s three-line placeholders, and each docstring line, as this
departure and matches; the
`compare_reports_the_closed_empty_object_departure_and_fails_on_any_other_difference`
journey in `crates/crozier-e2e/tests/e2e/compare.rs` drives exactly that, and the fixture's
`closed-empty-object-example` rows in `tests/fixtures/departures-ledger.tsv` are
those lines.

The same departure applies to a registered real specification: cradl's
`post_models` requires `field_config`, a property closed with
`additionalProperties: false` that declares no `properties` and whose one
`patternProperties` pattern holds only objects (a `oneOf` of two object
schemas). Its golden examples it `{"key": "value"}` in `reference.md` (line
3542) and in `client.py`'s two docstrings (lines 2113 and 5839), and validating against the document's own schema
fails the same way:

```text
$ uv run --no-project --with jsonschema python - <<'PY'
import json, jsonschema
d = json.load(open("tests/fixtures/corpus-sources/cradl/openapi.json"))
fc = d["components"]["schemas"]["PostModels"]["properties"]["fieldConfig"]
for v in ({"key": "value"}, {}):
    try: jsonschema.validate(v, fc, resolver=jsonschema.RefResolver.from_schema(d)); print(v, "valid")
    except jsonschema.ValidationError as e: print(v, "INVALID:", e.message)
PY
{'key': 'value'} INVALID: 'value' is not valid under any of the given schemas
{} valid
```

Its `closed-empty-object-example` ledger rows are those three lines. A closed
object whose patterns might hold a string could admit Fern's placeholder, so
crozier keeps it there.

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.

## Whole bodies, optional arguments and referenced schemas

A full request-validation run of the registered goldens against a Prism
5.14.2 mock (2026-12-01, the pair Fern CLI 5.216.0 / fern-python-sdk 5.42.0
writing the same calls) rejected the placeholder in four more places, each
`additionalProperties: found 'key'`:

- loonfs's `maintenance.store.probe` and standrig's `post_api_checkpoints`
  pass it as the whole `request` body, whose schema is `{type: object,
  additionalProperties: false}`;
- ecommerce-ai-skills-runtime's `execute_one_queued_daily_ops_occurrence`
  passes it as an *optional* whole body, `EmptyRequest`;
- Konfig's `lobby_v2.create_private_lobby` passes it as `initial_config`,
  a `$ref` to `LobbyInitialConfig`, closed with no properties.

crozier writes `{}` there too: the rule reads the schema through its `$ref`
and for a whole or optional body, and the comparison recognises each
correction with the same rule. `a_closed_empty_object_is_passed_empty_whole_optional_or_by_reference`
in `crates/crozier-e2e/tests/e2e/gap_ledger_examples.rs` drives all three
shapes beside an open object, whose placeholder stays.

## The rule reads the call's own schema

OxiBelt's admin API (sha256 prefix `5455d435`) has six operations whose body is a closed
empty object, worked with equal lines in `reference.md`. `{"key": "value"}` fails each
(`Additional properties are not allowed ('key' was unexpected)`) and `{}` passes. The
earlier rule paired Fern's first placeholder with crozier's first `{}` it had not
repaired, and stopped on an overlap. In another document (`14d0c552`), which declares no
closed empty body at all, it accepted a placeholder over an open object, which is no
defect.

The rule now finds the call that holds the line, looks its argument up in the source
document, and accepts `{}` only where that schema is closed and empty. The calls are
paired in their order in the file.

The journey `comparison_rules::equal_looking_closed_empty_bodies_are_each_explained`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:14d0c552a89b/closed-empty-object-example-rule-imprecise` and
`output:5455d435d750/closed-empty-object-example-repeated-neighbours`.
