# An object path parameter documented as a string

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1093.

The probe [`parameter-style-simple-path-object.yml`](../../openapi-surface/probes/parameter-style-simple-path-object.yml)
declares `probeParam`, a path parameter over the object `ProbeParam` (`role`
required, `level`). Its committed golden
[`probe-expected/parameter-style-simple-path-object/`](../../openapi-surface/probe-expected/parameter-style-simple-path-object/)
(`.fern/metadata.json`: 5.216.0 / 5.42.0) types the argument
`probe_param: ProbeParam`; its Markdown calls construct
`ProbeParam(role="string")`, and its docstrings pass `probe_param="probeParam"`.
The whole-request validator over that tree rejects the docstrings' calls:

```text
docstring_0 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam': value: 'probeParam' is not of type 'object'
docstring_1 GET /probe/{probeParam}: path parameter 'probeParam'='probeParam': value: 'probeParam' is not of type 'object'
```

(Its Markdown calls are rejected too, for the segment the pair's runtime
writes, which `object-path-parameter-simple-style` corrects.)

crozier's docstrings construct the model the Markdown calls construct,
`probe_param=ProbeParam(role="string")`, importing `ProbeParam`; with the
`simple` serialization every call of crozier's tree is accepted. The region rule
`object_path_parameter_docstring` in `src/departures/worked_arguments.rs` admits
the argument only in a client docstring, for a path parameter the source
document declares over an object, where Fern's line at its place passes a
string and the rest of the example is Fern's.

The journey `an_object_path_parameter_is_constructed_in_docstrings` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.
