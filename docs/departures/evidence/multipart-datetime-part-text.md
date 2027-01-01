# A multipart date-time part is sent as a quoted JSON string

The document's `upload_asset` takes a multipart body with a file, two
date-time parts (`takenAt`, required, and `editedAt`), a date-time part whose
encoding declares `application/json` (`stampedAt`) and an object part; its
`upload_thumbnail` takes a file and one date-time part, `capturedAt`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`sdk_runtime_multipart_datetime.yml`](../../../crates/crozier-e2e/tests/e2e/sdk_runtime_multipart_datetime.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `assets/raw_client.py` writes `"takenAt": json.dumps(jsonable_encoder(taken_at))`
(and the same, `if edited_at is not OMIT else OMIT`, for `editedAt`);
`thumbnails/raw_client.py` writes `"capturedAt": json.dumps(jsonable_encoder(captured_at))`
and imports `json` for nothing else. crozier writes `jsonable_encoder(...)`
alone on those lines, and drops `thumbnails/raw_client.py`'s now unused
`import json`. The `stampedAt` part (`(None, json.dumps(jsonable_encoder(stamped_at)), "application/json")`)
and the object part are the same on both sides. The rule
`multipart_datetime_part_text` in `src/departures/sdk_runtime.rs` pairs the
lines, and `multipart_datetime_unused_json` the import. A `crozier compare`
of crozier's output against the pair's tree is `matched`.

## The run

`crates/crozier-e2e/tests/e2e/sdk_runtime_wire.py JOURNEY SDK_SRC` calls the
generated sync client over real HTTP, to a server it runs on a free local port,
and checks the raw request it receives, under `uv run --no-project --python 3.11
--with pydantic==<v> --with httpx==0.28.1 --with typing_extensions==4.16.0`.
Against the pair's tree, the `multipart-datetime` journey fails under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
multipart-datetime: takenAt is unquoted date-time text: '"2024-01-02T03:04:05Z"'
```

A server validating the part against `format: date-time` rejects that text:
the whole-request validator `tests/support/worked_calls_validate.py`
reported `POST /assets`'s `is not a 'date-time'` on three journeys of
`gap_ledger_departures_c2.rs` (pinned there as a defect the pair shares).
crozier's SDK before this departure (crozier `main` `7ebfe02f8a`) sends the same
request. With the departure the journey prints `multipart-datetime: ok` under
both majors: the date-time parts read `2024-01-02T03:04:05Z`, `stampedAt` stays
the JSON string its encoding declares, and the object part stays JSON
(`sdk_env_multipart_datetime_parts_send_unquoted_text` in
`crates/crozier-e2e/tests/e2e/sdk_runtime.rs`, run by `just test-sdk-env`).

## A module that mentions `json` elsewhere

Clockify's document (sha256 prefix `a8d0c69a`) has a multipart `date` part in a client
whose strings and docstrings also mention `application/json`. The stored tree (the
certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) imports `json` for the date
part alone; crozier's module calls nothing of it and does not import it. The rule
counted any line holding the word as a use. It now counts uses of the module (`json.`).

The journey
`comparison_rules::an_unused_json_import_is_explained_beside_a_mention_of_json` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:a8d0c69a70d2/multipart-datetime-unused-json-docstring-mention`.
