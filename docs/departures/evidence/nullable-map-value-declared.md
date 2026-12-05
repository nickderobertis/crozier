# `nullable-map-value-declared`

**Kind:** `usefulness`. The certified-pair gap ledger assessed this row `crozier-more-useful`, and the planner's ruling for that ledger is that such rows become catalogued departures, crozier's output kept. The ledger row is
`output:43a31289a784/nullable-map-value-optional`.

## The shape

NVIDIA's docs-builder vLLM document (witness `43a31289a784…`,
`NVIDIA/docs-builder/docs/sphinx/_static/openapi.yaml`, OpenAPI 3.1) declares
`CompletionLogProbs.top_logprobs` as an array whose items are
`anyOf: [{type: object, additionalProperties: {type: number}}, {type: 'null'}]`,
and the same shape with `additionalProperties: {$ref: Logprob}` at
`prompt_logprobs` of `CompletionResponseChoice` and both chat completion
responses. the certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0) pushes the null alternative onto the map's values as well as
the map; crozier types the values as declared.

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

Before the entry:

```text
-     top_logprobs: typing.Optional[typing.List[typing.Optional[typing.Dict[str, typing.Optional[float]]]]] = None
+     top_logprobs: typing.Optional[typing.List[typing.Optional[typing.Dict[str, float]]]] = None
-     prompt_logprobs: typing.Optional[typing.List[typing.Optional[typing.Dict[str, typing.Optional[Logprob]]]]] = None
+     prompt_logprobs: typing.Optional[typing.List[typing.Optional[typing.Dict[str, Logprob]]]] = None
```

With the entry the witness matches whole: `Totals: 1 matched, 0 mismatched, 0
could not check`, with `nullable-map-value-declared` applied at
`src/fern/types/completion_log_probs.py:13`,
`completion_response_choice.py:22`,
`create_chat_completion_v1chat_completions_post_response.py:23` and
`vllm_entrypoints_openai_protocol_chat_completion_response.py:18`.

## Why crozier's is kept

The `null` alternative is the map's, not its values': `{type: number}` admits
no null. crozier's model rejects a null value the document forbids, and hands
the SDK user values a type checker knows are never `None`.

## The parity rule

`kept_types::nullable_map_value_declared` accepts an aligned model field line
(`    <name>: …`) of a `.py` file where Fern's is crozier's with each
`typing.Dict[str, <value>]` rewritten to `typing.Dict[str,
typing.Optional[<value>]]`, when the parsed source document has a property of
that field name whose schema, directly or through its items and union members,
is an `anyOf`/`oneOf` of one map (`type: object`, a non-nullable
`additionalProperties` schema, no properties) and a `type: null` member. Its
unit test is `nullable_map_value_declared_admits_only_the_optional_value`; the
end-to-end journey is
`gap_ledger_departures_c2::a_nullable_map_keeps_its_declared_values_as_a_catalogued_departure`.
