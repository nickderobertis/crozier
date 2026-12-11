# A length-bounded date-time query parameter loses its UTC offset

PACER's `GET caseExport/callbacks` takes `date`, a query parameter declared
`format: date-time` with `minLength: 25` and `maxLength: 25`: the length of an
instant written with its offset, `2022-03-01T00:00:00+00:00`. Nine more of the
document's date-time query parameters carry the same bound (#1051).

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the registered golden
`tests/fixtures/registered-literals-apis-guru-openapi-directory-d8d536ea/expected`
from the vendored document beside it under `tests/fixtures/corpus-sources/`; the
tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0. Its
`src/fern/case_export_api/raw_client.py` writes

```python
"date": serialize_datetime(date) if date is not None else None,
```

and `core/datetime_utils.py`'s `serialize_datetime` spells a UTC instant with
`Z`. crozier writes `serialize_datetime(date).replace("Z", "+00:00")` on that
line and leaves the runtime file as the pair's, which the rules
`length_bounded_datetime_query_offset` and `length_bounded_datetime_query_wrapped`
in `src/departures/wire_serialization.rs` pair with Fern's entry.

## The run

One call through each tree's sync client, `case_export_api
.get_case_export_callbacks(date=datetime.datetime(2022, 3, 1,
tzinfo=datetime.timezone.utc))`, over real HTTP to a local server that prints
the query it received, under `uv run --no-project --python 3.11 --with
pydantic==<v> --with httpx==0.28.1 --with typing_extensions==4.16.0`. The
pair's golden tree, under Pydantic 1.10.26 and 2.14.1 alike:

```text
date=2022-03-01T00:00:00Z (20 characters; the parameter declares minLength 25, maxLength 25)
```

crozier's SDK for the same document, under both majors:

```text
date=2022-03-01T00:00:00+00:00 (25 characters; the parameter declares minLength 25, maxLength 25)
```

`sdk_env_length_bounded_datetime_queries_keep_their_utc_offset` in
`crates/crozier-e2e/tests/e2e/naming_acceptance.rs` (run by `just
test-sdk-env`) keeps this on the crozier-authored
[`output_length_bounded_datetime_queries.yml`](../../../crates/crozier-e2e/tests/e2e/output_length_bounded_datetime_queries.yml):
a required and an optional parameter bounded to 25 characters, and one bounded
through a `$ref`, are sent with the offset and validate against their schema;
the unbounded ones beside them keep `Z`; an instant in another zone is sent as
it always was. Against crozier before this departure (`ee91ba0f04`) the script
exits 1 under both majors, every parameter sent as `2024-01-15T09:30:00Z`.

## Scope

Only a `minLength` of 21 to 25 selects the offset: below it the `Z` spelling
already satisfies the bound, and above it neither spelling of a whole-second
instant does. Path and header parameters, body fields and the vendored runtime
are unchanged, so every other golden's `core/datetime_utils.py` still matches
the pair's byte for byte.

## Prism

The spike's full request validation of the registered goldens (Prism 5.14.2)
rejected `output:d8d536ea8dac/utc-datetime-serialized-shorter-than-minlength`
(17 calls, the `pacer_api` operations' optional bounded date-time queries) and
`output:d8d536ea8dac/utc-datetime-serialized-shorter-than-minlength-required`
(3 calls, `get_primary_documents_for_docket_entries`' required ones), each a
`minLength` violation: the record's example is `2012-12-20T12:54:24Z`, 20
characters against a declared `minLength` of 25. Closeout re-took it on
crozier at `e6dedc24d9` (`cargo build --release`) with the committed sweep,
`tools/request-validation/sweep.py --goldens all --modes registered
--mock-security stripped` (Prism 5.14.2; [the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)):
all 158 documented calls of
`registered-literals-apis-guru-openapi-directory-d8d536ea` are accepted in
python-enums and in literals (316 calls, none rejected), so both gaps read
`finished_rejected` 0.

The committed measurement for #1051 is `docs/fern-measurements/worked-examples/length-bounded-datetime-queries/`: the certified pair's tree in both enum modes (Fern CLI 5.216.0, fern-python-sdk 5.42.0), held whole by the `worked_examples` journey of that case and recorded in the departures ledger.
