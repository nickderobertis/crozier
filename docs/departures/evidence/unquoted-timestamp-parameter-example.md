# `unquoted-timestamp-parameter-example`

**Kind:** `usefulness`, granted by design-review ruling 3
(`yaml-timestamp-parameter-example`, decided 2026-11-01): crozier keeps the
unquoted ISO timestamp the API's author declared as a parameter's example.

## The input

- [`yaml-timestamp-parameter-example/openapi.yml`](../../fern-measurements/handed-off/example-values/yaml-timestamp-parameter-example/openapi.yml):
  `GET /tides` declares `since` (required, `format: date-time`,
  `example: 2031-04-02T08:15:00Z` unquoted), `until` (optional, the same shape),
  `recordedOn` (required `type: string`, an unquoted timestamp example),
  `loggedAfter` (optional `type: string`, an unquoted timestamp example) and
  `station` (optional, `example: pier-7`).
- [`example-optional-members/openapi.yml`](../../fern-measurements/handed-off/example-values/example-optional-members/openapi.yml):
  the required `observedTo` refers to `Moment`, whose `examples` array's entry
  `2032-06-01T04:30:00Z` is unquoted.

YAML reads each unquoted value as a timestamp. The certified pair (Fern CLI
5.163.1, `fernapi/fern-python-sdk` 5.41.3) then treats it as no example.

## Both outputs and the declared value

`reference.md`, the certified pair's line first and crozier's second:

```text
since=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),   since=datetime.datetime.fromisoformat("2031-04-02T08:15:00+00:00"),   declared 2031-04-02T08:15:00Z
(until left out)                                                        until=datetime.datetime.fromisoformat("2031-04-03T08:15:00+00:00"),   declared 2031-04-03T08:15:00Z
recorded_on="recordedOn",                                                recorded_on="2031-04-01T06:00:00Z",                                    declared 2031-04-01T06:00:00Z
observed_to=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),  observed_to=datetime.datetime.fromisoformat("2032-06-01T04:30:00+00:00")
```

The docstrings wrap each call, so the same values appear on the
`"2031-04-02 08:15:00+00:00",` line of a wrapped `fromisoformat(` call, and
`until`'s three wrapped lines are crozier's alone. `loggedAfter`, an optional
parameter that is not temporal, is left out by both. On both sides each
value has the argument's annotated type (`datetime.datetime` or `str`, read off
the generated signatures; no call was executed).

## An examples-map date

[`R4/openapi.yml`](../../fern-measurements/handed-off/example-values/R4/openapi.yml) gives `rosteredOn` (required) and
`rosteredAfter` (optional) an `examples` map whose first value is `null` and
whose second is `2031-07-04` / `2031-07-01`, unquoted dates; `listKeeperCallbacks`
takes `since` alone, shaped the same (unicourt's `libraryDate`). The certified
pair writes `rostered_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")`,
leaves `rostered_after` out, and writes `client.keepers.list_keeper_callbacks()`;
crozier writes `2031-07-04T00:00:00+00:00`, `rostered_after=…("2031-07-01T00:00:00+00:00")`
and `list_keeper_callbacks(since=…)`, the call split over lines. The rule reads
the first non-null `examples` value as it reads the parameter's own example, and
admits the multi-line call in place of Fern's empty one only when its every
argument line is an optional timestamp argument it keeps.

## The rule

`declared_values::unquoted_timestamp_parameter_example` admits a pair where
Fern writes its date-time placeholder (or the parameter's name) and crozier the
timestamp the document writes unquoted for that same parameter;
`unquoted_timestamp_parameter_line` admits a line only crozier writes for an
*optional* such parameter (one line or a wrapped call's three) and the
`import datetime` those lines need. A required parameter's line is never one it
admits as added.

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.

## `format: date` parameters

The same YAML reading loses a date. Billingo's API (sha256 prefix `a7da6852`) and the
shift-planning document `356c4f64` declare optional `format: date` query parameters with
unquoted examples, which the stored trees (the certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0) leave out; Sundsvall's billing data collector (`cfe7ba3b`)
declares the required `startDate` and `endDate` with `example: 2024-01-01`, for which
its stored tree writes `datetime.date.fromisoformat("2023-01-15")`. crozier passes the
declared date, by the same ruling. The rule accepts it only where the source document
gives that date for a parameter of that name.

The journey `comparison_rules::an_unquoted_date_parameter_keeps_its_declared_date` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:356c4f642257/unquoted-date-parameter-example`,
`output:a7da6852143c/unquoted-date-parameter-example` and
`output:cfe7ba3b4ffc/unquoted-date-required-parameter`.
