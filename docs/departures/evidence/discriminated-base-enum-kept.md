# `discriminated-base-enum-kept`

**Kind:** `usefulness`. A union variant's `allOf` base declaring the union's
discriminant as an enum of two or more values, which another member of the
variant restates: Fern drops the field from the base model, crozier keeps it as
the base declares it.

## The input

The Blue Alliance's API document (gap ledger witness `1652077a3edb…`, certified
pair Fern CLI 5.216.0 / fern-python-sdk 5.42.0). `InsightV2_Base` requires
`category`, `{type: string, enum: [leaderboard, streak, timeseries,
game_stats, clubs]}`, described `Insight category. Discriminates the shape of
`data`.` Each of `InsightV2_Clubs`, `_Streak`, `_Timeseries`, `_GameStats` and
`_Leaderboard` is `allOf: [$ref InsightV2_Base, $ref InsightV2_*_Extras]`, the
Extras restating `category: {const: clubs}` (and so on), and the `InsightV2`
union discriminates on `category` mapping each value to its variant.
`Media_Base.type` (a required many-value enum restated as a `const` by each
`Media_*` variant) is the same shape.

## Fern's output and crozier's

```text
fern     types/insight_v2base.py   class InsightV2Base: name, display_name, year, district_abbreviation
crozier  types/insight_v2base.py   … plus  category: InsightV2BaseCategory = pydantic.Field()
crozier  types/insight_v2base_category.py   class InsightV2BaseCategory(enum.StrEnum)  (only in crozier)
```

The variant models are identical on both sides
(`class InsightV2Clubs(InsightV2Base, InsightV2ClubsExtras)`), and so is the
`InsightV2` union. Validating each tree's own `InsightV2Base`
(`model_validate`, pydantic 2.14.4):

```text
fern     category clubs accepted; category = 'clubs'      (untyped extra)
fern     category bogus accepted; category = 'bogus'
fern     no category accepted; category = None
crozier  category clubs accepted; category = <InsightV2BaseCategory.CLUBS: 'clubs'>
crozier  category bogus rejected: ValidationError
crozier  no category rejected: ValidationError
```

The base is a component the document declares, requiring the property; Fern's
model accepts a body missing it or holding a value outside the enum, crozier's
types and validates what the specification declares. The usefulness ruling
(manager, gap ledger row `discriminated-base-enum-kept`) keeps crozier's.

Where the base's declaration says nothing the tag does not (a bare string, or a
one-value enum), crozier drops it as Fern does (`propagate_strips_to_bases` in
`src/ir.rs`); a many-value enum no variant restates is kept by both (Microcks'
`AbstractExchange.type`).

## The parity rule

`src/departures/allof_parents.rs` reads such bases from the parsed source and
accepts, in the base's module, the enum's import and the field's block (its
declaration, docstring and closing blank line); the enum's module crozier alone
writes; and lines of a package `__init__.py` naming the enum class or module.
`a_kept_base_discriminant_admits_its_field_import_enum_and_exports_only` holds
it, and rejects another module and a one-value base enum.
