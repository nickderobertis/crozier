# A map query parameter keyed by its own name

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1093.

The authored probe
[`parity-required-query-array-examples`](../../openapi-surface/authored-probes/parity-required-query-array-examples/openapi.yml)
declares `labels`, a required query parameter of `type: object` with
`additionalProperties: {type: string}` (a map), on `searchColonies`. Its
committed golden at the pair (`.fern/metadata.json`: 5.216.0 / 5.42.0) passes
`labels={"labels": "labels"}` in each worked call.

crozier's runtime sends a map query parameter in its declared `form` style, as
its own `key=value` pairs (the `object-query-parameter-form-style` departure,
#1083's sibling in sdk-runtime). Under it, Fern's example is the request
`?labels=labels`: the key names the parameter itself, so the parameter reads
back as the string `labels`. crozier's tree before this departure (main
`ba6cc3eb21`, the same example) under the whole-request validator:

```text
docstring_2 GET /colonies/search: query parameter 'labels'='labels': value: 'labels' is not of type 'object'
docstring_5 GET /colonies/search: query parameter 'labels'='labels': value: 'labels' is not of type 'object'
reference_8 GET /colonies/search: query parameter 'labels'='labels': value: 'labels' is not of type 'object'
```

crozier keys the map by `key` (`labels={"key": "labels"}`), sent as
`key=labels`, which the validator reads as the object `{"key": "labels"}` and
accepts. The line rule `map_query_parameter_key` in
`src/departures/worked_arguments.rs` admits a line only where it is Fern's with
the parameter's own name as the key replaced by `key`, the parameter a map query
parameter of the source document. Fern's own runtime sends the map under
bracketed keys, where its example is accepted: the defect is the example under
the parameter's declared serialization.

The journey `a_map_query_parameters_example_is_keyed_apart_from_its_name` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.
