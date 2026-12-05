# `colliding-component-own-class`

**Kind:** `fern-defect`. Issue
[#944](https://github.com/nickderobertis/crozier/issues/944); manager rulings
`a1` and `a3`.

## The document

[`docs/fern-measurements/naming-acceptance/normalized-component-identity/openapi.yml`](../../fern-measurements/naming-acceptance/normalized-component-identity/openapi.yml)
declares two components whose names spell one class, `kiln/glaze-coat`
(`left: string`, required) and `kiln-glaze/coat` (`right: integer`, required),
and one inline request body naming both: `left: $ref kiln/glaze-coat`,
`right: $ref kiln-glaze/coat`.

## What the certified pair writes

`fern-expected/` beside that document is Fern CLI 5.216.0 with
`fernapi/fern-python-sdk` 5.42.0 (`just fern-references measurements
naming-acceptance/normalized-component-identity`; `fern check` and
`fern generate` both exit 0). It holds one class for both components, the last
declaration's:

```text
$ grep -h '^class\|^    [a-z]*:' src/fern/types/kiln_glaze_coat.py
class KilnGlazeCoat(UniversalBaseModel):
    right: int
$ grep -n 'left' src/fern/client.py | head -1
112:        left: typing.Optional[KilnGlazeCoat] = OMIT,
```

So `create_records(left=...)` takes the `right`-holding model: a caller cannot
build the `left` object the document declares. Run over Fern's tree with
Pydantic 1.10.26 and 2.14.1 (`uv run --no-project --python 3.11 --with
pydantic==<v> --with httpx==0.28.1 --with typing_extensions==4.16.0`):

```text
$ python -c "from fern import KilnGlazeCoat; KilnGlazeCoat(left='matte')"
pydantic ... ValidationError: 1 validation error for KilnGlazeCoat   (both versions)
```

and a server answering with
`{"left": "matte"}` where `kiln/glaze-coat` is the declared response fails
`KilnGlazeCoat`'s validation (its required `right` is missing). That is a
runtime failure under the defect rule.

## What crozier writes

```text
$ crozier generate --spec docs/fern-measurements/naming-acceptance/normalized-component-identity/openapi.yml \
    --output /tmp/n944 --package-name fern --project-name default_package_name
$ diff fern-expected/src/fern/client.py /tmp/n944/src/fern/client.py | grep '^[<>]'
> from .types.kiln_glaze_coat2 import KilnGlazeCoat2
<         left: typing.Optional[KilnGlazeCoat] = OMIT,
>         left: typing.Optional[KilnGlazeCoat2] = OMIT,
<         left : typing.Optional[KilnGlazeCoat]
>         left : typing.Optional[KilnGlazeCoat2]
$ grep -h '^class\|^    [a-z]*:' /tmp/n944/src/fern/types/kiln_glaze_coat.py /tmp/n944/src/fern/types/kiln_glaze_coat2.py
class KilnGlazeCoat(UniversalBaseModel):
    right: int
class KilnGlazeCoat2(UniversalBaseModel):
    left: str
```

`kiln-glaze/coat`, the last declaration, keeps Fern's `KilnGlazeCoat` and its
module byte for byte; `kiln/glaze-coat` is `KilnGlazeCoat2`, the shared class
followed by the first ordinal from 2 no other component's class spells, which
depends only on the document. The rule (`src/departures.rs`,
`colliding_component_own_class`) reads the renamed classes from the source
document's load (`src/openapi.rs::normalize_colliding_component_classes`
records each one's shared class) and accepts exactly: a line that is Fern's
once each renamed class is read as the class Fern merged it into (an import
list repeating the name keeps it once), a line only crozier writes naming a
renamed class or its module, and the renamed class's own module under
`types/`. Every other difference in those files remains a difference.

Two components that are one shape lose nothing to Fern's merge and stay one
class: identical schemas, and a component that is nothing but a `$ref` to its
twin (n8n's `Tag: {$ref: tag}`, witnesses `1cb78474` and `60cc3990`). The
measurement
[`referenced-colliding-components`](../../fern-measurements/naming-acceptance/referenced-colliding-components/openapi.yml)
holds both orders, `Shelf` after `shelf` and `Crate` ahead of `crate`: Fern
writes one model per pair in `types/shelf.py` and `types/crate.py`, the
referenced component's fields, and crozier writes the same tree, coining no
`Shelf2` or `Crate2`.

`crates/crozier-e2e/tests/e2e/naming_acceptance.rs` holds the tree whole in
both enum modes with the departure applied, generates the two sibling
measurements (both colliding components as responses, and the one-component
control), and its SDK-environment journey sends each request and parses each
response through the generated client.

## A union variant its sibling enum property names

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) merges a second
kind of collision the same way. CrowdStrike's AI Guard document (gap ledger
witnesses `3595273f2043…` and `f18aa5103925…`) declares `rule-redaction-config`
as an object with a six-value `redaction_type` enum beside a `oneOf` of five
inline members, the last fixing `redaction_type: {const: fpe}`. That variant
and the property's enum both spell `RuleRedactionConfigRedactionType`, and the
pair's `types/rule_redaction_config_redaction_type.py` holds the enum
(`class RuleRedactionConfigRedactionType(enum.StrEnum)`, in literals mode
`typing.Union[typing.Literal["mask", …, "fpe"], typing.Any]`). Its
`RuleRedactionConfig` union names that module as its fifth member, so a body
with `redaction_type: fpe` and `fpe_alphabet` parses as a bare string member
it is not, and the `fpe` variant's model exists nowhere: the union's declared
member is lost, a defect under the defect rule. crozier writes the variant's
model in the module, every other line of both trees equal.

The rule's region arm (`colliding_variant_own_class`) accepts that module whole
when the source document declares such a component (a union with a sibling
property of two or more enum values whose `{Component}{Property}` class the
module is named for), Fern's file declares the enum (or the literals alias) and
crozier's the model. The unit test
`colliding_variant_own_class_holds_only_where_a_sibling_enum_spells_the_variant`
holds both modes and rejects another module, a one-value property and an
unchanged enum; `a_variant_named_as_its_sibling_enum_property_is_the_colliding_class_departure`
in `crates/crozier-e2e/tests/e2e/gap_ledger_unions.rs` drives the real
`crozier compare` over a reference holding the enum, matched, and over one
differing in the union module, mismatched.
