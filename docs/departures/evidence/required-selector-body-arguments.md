# `required-selector-body-arguments`

**Kind:** `fern-defect`. A flattened request body composing a `$ref` parent
whose `oneOf` only requires one of the parent's own properties: Fern's method
takes none of them, so no call can satisfy that `oneOf`; crozier keeps them as
optional keyword arguments. The correction is to the selector arguments alone:
the enclosing `allOf` accepts no object at all, so neither side's complete
request body is valid against the document.

## The input

The Iroha Torii API document (gap ledger witness `0d01bc9165a0…`).
`MultisigAccountSelector` declares `multisig_account_alias` and
`multisig_account_id` with `oneOf: [{required: [multisig_account_id]},
{required: [multisig_account_alias]}]` and `additionalProperties: false`;
eight request bodies (`MultisigApproveRequest`, `…ProposeRequest`, …) are
`allOf: [$ref MultisigAccountSelector, {inline object}]`, flattened into
keyword arguments by both sides. The inline object is closed as well
(`additionalProperties: false`) and requires `signer_account_id`.

The committed measurement
[`required-selector-arguments`](../../fern-measurements/worked-examples/required-selector-arguments/openapi.yml)
isolates the same shape from scratch: `ApproveRequest` is `allOf:
[$ref VaultSelector, {closed object requiring signer_id}]`, and `VaultSelector`
is closed with `oneOf: [{required: [vault_id]}, {required: [vault_alias]}]`.
Its certified tree is
[`fern-expected/`](../../fern-measurements/worked-examples/required-selector-arguments/fern-expected),
generated at the certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) by
`just fern-references measurements worked-examples/required-selector-arguments`.

## What crozier corrects: the selector arguments

The pair drops the selector's properties from every such method, so no call
can send either selector and every body fails the selector's `oneOf`. crozier
keeps each one as an optional argument sent under its wire name, so a call can
satisfy that `oneOf`.

Driving each tree's `client.ballots.approve_ballot` through an
`httpx.MockTransport`, and validating the sent body with jsonschema 4.26.0
(httpx 0.28.1, pydantic 2.14.0) first against the selector's `oneOf` keyword
alone and then against the whole `ApproveRequest`, gave on 2026-12-04
(validator messages shortened):

```text
fern     signer_id            body {'signer_id': 'alice'}                       selector oneOf: invalid (not valid under any of the given schemas)  full allOf: invalid ('signer_id' was unexpected)
fern     signer_id, vault_id  TypeError: BallotsClient.approve_ballot() got an unexpected keyword argument 'vault_id'
crozier  signer_id            body {'signer_id': 'alice'}                       selector oneOf: invalid (not valid under any of the given schemas)  full allOf: invalid ('signer_id' was unexpected)
crozier  signer_id, vault_id  body {'signer_id': 'alice', 'vault_id': 'vault-7'}  selector oneOf: valid                                                full allOf: invalid ('signer_id' was unexpected)
```

No call of the pair's method can satisfy the selector; crozier's can, by
passing either selector. Manager ruling g3 keeps crozier's arguments optional
(the `oneOf` admits either one) and catalogues the difference.

## What neither side can correct: the enclosing `allOf`

The whole body schema accepts no object. Each `allOf` part is closed
(`additionalProperties: false`) and requires or declares names the other part
does not declare: an object holding the required `signer_id` breaks the
selector part's closure, and an object without it breaks the inline part's
`required`. So no body, Fern's or crozier's, with or without a selector, is
valid against the complete schema, as the last line above shows. That is the
specification contradicting itself, not a value either generator chose.

crozier records it so. The
[invalid-example inventory](invalid-example-values/inventory.tsv) holds Fern's
worked body for this measurement as `unsatisfiable-schema`, recorded once per
call at its first body argument (`request.signer_id`, constraint `allOf=2`,
the two closed parts) — lines 151–155 of that file, one for each worked call:

| file | line |
|---|---|
| `README.md` | 43 |
| `README.md` | 74 |
| `reference.md` | 24 |
| `src/fern/ballots/client.py` | 56 |
| `src/fern/ballots/client.py` | 113 |

The proof is committed code, not this note. `ValueConstraints::object_rejection`
in `src/example_values.rs` rejects every object for an `allOf` in which a
closed part lacks a name another part requires (the rule
[the inventory's README](invalid-example-values/README.md) states for
`unsatisfiable-schema`), and every golden comparison proves each such row again
from the parsed source document (`Context::admits_nothing`, through
`observed_rows` in `crates/crozier-e2e/tests/e2e/example_values_inventory.rs`),
failing where the proof does not hold.
`worked_examples::required_selector_properties_stay_arguments` runs that
comparison for this tree, and the
[parity repair proof index](../../openapi-surface-coverage.md#parity-repair-proof-index)
cites the tree and that test for this departure. As for every
`unsatisfiable-schema` row, both sides keep Fern's worked values.

## The parity rule

`src/departures/allof_parents.rs` reads the selector properties from the
parsed source (a `$ref` `allOf` parent whose `oneOf`/`anyOf` members only list
`required` names among its own properties) and accepts the lines only crozier
writes for them: the `typing.Optional[…] = OMIT` argument, its docstring entry,
description and blank line, the passed keyword, the body key, and the
`reference.md` row with its block markup.
`a_required_selector_admits_its_arguments_docs_and_reference_rows_only` holds
it and rejects a `oneOf` whose members declare shapes of their own.
