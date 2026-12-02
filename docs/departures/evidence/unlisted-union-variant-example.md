# `unlisted-union-variant-example`

**Kind:** `fern-defect`. Found in the worked examples of the
ingef-conquery golden (`entity_preview.resolve_entities`).

## The document

ingef-conquery's `POST /datasets/{dataset}/entity-preview/resolve` body is an
array of `FilterValue`, a discriminated `oneOf` on `type`:

```yaml
discriminator:
  propertyName: type
  mapping:
    INTEGER_RANGE: '#/components/schemas/FilterValueIntegerRange'
    REAL_RANGE: '#/components/schemas/FilterValueNumberRange'
    MONEY_RANGE: '#/components/schemas/FilterValueNumberRange'
    DECIMAL_RANGE: '#/components/schemas/FilterValueNumberRange'
    INTEGER: '#/components/schemas/FilterValueInteger'
    # STRING, SELECT, BIG_MULTI_SELECT, MULTI_SELECT ...
oneOf:
  - $ref: '#/components/schemas/FilterValueNumberRange'   # four times
  - $ref: '#/components/schemas/FilterValueInteger'
  # ...String, SingleSelect, MultiSelect, BigMultiSelect, once each
```

The mapping's first target, `FilterValueIntegerRange`, is never listed, and
`FilterValueNumberRange`, whose `type` enum also admits `INTEGER_RANGE`, is
listed four times. No arm requires anything beyond `type`.

## What the certified pair writes

`reference.md` constructs the first mapped variant:

```python
from fern import FernApi, FilterValue_IntegerRange
...
    request=[
        FilterValue_IntegerRange()
    ],
```

which sends `[{"type": "INTEGER_RANGE"}]`. Validating that item against the
`oneOf` (the discriminator removed, as JSON Schema reads it; jsonschema
Draft 4):

```text
{'type': 'INTEGER_RANGE'} is valid under each of
  {'$ref': '#/components/schemas/FilterValueNumberRange'}, ...
```

A `oneOf` must match exactly one arm, so the documented item is rejected.
Every variant whose target the `oneOf` lists other than once fails the same
way: four identical arms, or (for a target it omits and no listed arm admits
the tag) none.

## What crozier writes

The first variant whose target the `oneOf` lists exactly once:

```python
from fern import FernApi, FilterValue_Integer
...
    request=[
        FilterValue_Integer()
    ],
```

`{"type": "INTEGER"}` validates against `FilterValueInteger` alone (no other
arm's `type` enum admits `INTEGER`), so the `oneOf` accepts it. Where the
first mapped variant's target is listed exactly once, or the union has no
explicit mapping, crozier keeps the first variant, as the pair does. This
agrees with the body-demand rule that reads no required arms from a
discriminated union or a `oneOf` repeating a required arm: the example's
variant choice is the only place the repeat is resolved.

## The rule

`src/departures/unlisted_variant.rs` claims an aligned pair of worked-example
lines that differ only in naming such a variant on Fern's side
(`FilterValue_IntegerRange`, as a whole identifier) and a once-listed variant
of the same union on crozier's: the constructor line and the import line.
