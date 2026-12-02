# `required-selector-body-arguments`

**Kind:** `fern-defect`. A flattened request body composing a `$ref` parent
whose `oneOf` only requires one of the parent's own properties: Fern's method
takes none of them, so no call satisfies the schema; crozier keeps them as
optional keyword arguments.

## The input

The Iroha Torii API document (gap ledger witness `0d01bc9165a0…`).
`MultisigAccountSelector` declares `multisig_account_alias` and
`multisig_account_id` with `oneOf: [{required: [multisig_account_id]},
{required: [multisig_account_alias]}]` and `additionalProperties: false`;
eight request bodies (`MultisigApproveRequest`, `…ProposeRequest`, …) are
`allOf: [$ref MultisigAccountSelector, {inline object}]`, flattened into
keyword arguments by both sides.

## Fern's call fails the schema; crozier's validates

The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) drops the
selector's properties from every such method. Driving each tree's
`client.multisig.approve_a_multisig_proposal` through an `httpx.MockTransport`
and checking the sent body against the selector's `oneOf`:

```text
fern     (signer_account_id=…)                         body {'signer_account_id': …}                         invalid (0 selectors)
fern     (signer_account_id=…, multisig_account_id=…)  TypeError: unexpected keyword argument 'multisig_account_id'
crozier  (signer_account_id=…)                         body {'signer_account_id': …}                         invalid (0 selectors)
crozier  (signer_account_id=…, multisig_account_id=…)  body {…, 'multisig_account_id': 'msig@wonderland'}  valid
```

No call of the pair's method can send a request the document accepts; crozier's
can. Manager ruling g3 keeps crozier's arguments optional (the `oneOf` admits
either one) and catalogues the difference.

## The parity rule

`src/departures/allof_parents.rs` reads the selector properties from the
parsed source (a `$ref` `allOf` parent whose `oneOf`/`anyOf` members only list
`required` names among its own properties) and accepts the lines only crozier
writes for them: the `typing.Optional[…] = OMIT` argument, its docstring entry,
description and blank line, the passed keyword, the body key, and the
`reference.md` row with its block markup.
`a_required_selector_admits_its_arguments_docs_and_reference_rows_only` holds
it and rejects a `oneOf` whose members declare shapes of their own.
