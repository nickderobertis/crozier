# `cyclic-alias-forward-ref`

**Kind:** `fern-defect`. Measured by the certified-pair gap ledger
(`golden-runtime-failures.tsv`,
`output:c44f6890e394/circular-import-profit-and-loss-records` and
`output:895f35189bd7/circular-import-map-typing-result`).

## The documents

The registered golden `apideck.com-accounting`
([`tests/fixtures/corpus-sources/apideck.com-accounting/openapi.json`](../../../tests/fixtures/corpus-sources/apideck.com-accounting/openapi.json))
declares `ProfitAndLossRecords`, a nullable array of `ProfitAndLossRecordsItem`,
a discriminated union one of whose variants (`Section`) holds a `records`
field of `ProfitAndLossRecords`. The registered golden
`registered-literals-touk-nussknacker-895f3518`
([`tests/fixtures/corpus-sources/registered-literals-touk-nussknacker-895f3518/openapi.yaml`](../../../tests/fixtures/corpus-sources/registered-literals-touk-nussknacker-895f3518/openapi.yaml))
declares `MapTypingResult`, a map of `TypingResult`, the union whose `Dict`
variant names it. Four other registered goldens hold the same shape:
ere-ps-app's `XhtmlNodeList`, hasura-metadata's `RemoteFields`, komga's
`SearchOperatorIsFalse`/`IsTrue`/`IsNull`/`IsNotNull` and mockserver's
`SchemaArray`.

## What the certified pair writes

The goldens' trees are Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0.
The alias's module imports the model's at its top
(`ProfitAndLossRecords = typing.Optional[typing.List[ProfitAndLossRecordsItem]]`),
and the model's module imports the alias at its bottom and passes it by name:

```text
$ grep -n 'ProfitAndLossRecords\b' tests/fixtures/apideck.com-accounting/expected/src/fern/types/profit_and_loss_records_item.py
49:from .profit_and_loss_records import ProfitAndLossRecords
53:    ProfitAndLossRecords=ProfitAndLossRecords,
$ grep -n 'MapTypingResult' tests/fixtures/registered-literals-touk-nussknacker-895f3518/expected/src/fern/types/dict.py
29:from .map_typing_result import MapTypingResult
42:    MapTypingResult=MapTypingResult,
```

Imported first, the alias's module starts, imports the model's module, whose
bottom import asks the still half-initialised alias module for the alias. Run
against copies of those trees with Pydantic 2.14.4 and httpx installed:

```text
$ cd apideck/src && python -c "from fern.types import ProfitAndLossRecords"
ImportError: Failed to import ProfitAndLossRecords from .profit_and_loss_records: cannot import name 'ProfitAndLossRecords' from partially initialized module 'fern.types.profit_and_loss_records' (most likely due to a circular import)
$ cd nussknacker/src && python -c "from fern.types import MapTypingResult"
ImportError: Failed to import MapTypingResult from .map_typing_result: cannot import name 'MapTypingResult' from partially initialized module 'fern.types.map_typing_result' (most likely due to a circular import)
```

## What crozier writes

That one bottom import is left out, and the keyword passes the alias's own
definition, as its module writes it; every other import and keyword is Fern's:

```text
$ crozier generate python --spec tests/fixtures/corpus-sources/apideck.com-accounting/openapi.json \
    --output apideck --package-name fern --no-config
$ grep -n 'ProfitAndLossRecords=' apideck/src/fern/types/profit_and_loss_records_item.py
51:    ProfitAndLossRecords=typing.Optional[typing.List[ProfitAndLossRecordsItem]],
$ cd apideck/src && python -c "from fern.types import ProfitAndLossRecords; print('ok')"
ok
$ crozier generate python --spec tests/fixtures/corpus-sources/registered-literals-touk-nussknacker-895f3518/openapi.yaml \
    --output nussknacker --package-name fern --enum-type literals --no-config
$ grep -n 'MapTypingResult=' nussknacker/src/fern/types/dict.py
41:    MapTypingResult=typing.Dict[str, TypingResult],
$ cd nussknacker/src && python -c "from fern.types import MapTypingResult; print('ok')"
ok
```

Every name `fern.types` exports in both of crozier's trees imports in a fresh
interpreter.

## The rule

`cyclic_aliases::cyclic_alias_forward_ref` is a region rule over a module's
trailer, from the first line the two sides differ at to the end of the file. It
applies only where both trailers hold nothing but `from .module import Name`
statements and `update_forward_refs(…)` calls, and crozier's is Fern's with
each dropped import's name passed as the single-line definition Fern's own
module for that name writes (`MapTypingResult = typing.Dict[str,
TypingResult]`). Blank lines are not compared. Its unit tests refuse a value
that is not the alias's definition, another import dropped, the import dropped
with the keyword still passing the name, a multi-line definition, a change
outside the trailer, and a trailer with nothing inlined. The crozier-e2e
journey `gap_ledger_runtime::sdk_env_a_cyclic_alias_imports_first_and_validates`
generates a model with a list and a map alias of itself, imports each alias
first in a fresh interpreter, and validates a nested payload.
