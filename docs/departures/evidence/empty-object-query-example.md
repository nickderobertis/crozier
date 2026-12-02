# `empty-object-query-example`

Fern's worked call passes a required object query parameter whose schema
requires no property as its model constructed empty. A query string
serializes an empty object (`style: form`, `explode: true`) as no pair, so
the request carries no value for a required parameter.

## Measurement

On 2026-12-01 every worked call of the registered goldens was sent from the
generated SDK to a Prism 5.14.2 mock of the golden's document with request
validation on; the pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) writes the
same calls. seldon-wrapper's `internal.send_feedback2(json=Feedback())` and
`internal.transform_input2(json=SeldonMessage())` were refused with
`Request query must have required property 'json'`; the verdict on the
second varied from run to run, the cause did not.

## crozier

crozier's call passes the model holding its first scalar field, written as
that field's own worked value (`json=Feedback(reward=1.1)`), so the query
carries a pair for the parameter. A model with no scalar field keeps Fern's
call. `non_empty_query_model` in `src/emit.rs` builds the value; the rule of
the same id in `src/departures.rs` recognises only a required query
parameter of the source document whose object schema requires nothing.

`a_required_object_query_parameter_passes_a_field` in
`crates/crozier-e2e/tests/e2e/gap_ledger_examples.rs` drives the shape beside
an optional parameter of the same model, whose call is unchanged.
