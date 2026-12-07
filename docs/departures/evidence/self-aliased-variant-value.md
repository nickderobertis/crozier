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
