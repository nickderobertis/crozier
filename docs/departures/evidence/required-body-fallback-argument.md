# A required body left out of a fallback-worked call

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0,
#1092.

The measurement's `planFiring` declares `requestBody.required: true` over
`FiringNote` (`type: [object, 'null']`, free-form), beside a success response
naming an unresolvable pointer. With no importer example, Fern's fallback works
only the arguments its signature requires, and the signature takes
`request: typing.Optional[FiringNote] = None`. Its committed golden documents
`client.firings.plan_firing()`, while `record_firing` (the same body, a resolved
response) passes `request={"key": "value"}`.

The committed golden [`docs/fern-measurements/worked-examples/unresolved-response-optional-body/fern-expected/`](../../fern-measurements/worked-examples/unresolved-response-optional-body/fern-expected/)
(`.fern/metadata.json`: 5.216.0 / 5.42.0), under the whole-request validator
(`crates/crozier-e2e/tests/e2e/worked_calls_validate.py`):

```text
$ python crates/crozier-e2e/tests/e2e/worked_calls_validate.py docs/fern-measurements/worked-examples/unresolved-response-optional-body/fern-expected docs/fern-measurements/worked-examples/unresolved-response-optional-body/openapi.yml
docstring_0 POST /firings/plan: the required request body is not sent
docstring_3 POST /firings/plan: the required request body is not sent
reference_6 POST /firings/plan: the required request body is not sent
readme_9 POST /firings/plan: the required request body is not sent
readme_10 POST /firings/plan: the required request body is not sent
```

crozier's calls pass the body where the Request Body Object declares it
required, whatever the signature says (`ep.body_declared_required` in
`src/emit.rs`), and the validator accepts every call. The region rule
`required_body_fallback_argument` in `src/departures/worked_arguments.rs`
admits only a `request` argument of a method call that Fern's call with the
same opening line does not pass, in a document some operation of which
declares a required body, where the rest of the example is Fern's. A
document whose request bodies demand a `request` value (braintrust's nullable
proxy bodies) is `unsatisfied-body-example-arguments`'s, and this rule leaves
its calls to that one.

The journey `a_required_body_is_passed_where_the_fallback_omits_it` in
`crates/crozier-e2e/tests/e2e/worked_call_validity.rs` holds it through
`crozier compare`, beside an unrelated difference in the same file that still
mismatches; its `sdk_env_` twin validates every documented call.
