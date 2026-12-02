# `const-member-over-unparseable-datetime`

**Kind:** `fern-defect`. Measured by the certified-pair gap ledger
(`example-value:8a643aa01fe3/datetime-or-const-union-reference-example`).

## The document

The cached witness `8a643aa01fe3…` is an OpenAPI 3.1 document. Its body
`Invalid` (on `POST /cache/{payloadID}/invalidate`) requires `invalidAfter`.
That property is a union of a date-time string and a constant:

```json
{"anyOf": [{"format": "date-time", "type": "string"}, {"const": "now"}]}
```

## What the certified pair writes

The pair is Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0. Its
`reference.md` passes the constant through the date-time alternative's
constructor:

```python
import datetime
...
    invalid_after=datetime.datetime.fromisoformat("now"),
```

That call raises before the request is ever built. Python 3.14.7 gives:

```text
>>> datetime.datetime.fromisoformat('now')
ValueError: Invalid isoformat string: 'now'
```

The pair's own `src/fern/payloads/client.py` docstrings (lines 173 and 368)
write `invalid_after=InvalidInvalidAfterOne.NOW`. That is the constant's
member, so the pair's own documents disagree with each other.

## What crozier writes

crozier writes the constant in every writer. In python-enums mode that is
`invalid_after=InvalidInvalidAfterOne.NOW`, with
`from fern.payloads import InvalidInvalidAfterOne` and no `datetime` import.
In literals mode it is `invalid_after="now"`. Both are the `const: now`
alternative, which the schema accepts, and the call binds.

## The parity rule

`src/departures/datetime_const.rs` claims a run of differing lines only when
all three of these hold:

- Every Fern line in the run is either `import datetime` or a keyword argument
  `<kw>=datetime.datetime.fromisoformat("<c>")`. Here `<kw>` names a property
  whose union admits a date-time string and the constant `<c>`, and `<c>` does
  not open with a digit.
- Every crozier line in the run is either a `from … import …` line or the same
  keyword passing `"<c>"` or `<Class>.<C>`.
- The run's arguments match keyword for keyword and constant for constant.

The rule moves imports only in a file where such an argument differs. It
refuses any other value, a parseable date-time, and an import that moves with
no argument beside it. Its unit tests are in that module.
