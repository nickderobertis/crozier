# `declared-timestamp-property-example`

**Kind:** `usefulness`. It applies the principle of design-review ruling 3
(`yaml-timestamp-parameter-example`, decided 2026-11-01), which keeps the
unquoted ISO timestamp the API's author declared. The planner's ruling of
2026-11-02 extends that principle from a parameter's example to a `date-time`
property's value in a schema-level object example. The case is recorded as a
sub-case of the `yaml-timestamp-parameter-example` triage row.

## The input

[`yaml-timestamp-parameter-example/openapi.yml`](../../fern-measurements/handed-off/example-values/yaml-timestamp-parameter-example/openapi.yml)
posts `TideReading` as a single body (`logReading`) and as an array body
(`logReadings`). The schema-level example gives:

- `highWaterAt` (required, `format: date-time`): `2031-04-02T08:15:00Z`, unquoted;
- `lowWaterAt` (optional, `format: date-time`): `2031-04-02T14:27:00Z`, unquoted;
- `calibratedAt` (optional, `format: date-time`): the `2000-01-23T04:56:07.000+00:00` sentinel.

YAML reads every unquoted value as a timestamp. The certified pair (Fern CLI
5.163.1, `fernapi/fern-python-sdk` 5.41.3) then treats each one as no example.
The same shape was found on confluent's schema registry
(`confluentinc/schema-registry-sdk-go@77f22d67`), where every such value is the
sentinel.

## Both outputs and the declared value

Each row shows the certified pair's line, crozier's line, and the declared
value. The lines are from `reference.md` and repeat on both calls:

```text
high_water_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),   high_water_at=datetime.datetime.fromisoformat("2031-04-02T08:15:00+00:00"),   declared 2031-04-02T08:15:00Z
low_water_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),    low_water_at=datetime.datetime.fromisoformat("2031-04-02T14:27:00+00:00"),    declared 2031-04-02T14:27:00Z
calibrated_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),   (the same)                                                                       declared sentinel, dropped by both
```

The docstrings in `tides/client.py` wrap the longer calls. The same values
then appear on a `"2031-04-02 14:27:00+00:00",` string line inside a wrapped
`fromisoformat(` call.

The measurement's
[`runtime.txt`](../../fern-measurements/handed-off/example-values/yaml-timestamp-parameter-example/runtime.txt)
runs both sides' worked calls against an `httpx` mock transport. Both validate
and send their bodies. The certified pair sends `"highWaterAt":"2024-01-15T09:30:00Z"`.
crozier sends the declared `"highWaterAt":"2031-04-02T08:15:00Z"` and
`"lowWaterAt":"2031-04-02T14:27:00Z"`.

## The rule

`declared_values::declared_timestamp_property_example` admits a line pair under
two conditions. First, Fern writes its date-time placeholder for a keyword, or
the string line of a wrapped call. Second, crozier writes, for the same
keyword, the instant that a schema-level object example declares unquoted for a
`date-time` property of that wire name. The sentinel is excluded, because both
sides drop it. The rule adds and removes no lines.
`departures::declared_values::tests::a_declared_timestamp_property_is_admitted_only_with_its_declaration`
shows that a different instant, a non-date-time property, a quoted value and
the sentinel still fail.

## A property referencing a timestamp component

Plaid's 2020-09-14 document (corpus row 5619) gives `FDXNotification.sentOn` as
`$ref: FDXTimestamp`, a `date-time` component whose own `example` is an unquoted
YAML timestamp. The certified pair writes its `2024-01-15` placeholder; crozier
keeps the component's declared instant, by the same principle of ruling 3
(`referenced-timestamp-example`, recorded `ruling-applied:yaml-timestamp-parameter-example`).

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.

## A request media example's unquoted date

The rule also reads a request media type's own `example`, where the schema-level
example declares nothing. Messente's `createStatisticsReport` (`POST
/statistics/reports`, in both its C# and Java descriptions) posts `$ref:
StatisticsReportSettings`. Its `application/json` example writes `start_date:
2017-01-01` and `end_date: 2019-06-20` unquoted, for two `format: date`
properties. The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0)
writes its date placeholder `datetime.date.fromisoformat("2023-01-15")` for
both, while taking `message_types` from the same example. crozier writes the
declared dates in `reference.md` and the `statistics/client.py` docstrings.
Both dates are ISO full-dates and so valid for `format: date`. A quoted value,
a property that is not `format: date`, or any other date is still a
difference. `a_request_media_example_s_unquoted_date_is_kept_for_its_date_property`
in `src/departures/declared_values.rs` holds the case.

## The property's own example, and media examples

Three documents declare the value elsewhere: on the property itself (sha256 prefix
`703a5244`, Sundsvall's care-management API), as a date-time inside a request media
type's example (`c587fc36`, VeriWorkly), and as a date inside a named media example
(`43cecbc3`, `pickupDate`). Their stored trees (the certified pair, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0) write the placeholders above. The value crozier writes is the
declared one, by the same ruling, and the rule accepts it only where the document
declares that value for a property of that name.

The journey
`comparison_rules::a_declared_timestamp_is_explained_wherever_the_document_gives_it`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds these
gaps as `output:703a5244878a/declared-timestamp-departure-misses-sources`,
`output:c587fc361481/declared-timestamp-departure-misses-sources` and
`output:43cecbc3c30d/declared-timestamp-departure-misses-sources`.
