# A JSON `content` path parameter passed its name

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1093.

The probe [`param-content-path.yml`](../../openapi-surface/probes/param-content-path.yml)
declares `probeParam`, a path parameter with no `schema`, its `content` an
`application/json` object (`part`, optional). Both SDKs type the argument
`probe_param: str`. The committed golden
[`probe-expected/param-content-path/`](../../openapi-surface/probe-expected/param-content-path/)
(`.fern/metadata.json`: 5.216.0 / 5.42.0) passes the parameter's name,
`probe_param="probeParam"`, in every worked call. Under the whole-request
validator (`crates/crozier-e2e/tests/e2e/worked_calls_validate.py`):

```text
$ python crates/crozier-e2e/tests/e2e/worked_calls_validate.py docs/openapi-surface/probe-expected/param-content-path docs/openapi-surface/probes/param-content-path.yml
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

The journey `a_json_content_path_parameter_is_passed_json_text` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.
