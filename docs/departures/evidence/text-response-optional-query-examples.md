# `text-response-optional-query-examples`

**Kind:** `richer-documentation`. An operation whose successful responses
answer only `text/*`: Fern's worked calls pass only the required arguments,
crozier's also pass each optional query parameter's declared example.

## The input

[`marina-dock-log/openapi.yml`](../../fern-measurements/examples-docs/marina-dock-log/openapi.yml),
a crozier-authored document whose `GET /docks/{dock_id}/log` answers `200`
with `text/plain` only, beside a required `dock_id` path parameter and two
optional query parameters whose schemas declare examples: `columns`
(`vessel,arrival`) and `compact` (`'true'`). The real Supabase management API's
`v1-diff-a-branch` is the same shape (`included_schemas: public,auth`,
`pgdelta: 'true'`).

## Fern's output

Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3, in the workspace
`tools/fern-goldens/generate-fern-fixture.sh` scaffolds, exits 0; the
comment-stripped tree is the case's `fern-expected/`. Fern builds no example
from the document for a `text/*` success body, so `README.md`, `reference.md`
and both `export_dock_log` docstrings pass `dock_id="dock_id"` alone; for a JSON
success body both Fern and crozier pass the same optional examples. crozier's
tree adds `columns="vessel,arrival",` and `compact="true",` after it: lines
45–46 and 67–68 of `README.md`, 24–25 of `reference.md`, and 59–60 and 123–124
of `src/fern/docks/client.py`. The supabase-api-v1 golden shows the same at
the new pair (`reference.md` lines 647–648 and two docstrings of
`src/fern/environments/client.py`).

## Both sides are valid; crozier's documents the declared examples

Binding every worked call of `export_dock_log` in each tree's client docstrings
and `reference.md` (three per tree) to the package's own method, re-run at the
new pair:

```text
fern     {"dock_id": "'dock_id'"}                                                  binds
crozier  {"dock_id": "'dock_id'", "columns": "'vessel,arrival'", "compact": "'true'"}  binds
```

Validating the declared examples with `jsonschema` 4.26.0:

```text
columns optional example 'vessel,arrival' valid against {"type": "string"}
compact optional example 'true' valid against {"type": "string"}
responses 2xx media: ['text/plain']
```

## The parity rule

The rule accepts a worked-example line only crozier writes in `README.md`,
`reference.md` or a high-level `client.py`, `<name>=<value>,`, when the parsed
source document has an operation whose successful responses are all `text/*`
with an optional query parameter passed as `<name>` that declares that value.
A required parameter, a value no parameter declares, a JSON-answering
operation, or a missing source document leaves the line a difference.
`examples_docs_measurements_match_fern` and
`examples_docs_cases_fail_on_an_adjacent_unexplained_byte` in
`crates/crozier-e2e/tests/e2e/examples_docs.rs` hold the case; the line ledger
is recorded from `src/parity.rs`, never hand-edited.

## A binary download is declined alike

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) treats an
operation whose successes are all a binary download the same way. ctrlX's
solutions API (`exportConfiguration`, `GET
/solutions/{solution}/configurations/{configuration}/archive`, in its v1.8.0,
v1.9.1 and v1.10.0 descriptions) answers only `application/octet-stream`. Its
optional query parameter `dir` declares the example `doc/chapter1`. The pair's
`reference.md` and both `configurations/client.py` docstrings pass `solution`
and `configuration` alone. crozier adds `dir="doc/chapter1",`, which is valid
for `dir`'s `{"type": "string"}`, and the call still binds because `dir` is a
keyword of `export_configuration`. The rule counts `application/octet-stream`,
`application/pdf` and the `image/`, `audio/` and `video/` families as downloads.
A vendor JSON type (`application/vnd.kiln+json`) is still not one.

## An example on the referenced schema, and an empty call

OpenFairDB's exports (sha256 prefix `4c454390`) answer `text/csv` and `text/calendar`
and take optional query parameters whose examples stand on their referenced schemas. The
stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) calls
`client.export.export_places_as_csv()`; crozier passes the declared `ids`, `tags` and
`status`. Both calls bind, and every value is the document's own. The rule reads the
parameter's schema through its `$ref` and accepts a call Fern writes empty.

The journey
`comparison_rules::a_text_answers_optional_queries_pass_their_components_examples` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:4c454390b099/text-response-query-example-from-ref-schema`.
