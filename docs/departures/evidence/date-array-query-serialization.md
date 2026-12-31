# A date array in the query is serialized as if it were one date

`query-param` of speakeasy-sdks/blah's `openapi.json` takes `dates`, an array of
`format: date` strings, and `datetimes`, an array of `format: date-time` strings (ledger row
`output:23addb229c4a/query-date-array-one-or-many-scalar-serializer`).

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the registered golden
`tests/fixtures/speakeasy-blah/expected` from the vendored document under
`tests/fixtures/corpus-sources/`. Its methods take one value or many:

```python
dates: typing.Optional[typing.Union[dt.date, typing.Sequence[dt.date]]] = None,
```

and its `src/fern/query_param/raw_client.py` applies the one item's serializer to
whichever it was given:

```python
"dates": str(dates) if dates is not None else None,
"datetimes": serialize_datetime(datetimes) if datetimes is not None else None,
```

`serialize_datetime` reads `tzinfo` off its argument, which a list does not have.
crozier passes the argument as it is, and the runtime's `encode_query` writes one
entry per item.

## The run

One call through each tree's own client over an `httpx.MockTransport` that prints
the query it received, under Python 3.11 with httpx 0.28.1 and Pydantic 2:

```python
client.query_param.<method>(dates=[date(1994, 2, 13), date(1994, 2, 14)])
client.query_param.<method>(datetimes=[datetime(1994, 2, 13, 14, 15, 16, tzinfo=utc), ...])
```

Fern's SDK:

```text
dates=[datetime.date(1994, 2, 13), datetime.date(1994, 2, 14)]
AttributeError: 'list' object has no attribute 'tzinfo'
```

crozier's SDK for the same document:

```text
dates=1994-02-13&dates=1994-02-14
datetimes=1994-02-13T14:15:16Z&datetimes=1994-02-14T14:15:16Z
```

One value alone is sent alike by both. No reading of the document makes the first
a list of dates, nor the second a request at all.

## Scope

Only an array of `format: date` or `format: date-time` items sent one entry per
item. An array declaring `explode: false` is joined into one value by both sides,
and a scalar date keeps its serializer.
