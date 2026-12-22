# A JSON `content` path or query parameter passed its name

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1093.

The probe [`param-content-path.yml`](../../openapi-surface/probes/param-content-path.yml)
declares `probeParam`, a path parameter with no `schema`, its `content` an
`application/json` object (`part`, optional). Both SDKs type the argument
`probe_param: str`. The committed golden
[`probe-expected/param-content-path/`](../../openapi-surface/probe-expected/param-content-path/)
(`.fern/metadata.json`: 5.216.0 / 5.42.0) passes the parameter's name,
`probe_param="probeParam"`, in every worked call. Under the whole-request
validator (`tests/support/worked_calls_validate.py`):

```text
$ python tests/support/worked_calls_validate.py docs/openapi-surface/probe-expected/param-content-path docs/openapi-surface/probes/param-content-path.yml
docstring_0 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam' is not the JSON its `content` declares
docstring_1 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam' is not the JSON its `content` declares
reference_2 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam' is not the JSON its `content` declares
readme_3 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam' is not the JSON its `content` declares
readme_4 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam' is not the JSON its `content` declares
```

crozier passes the JSON text of the value the media schema demands: every
property it requires (`demanded_object`), and `{}` where it requires none,
so `probe_param="{}"` (`parameter_example` in `src/ir.rs`). The signature is
unchanged, and all five calls are accepted. The line rule
`content_parameter_json_example` in `src/departures/worked_arguments.rs`
admits a keyword line only where Fern's passes the parameter's own name and
crozier's a JSON text, for a path parameter of the source document with
`application/json` content and no schema or example of its own.

## The query form

The same defect reaches required query parameters. Every query operation of
the golden `trpc-openapi-app-router` declares `input` with `content:
application/json` (an object schema); the three zulip goldens declare
`msg_ids` and `narrow` on `GET /messages/matches_narrow` the same way (array
schemas, each with a media-level `example`). The pair's calls pass
`input="input"` and `msg_ids="msg_ids"`, and the golden request-validation
sweep rejected all 50 of trpc's (`query parameter 'input'=['input']: value:
['input'] is not of type 'object'`). That is the ledger row
`example-value:3d78deb7f904/json-content-query-parameter-name`, which this
departure closes: the re-take over crozier's calls accepts all 140 of the
golden's, the 50 included. crozier passes the JSON text of the
media type's own `example` where its schema accepts it (`msg_ids="[31,32]"`),
else of the demanded object (`input='{"name":"string"}'` in a docstring,
whose quotes ruff picks) or an array's seeded item
(`json_content_parameter_example` in `src/ir.rs`). Only a required query
parameter whose media schema is an object or an array takes it: an optional
one stays out of the call, as Fern leaves it. The offline judge reads a
JSON-content query parameter's one repeated value as its serialized text, so
it decodes it as it does a path parameter's.

## Holding it

The journey `a_json_content_path_parameter_is_passed_json_text` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.
`json_content_query_parameters_are_passed_json_text` holds the query form the
same way, over an object, an exampled array and an unexampled one.
