# `typeless-nested-map-value`

**Kind:** `usefulness`. The certified-pair gap ledger assessed this row `crozier-more-useful`, and the planner's ruling for that ledger is that such rows become catalogued departures, crozier's output kept. The ledger row is
`output:ba135ab633f3/untyped-nested-additional-properties`.

## The shape

yeti's document (witness `ba135ab633f3…`, `yeti-platform/goyeti/api/openapi.yaml`)
declares `EntityTagResponse.tags` (likewise `IndicatorTagResponse.tags` and
`ObservableTagResponse.tags`) as
`{additionalProperties: {additionalProperties: {$ref: TagRelationship-Output}}}`,
with no `type: object` at either level. Both sides read the outer level as a
map; the certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0) types its value `typing.Any`, where crozier reads the inner level
the same way and types the nested map of `TagRelationshipOutput`.

## The command and its result

Measured with `crozier compare` of crozier's `python-enums` SDK against the pair's cached tree for the witness (the ledger's `cmp.sh <sha-prefix> python_enums` helper, which writes the `crozier.yml` below and runs `crozier compare --diff-dir`):

```yaml
generators:
  python:
    spec: ./openapi.json
    output: ./out
    package-name: fern
    project-name: default-package-name
    enum-type: python-enums
reference:
  command: cp -r <pair tree>/. "$CROZIER_REFERENCE_OUTPUT"/
```

Before the entry, in each of the three type modules:

```text
+ from .tag_relationship_output import TagRelationshipOutput
-     tags: typing.Dict[str, typing.Any]
+     tags: typing.Dict[str, typing.Dict[str, TagRelationshipOutput]]
```

With the entry those lines are reported as `typeless-nested-map-value`
(`src/fern/types/entity_tag_response.py:7` and `:12`, and the same two lines of
`indicator_tag_response.py` and `observable_tag_response.py`); the
comparison's remaining differences are other ledger rows (the typeless-`anyOf`
alias names and the documented examples): `Totals: 0 matched, 1 mismatched, 0
could not check`.

## Why crozier's is kept

The schema names the innermost value. crozier's model parses it into
`TagRelationshipOutput` instances and validates them; the pair's hands the SDK
user raw dictionaries of anything.

## The parity rule

`kept_types::typeless_nested_map_value` accepts an aligned model field line
where Fern's is crozier's with `typing.Dict[str, typing.Dict[str, <value>]]`
rewritten to `typing.Dict[str, typing.Any]`, when the parsed source document
has a property of that field name declaring a typeless map (no `type`, no
properties, no composition) whose `additionalProperties` is a typeless map
with a value schema. `kept_types::typeless_nested_map_import` accepts the
`from .<module> import <Class>` line only crozier writes, when Fern's file has
no such line and every other line of crozier's file naming the class is such a
field, which names it no longer once collapsed. Its unit test is
`typeless_nested_map_value_admits_only_the_collapsed_map_and_its_import`; the
end-to-end journey is
`gap_ledger_departures_c2::a_typeless_nested_map_keeps_its_value_type_as_a_catalogued_departure`,
which also shows the same lines unexplained once the outer map declares
`type: object`.
