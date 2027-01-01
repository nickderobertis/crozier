# Self-aliased variant value

Komga's registered document (`tests/fixtures/corpus-sources/komga/openapi.json`)
declares `SearchOperatorBoolean`, a `oneOf` of `SearchOperatorIsTrue` and
`SearchOperatorIsFalse` discriminated by `operator`, whose mapping names those
two components. Each is nothing but an alias of the union itself:

```json
"SearchOperatorIsTrue": {"allOf": [{"$ref": "#/components/schemas/SearchOperatorBoolean"}]}
```

`SearchOperatorDate` declares `isNull` and `isNotNull` the same way beside four
members with properties of their own.

The certified pair (Fern CLI 5.216.0, fern-python-sdk 5.42.0) wrote the
committed golden `tests/fixtures/komga/expected`. Its
`src/fern/types/search_operator_boolean.py` wraps each value around the alias:

```python
class SearchOperatorBoolean_IsTrue(UniversalBaseModel):
    value: "SearchOperatorIsTrue"
    operator: typing.Literal["isTrue"] = "isTrue"
```

and closes with the imports of both aliases and an `update_forward_refs` call
per wrapper. `SearchOperatorIsTrue = SearchOperatorBoolean`, so `value` is a
required `SearchOperatorBoolean`, whose every variant again requires a `value`.

## The failure

This script validates the payloads the document declares for the two variants
against a tree's `SearchOperatorBoolean`:

```python
import sys

sys.path.insert(0, sys.argv[1])
import pydantic
from fern.types.search_operator_boolean import SearchOperatorBoolean

adapter = pydantic.TypeAdapter(SearchOperatorBoolean)
for payload in ({"operator": "isTrue"}, {"operator": "isFalse"}):
    try:
        value = adapter.validate_python(payload)
        print("parsed", payload, "->", type(value).__name__, adapter.dump_python(value, by_alias=True))
    except Exception as error:
        print("failed", payload, "->", type(error).__name__, " | ".join(str(error).splitlines()[0:2]))
```

Over a copy of the golden's `src` (Pydantic 2.13.5), both fail:

```text
failed {'operator': 'isTrue'} -> ValidationError 1 validation error for tagged-union[SearchOperatorBoolean_IsFalse,SearchOperatorBoolean_IsTrue] | isTrue.value
failed {'operator': 'isFalse'} -> ValidationError 1 validation error for tagged-union[SearchOperatorBoolean_IsFalse,SearchOperatorBoolean_IsTrue] | isFalse.value
```

Over the `src` of `crozier generate --spec tests/fixtures/corpus-sources/komga/openapi.json
--package-name fern`, whose wrappers carry the tag alone, both parse and dump
back unchanged:

```text
parsed {'operator': 'isTrue'} -> SearchOperatorBoolean_IsTrue {'operator': 'isTrue'}
parsed {'operator': 'isFalse'} -> SearchOperatorBoolean_IsFalse {'operator': 'isFalse'}
```

`komga_matches_fern_output` holds both modules to the golden through this
departure; its lines are pinned in `tests/fixtures/departures-ledger.tsv`.

## The inheritance spelling

A base whose `discriminator` alone makes it the union of the subtypes its
mapping names reaches the same defect. OmniTrust's connector document
(`OmniTrustILM/go-sdk`, `connector/spec/authority-v2.json`, spec-pool document
`144ccbe10cca`) declares `MappedField` with properties and a `fieldType`
discriminator mapping `keyUsage` to `KeyUsageMappedField` and
`extendedKeyUsage` to `ExtendedKeyUsageMappedField`, each
`{"allOf": [{"$ref": "#/components/schemas/MappedField"}], "required":
["fieldType"]}`. The certified pair's `MappedField_KeyUsage(Base)` holds
`value: "KeyUsageMappedField"` beside the tag, and the module closes with the
aliases' imports and an `update_forward_refs` call per such wrapper.
This is the measured gap
`output:144ccbe10cca/discriminated-variant-allof-of-parent-wrapped-as-value`. The
document is registered as corpus row 7312 `omnitrust-authority-v2`, whose ledger
rows pin the departure in both enum modes.

The script above, with `MappedField` for `SearchOperatorBoolean` and the
payloads `{"fieldType": "keyUsage"}` and `{"fieldType": "extendedKeyUsage",
"order": 1}`, over a copy of the certified tree's `src` (Pydantic 2.13.5):

```text
failed {'fieldType': 'keyUsage'} -> ValidationError 1 validation error for tagged-union[MappedField_Rdn,MappedField_San,MappedField_Extension,MappedField_KeyUsage,MappedField_ExtendedKeyUsage] | keyUsage.value
failed {'fieldType': 'extendedKeyUsage', 'order': 1} -> ValidationError 1 validation error for tagged-union[MappedField_Rdn,MappedField_San,MappedField_Extension,MappedField_KeyUsage,MappedField_ExtendedKeyUsage] | extendedKeyUsage.value
```

and over crozier's, whose wrappers extend `Base` with the tag alone:

```text
parsed {'fieldType': 'keyUsage'} -> MappedField_KeyUsage {'fieldType': 'keyUsage'}
parsed {'fieldType': 'extendedKeyUsage', 'order': 1} -> MappedField_ExtendedKeyUsage {'order': 1, 'fieldType': 'extendedKeyUsage'}
```

`spec_pool_union_nullable::a_subtype_adding_nothing_keeps_the_tag_only_wrapper`
holds the corrected wrapper on an authored document of this shape. Fern orders
the aliases' imports and the wrappers' calls by name or by mapping order
depending on the enum mode, so the rule accepts either order, and only where
the whole module then equals Fern's.

## A described subtype

A subtype that adds a description and `type: object` to that alias adds no
property either. Liferay's fragment administration document
(`liferay/liferay-portal`,
`modules/apps/headless/headless-admin-fragment/headless-admin-fragment-impl/rest-openapi.yaml`,
spec-pool document `3e1fa612fe81`) maps `BasicFragment` to `{"allOf": [{"$ref":
"#/components/schemas/Fragment"}], "description": …, "type": "object"}`, and the
certified pair's `Fragment_BasicFragment(Base)` again holds `value:
"BasicFragment"` beside the tag. This is the measured gap
`output:3e1fa612fe81/inheritance-union-self-aliased-variant`.

The script above, with `Fragment` for `SearchOperatorBoolean`, the dump leaving
out unset fields and the payloads `{"name": "Banner", "type": "BasicFragment"}`
and `{"name": "Banner", "type": "FormFragment"}`, over the certified tree's `src`
(Pydantic 2.13.5):

```text
failed {'name': 'Banner', 'type': 'BasicFragment'} -> ValidationError 1 validation error for tagged-union[Fragment_BasicFragment,Fragment_FormFragment] | BasicFragment.value
parsed {'name': 'Banner', 'type': 'FormFragment'} -> Fragment_FormFragment {'name': 'Banner', 'type': 'FormFragment'}
```

and over crozier's:

```text
parsed {'name': 'Banner', 'type': 'BasicFragment'} -> Fragment_BasicFragment {'name': 'Banner', 'type': 'BasicFragment'}
parsed {'name': 'Banner', 'type': 'FormFragment'} -> Fragment_FormFragment {'name': 'Banner', 'type': 'FormFragment'}
```

`spec_pool_unions_inheritance::sdk_env_a_self_aliased_variant_parses_its_declared_payload`
runs the first payload through crozier's wrapper on an authored document of this
shape.

## Forward references on one line

The pair closes the module with `update_forward_refs` calls, which `ruff` leaves on one
line where the names are short: `BaseChildReference_Material` (sha256 prefix `50e242e0`)
and the `Fragment` wrappers of `3e1fa612`. The defect is the same. Over the stored tree
(the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0),
`BaseChildReference_Material.model_validate({"commodityType": "Material"})` raises a
ValidationError on the missing `value`; over crozier's it parses (pydantic 2.14). The
rule writes each call as its width lays it out.

The journey
`comparison_rules::a_self_aliased_variants_forward_references_are_explained_on_one_line`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:50e242e09620/self-aliased-variant-forward-refs-one-line` and
`output:3e1fa612fe81/self-aliased-variant-forward-refs-one-line`.
