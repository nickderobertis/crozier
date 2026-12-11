# An inline `allOf` member's required override is left optional

entity-manager's `create-user` body is `allOf` the `$ref` `User` and an inline
member that redeclares `roleId` and `resourceGroupIds`, read-only in `User`,
and lists both in its own `required` (#1057). The crozier-authored document of
the same shape is `INLINE_REQUIRED_OVERRIDE` in
[`gap_ledger_departures_c2.rs`](../../../crates/crozier-e2e/tests/e2e/gap_ledger_departures_c2.rs).

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated that document (packaged,
organization `fern`, python-enums) through `tools/fern-goldens/fern-references.py
generate departure-evidence`, which runs `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0. The
pair's `create_user` takes `role_id: typing.Optional[str] = OMIT` and
`resource_group_ids: typing.Optional[typing.Sequence[str]] = OMIT` after the
required arguments, documents both `typing.Optional[…]`, and its worked calls
pass neither. crozier requires both, ahead of the parent's arguments, and its
worked calls pass them. `crozier compare` of crozier's SDK against that tree
matches with five `inline-allof-required-override` departures (both client
modules' sync and async methods and `reference.md`) and no other difference
in those files; against the real entity-manager document's certified tree it
matches in both enum modes the same way.

## The run

`crates/crozier-e2e/tests/e2e/worked_calls_validate.py SDK_ROOT SPEC` sends
every worked call a tree documents and validates each request against its
operation's whole schema (jsonschema 4.26.0, Pydantic 2.14.1). The pair's tree
(exit 1):

```text
docstring_0 POST /users: body {"email": "email", "password": "password"}: value: 'roleId' is a required property
docstring_1 POST /users: body {"email": "email", "password": "password"}: value: 'roleId' is a required property
reference_2 POST /users: body {"email": "email", "password": "password"}: value: 'roleId' is a required property
readme_3 POST /users: body {"email": "email", "password": "password"}: value: 'roleId' is a required property
readme_4 POST /users: body {"email": "email", "password": "password"}: value: 'roleId' is a required property
```

crozier's tree (exit 0):

```text
5 worked-call requests validate against their full schema, 0 unsatisfiable ones are rejected
```

## Scope

The rule (`src/departures/required_override.rs`) reads the overridden names off
the source document and accounts for those arguments alone: the signature
line, the docstring row, the forwarding keyword, the worked call's argument and
the `reference.md` parameter block. Its unit tests refuse another argument made
required, another changed row, and a property the inline member only adds; the
journey `an_inline_members_required_override_stays_required_as_a_catalogued_departure`
shows an unrelated difference in the same files still mismatching.

The committed measurement for #1057 is `docs/fern-measurements/worked-examples/inline-required-override/`: the certified pair's tree in both enum modes (Fern CLI 5.216.0, fern-python-sdk 5.42.0), held whole by the `worked_examples` journey of that case and recorded in the departures ledger.

## Byte-match ledger gaps it closes at the certified pair

Closeout re-took each gap below on crozier at `e6dedc24d9` (`cargo build
--release`) against the certified-tree store's Fern tree at Fern CLI 5.216.0 /
fern-python-sdk 5.42.0, from a scratch directory outside the checkout whose
`crozier.yml` names the retained document and whose `reference.command` copies
the stored tree: `crozier compare crozier.yml --diff-dir diffs --json
report.json`. Each mode now matches, and this departure accounts for the lines
that differed ([the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)).

| gap | document | mode | exit | files compared | differing | this departure's occurrences |
| --- | --- | --- | --- | --- | --- | --- |
| `output:e69dca9a046e/allof-inline-required-override` | entity-manager (`e69dca9a046e`) | python-enums | 0 | 132 | 0 | 5 (reference.md:743, src/fern/user/client.py:74, src/fern/user/client.py:341, src/fern/user/raw_client.py:87, …) |
| `output:e69dca9a046e/allof-inline-required-override` | entity-manager (`e69dca9a046e`) | literals | 0 | 131 | 0 | 5 (reference.md:743, src/fern/user/client.py:74, src/fern/user/client.py:341, src/fern/user/raw_client.py:87, …) |
