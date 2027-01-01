# `unrequired-typeless-object-body-optional`

**Kind:** `usefulness`. The certified-pair gap ledger assessed this row `crozier-more-useful`, and the planner's ruling for that ledger is that such rows become catalogued departures, crozier's output kept. The ledger row is
`output:e7fb5d5cdff6/optional-typeless-object-body-required`.

## The shape

UptimeRobot's CLI document (witness `e7fb5d5cdff6…`,
`uptimerobot/uptimerobot-cli/openapi/openapi.yaml`) declares
`POST /monitors/{id}/reset`, `/pause` and `/start` with

```yaml
requestBody:
  required: false
  description: Optional empty body. Send Content-Type: application/json so the request is accepted.
  content:
    application/json:
      schema: {type: object}
```

the certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0) makes the `request` argument required; crozier keeps it optional with a
`None` default.

## The command and its result

Measured with `crozier compare` of crozier's `python-enums` SDK against the pair's cached tree for the witness (the ledger's `cmp.sh <sha-prefix> python_enums` helper, which writes the `crozier.yml` below and runs `crozier compare --diff-dir`):

```yaml
generators:
  python:
    spec: ./openapi.json
    output: ./out
    package-name: fern
    project-name: default-package-name
    enum-type: python-enums
reference:
  command: cp -r <pair tree>/. "$CROZIER_REFERENCE_OUTPUT"/
```

Before the entry, for each of the three operations in `monitors/client.py` and
`raw_client.py` (sync and async, signature and docstring) and `reference.md`:

```text
-         request: typing.Dict[str, typing.Any],
+         request: typing.Optional[typing.Dict[str, typing.Any]] = None,
-         request : typing.Dict[str, typing.Any]
+         request : typing.Optional[typing.Dict[str, typing.Any]]
- **request:** `typing.Dict[str, typing.Any]`
+ **request:** `typing.Optional[typing.Dict[str, typing.Any]]`
```

With the entry, all 27 of those lines are reported as
`unrequired-typeless-object-body-optional` (`reference.md:2516`, `:2600`,
`:2684`, `src/fern/monitors/client.py:637`, …); the comparison's remaining
differences are other ledger rows (a documented query example and the
monitor headers' value alias): `Totals: 0 matched, 1 mismatched, 0 could not
check`. The worked calls are the same on both sides (`request={"key":
"value"}`), so both bind.

## Why crozier's is kept

The document says the body may be left out, and its description calls it an
optional empty body. crozier lets the SDK user leave it out; the pair forces a
value the API does not need.

## The parity rule

`kept_types::unrequired_typeless_object_body_optional` accepts an aligned line
pair naming the `request` argument: a signature line Fern writes
`request: typing.Dict[str, typing.Any],` and crozier `request:
typing.Optional[typing.Dict[str, typing.Any]] = None,`, a docstring entry or a
`reference.md` row whose annotation crozier wraps in `typing.Optional[...]`,
every other byte the same, when the parsed source document has an operation
whose `required: false` JSON body is a bare `{type: object}`. Its unit test is
`unrequired_typeless_object_body_optional_admits_only_the_optional_request`;
the end-to-end journey is
`gap_ledger_departures_c2::an_unrequired_typeless_object_body_stays_optional_as_a_catalogued_departure`.

## A signature the longer annotation wraps

Konfig's copy of Redkik's user API (sha256 prefix `4ee2137b`) gives `POST
/api/v2/user/oauth/auth/login` a `required: false` body that is a bare `type: object`.
The stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) requires
`request`, in a signature that fits on one line; crozier's optional annotation wraps it.
The document says the body may be left out, so the reason is the one above. The rule
joins crozier's wrapped signature and accepts it only where every other parameter is
Fern's.

The journey
`comparison_rules::an_optional_bare_object_body_is_explained_where_its_type_wraps` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:4ee2137b6829/bare-inline-object-body-required`.
