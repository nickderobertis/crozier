# `colliding-enum-member-names`

**Kind:** `fern-defect`. Measured by the certified-pair gap ledger
(`golden-runtime-failures.tsv`, `output:754c42c97b30/enum-member-collision-created-at`).

## The document

The registered golden `npq-registration`
([`tests/fixtures/corpus-sources/npq-registration/openapi.yaml`](../../../tests/fixtures/corpus-sources/npq-registration/openapi.yaml))
declares `SortingOptions` and `DeliveryPartnersSortingOptions`, string enums
whose values include `created_at` and `-created_at` (and `updated_at` and
`-updated_at`). Both values of each pair derive the Python member name
`CREATED_AT`.

## What the certified pair writes

The golden's `expected/` tree is Fern CLI 5.216.0 with
`fernapi/fern-python-sdk` 5.42.0. It declares the name once per value:

```text
$ grep -n 'CREATED_AT = ' tests/fixtures/npq-registration/expected/src/fern/types/sorting_options.py
15:    CREATED_AT = "created_at"
16:    CREATED_AT = "-created_at"
```

Python's `Enum` refuses a class naming one member twice, so the package's own
types cannot be imported. Run against a copy of that tree with Pydantic 2.14.4
and httpx installed:

```text
$ cd pair/src && python -c "from fern.types import SortingOptions; print(list(SortingOptions))"
TypeError: 'CREATED_AT' already defined as 'created_at'
```

## What crozier writes

Each later member of a taken name is the name followed by the first of `_1`,
`_2`, … no earlier member holds, and `visit` takes a callback of its own for
it; every other member and line is Fern's:

```text
$ crozier generate python --spec tests/fixtures/corpus-sources/npq-registration/openapi.yaml \
    --output crozier --package-name fern --no-config
$ cd crozier/src && python -c "from fern.types import SortingOptions; print(list(SortingOptions))"
[<SortingOptions.CREATED_AT: 'created_at'>, <SortingOptions.CREATED_AT_1: '-created_at'>, <SortingOptions.UPDATED_AT: 'updated_at'>, <SortingOptions.UPDATED_AT_1: '-updated_at'>]
```

## The rule

`enum_members::colliding_enum_member_names` is a region rule over an enum's
module: from its first member to the end of the file. It applies only where
Fern's members repeat a name, crozier's members carry the same values in the
same order with exactly the suffixes above, every line between the members is
the same on both sides, and crozier's `visit` branches on each member in order
through one callback per member, each one its signature declares. Its unit
tests refuse a changed value, a suffix other than the first free one, a repeat
sharing Fern's callback, and an enum with no repeated name. The crozier-e2e
journey `gap_ledger_runtime::sdk_env_colliding_enum_members_import_and_round_trip`
imports and round-trips the generated enum.
