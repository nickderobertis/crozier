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

## Closeout re-measurement

The byte-match ledger's `output:5126e1a45f30/empty-object-query-param`
(`send_feedback2`) and `output:5126e1a45f30/empty-object-query-param-run-variance`
(`route2`, `transform_input2`, `transform_output2`) are this departure's gaps.
Closeout re-took them on crozier at `e6dedc24d9` (`cargo build --release`) with
the committed sweep, `tools/request-validation/sweep.py --goldens all --modes
registered --mock-security stripped` (Prism 5.14.2;
[the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)).
Each of those worked calls now passes a field, and the generated SDK sends it
form-exploded: `GET /send-feedback?reward=1.1` and `GET /route?binData=c3RyaW5n`,
as a local server received them. Prism still rejects the four `GET` calls in
both modes (8 calls) with `Request query must have required property 'json'`.
That is not the gap's cause. A hand-made request against seldon-wrapper's own
document shows Prism rejects the correct `reward=1.1` and the deepObject
`json[reward]=1.1` alike, and accepts only `json={"reward":1.1}`: it reads an
object query parameter that declares no `style` or `explode` only under its own
name. So no call is rejected for an empty model, and both gaps read
`finished_rejected` 0. The run-to-run variance the measurement above saw does
not recur: under `--seed 1` the verdict is the same in every mode.
