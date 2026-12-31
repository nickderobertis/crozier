# A required query array left out of a worked call

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0
(the pair `assets/scaffolding/metadata.json` certifies), #1091.

The authored probe
[`parity-required-query-array-examples`](../../openapi-surface/authored-probes/parity-required-query-array-examples/openapi.yml)
declares `castes`, a required query array of the `Caste` enum with no example,
on three operations: `listColonies` answers JSON, `summarizeColonies` answers
`text/plain`, and `searchColonies` takes it beside a required map query
parameter, `labels`. Its committed golden,
[`fern-expected/`](../../openapi-surface/authored-probes/parity-required-query-array-examples/fern-expected/)
(`.fern/metadata.json`: `cliVersion` 5.216.0, `generatorVersion` 5.42.0),
passes `castes=[Caste.WORKER]` in `list_colonies`' calls and leaves it out of
the other two: `client.summarize_colonies()`, and `search_colonies` called with
`labels` alone.

## The pair's calls are rejected

The whole-request validator (`tests/support/worked_calls_validate.py`,
which sends each documented call through the generated SDK and validates the
request against the operation's whole schema), run over the pair's own tree:

```text
$ python worked_calls_validate.py docs/openapi-surface/authored-probes/parity-required-query-array-examples/fern-expected docs/openapi-surface/authored-probes/parity-required-query-array-examples/openapi.yml
docstring_1 GET /colonies/summary: required query parameter 'castes' is not sent
docstring_2 GET /colonies/search: required query parameter 'castes' is not sent
docstring_4 GET /colonies/summary: required query parameter 'castes' is not sent
docstring_5 GET /colonies/search: required query parameter 'castes' is not sent
reference_7 GET /colonies/summary: required query parameter 'castes' is not sent
reference_8 GET /colonies/search: required query parameter 'castes' is not sent
```

The signature takes `castes` as an optional argument, so the call binds; it
sends a request its operation rejects.

## crozier's calls

crozier passes the sampled item in every such call, `castes=[Caste.WORKER]`
(`["worker"]` under literals), with `Caste` added to the example's import; the
same validator accepts every call of crozier's tree for the document (11
worked-call requests). The rule `required_query_array` in
`src/departures/worked_arguments.rs` admits the region only where crozier's
example without that argument (the call closed on its opening line when nothing
else is left, the import names only it used dropped) is Fern's example, and the
argument is a required query array the source document declares without an
example (a declared one is `optional-lowered-required-query-array-example`).
`a_required_query_array_is_passed_in_every_worked_call` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_full_schema` twin validates every call.

## An import the argument joins

Amazon Redshift's document (sha256 prefix `9cadf958`, literals mode) answers `text/xml`
and requires query arrays of models. The stored tree (the certified pair, Fern CLI
5.216.0 / fern-python-sdk 5.42.0) leaves the argument out under `from fern import
AsyncFernApi`; crozier's import also names the item's model, in parentheses. The rule
drops the names only the argument uses and folds the import back to one line where that
is how it would then be written.

The journey
`comparison_rules::a_required_query_array_of_models_is_explained_with_its_import` holds
the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:9cadf958d4d8/required-query-array-example-import-joined`.
