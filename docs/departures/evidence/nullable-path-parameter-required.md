# `nullable-path-parameter-required`

**Kind:** `usefulness`. The certified-pair gap ledger assessed this row `crozier-more-useful`, and the planner's ruling for that ledger is that such rows become catalogued departures, crozier's output kept. The ledger row is
`output:420b57f808e9/nullable-path-param-optional`.

## The shape

corax's terraform provider document (witness `420b57f808e9…`,
`bjarkehs/terraform-provider-corax/internal/generated/api/openapi.yaml`)
declares `GET /v1/capability-evaluations/{evaluation_id}/executions` with a
required path parameter `evaluation_id` whose schema is
`{format: uuid, nullable: true, type: string}`. the certified pair (Fern CLI 5.216.0, `fernapi/fern-python-sdk` 5.42.0) annotates the argument
`typing.Optional[str]`, positional and with no default; crozier annotates it
`str`, as every other required path parameter.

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

Before the entry, the comparison reported, in `capability_evaluations/client.py`
and `raw_client.py` (sync and async, signature and docstring) and `reference.md`:

```text
-         evaluation_id: typing.Optional[str],
+         evaluation_id: str,
-         evaluation_id : typing.Optional[str]
+         evaluation_id : str
- **evaluation_id:** `typing.Optional[str]`
+ **evaluation_id:** `str`
```

With the entry, every one of those lines is reported as
`nullable-path-parameter-required` (`reference.md:6363`,
`src/fern/capability_evaluations/client.py:548`, `:562`, `:1361`, `:1375`,
`raw_client.py:733`, `:747`, `:1718`, `:1732`), and the comparison's remaining
differences are other ledger rows (the `Capability_Id` alias name and the
documented examples): `Totals: 0 matched, 1 mismatched, 0 could not check`.

## Why crozier's is kept

A path segment cannot be null. The generated client formats the argument into
the URL with `encode_path_param`, so `None` is sent as the literal text `None`;
the `Optional` annotation invites a call the API cannot serve. crozier's `str`
annotation tells a type checker to reject it.

## The parity rule

`kept_types::nullable_path_parameter_required` accepts an aligned line pair in
a `client.py`/`raw_client.py` signature (`<name>: <type>,`, no default) or
docstring (`<name> : <type>`), or a `reference.md` parameter row, where Fern's
annotation is crozier's wrapped in `typing.Optional[...]` and every other byte
is the same, when the parsed source document declares a required path
parameter of that argument name whose own inline schema (no `$ref`, no union)
says `nullable: true` or lists `null` in its type. A signature Fern wraps over
more lines than crozier's is not accepted. Its unit test is
`nullable_path_parameter_required_admits_only_the_optional_wrapper`; the
end-to-end journey is
`gap_ledger_departures_c2::a_nullable_path_parameter_stays_required_as_a_catalogued_departure`
in `crates/crozier-e2e/tests/e2e/gap_ledger_departures_c2.rs`, which also
shows the same lines unexplained once the parameter is not nullable.
