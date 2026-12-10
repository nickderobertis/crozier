# Nested discriminator flat wire

The independently authored [patisserie document](../../fern-measurements/examples/nested-discriminator-wire/openapi.yml)
maps `Pastry.kind=tart` to `TartOrder`, itself discriminated by `crust`.
Fern CLI 5.163.1 with fern-python-sdk 5.41.3 emits `Pastry_Tart(value:
TartOrder, kind="tart")`. Those public names, fields and constructors remain
unchanged in crozier.

The [certified reference and reproduction](../../fern-measurements/examples/nested-discriminator-wire/README.md)
show Fern emitting `{"kind":"tart","value":{"kind":"tart","crust":"shortcrust","fruit":"pear"}}`.
That fails the document's schema: the outer union requires the inner object's
properties at the same level. Fern rejects the valid provider payload
`{"kind":"tart","crust":"shortcrust","fruit":"pear"}` because `value` is
missing. Its README and reference examples contain the invalid Python `tart=,`.
Both wire failures also reproduce with Pydantic 1.10.26 (whose default JSON
output additionally omits the unset outer tag); the original committed
runtime measurement uses Pydantic 2.14.1.

Crozier preserves the wrapper's Python interface, validates a flat input through
its inner union, and serializes its inner fields alongside the outer tag. The
outer tag wins when the inner model also declares that property. Explicit
`value=` construction and wrapped inputs remain accepted. Other union shapes
receive no adapters. That includes an inner union tagged by the outer union's
own property, which keeps Fern's wrapped wire as
[a suspected limitation](../../fern-limitations.md#a-same-property-nested-union-keeps-ferns-wrapped-wire--a-suspected-defect-not-yet-shown-failing). The README and reference construct the inner variant using
`value=TartOrder_Shortcrust(...)`.

Run the generated SDK journey with:

```sh
just nx run nested-discriminator-runtime:test
```

The journey generates from the canonical document in normal and `--fern-strict`
modes and runs the real SDK under Pydantic 1.10.26 and 2.14.1 on Python 3.11.
It checks both inner variants, an open inner payload with its own `value` key,
and a derived document whose inner discriminator itself is named `value`, the public fields and constructor parameters,
model dict/JSON output, schema validation, flat parsing, malformed-input
rejection, sync and async HTTP request/response handling against a real loopback server with malformed-response
recovery, and compilation and construction of both README examples. Its
[script](../../../tests/nested-discriminator/runtime/wire.py)
also fails against the certified reference at the flat serialization assertion;
this was checked with both majors before accepting the repaired output.

The offline golden journey compares this fixture through the shared departure
engine and ledger. The rule admits only the added wrapper adapters and the
repaired example constructs and imports; all other text must match Fern.

## A nullable tagged member (#1059)

Measured at the current certified pair, Fern CLI 5.216.0 /
`fernapi/fern-python-sdk` 5.42.0. OGC Moving Features' `crs` is `oneOf` the
`namedCRS` and `linkedCRS` objects, each tagged by a one-value `type` and each
`nullable: true`; `trs` holds one such member inline. The pair's `Crs_Name` is
`value: typing.Optional[NamedCrs] = None` beside the tag, and `NamedCrs` keeps
`type: NamedCrsType`. crozier keeps both and adds the adapters. Through each
tree's own `jsonable_encoder` and `parse_obj_as`, under Pydantic 1.10.26 and
2.14.1 alike, the pair's tree for the document:

```text
sent:   {"type": "Name", "value": {"properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}, "type": "Name"}}
parsed: Crs_Name value = None
```

and crozier's:

```text
sent:   {"properties": {"name": "urn:ogc:def:crs:OGC:1.3:CRS84"}, "type": "Name"}
parsed: Crs_Name value = NamedCrs(type=<NamedCrsType.NAME: 'Name'>, properties=NamedCrsProperties(name='urn:ogc:def…
```

The pair's request nests the member under `value`, which `namedCRS` (requiring
`properties`) rejects, and a valid response parses into a wrapper that has
dropped its payload. The pair also generated the crozier-authored
[`output_nullable_tagged_members.yml`](../../../crates/crozier-e2e/tests/e2e/output_nullable_tagged_members.yml)
through `tools/fern-goldens/fern-references.py generate departure-evidence`;
`crozier compare` against that tree matches with `nested-discriminator-flat-wire`
on `crs.py` and `trs.py`, and against the Moving Features certified tree in
both enum modes. `sdk_env_nullable_tagged_members_send_and_parse_a_flat_object`
(`crates/crozier-e2e/tests/e2e/naming_acceptance.rs`) drives construction,
schema validation of the request (jsonschema 4.26.0) and response parsing
through the generated client under both Pydantic majors and enum modes. A
wrapper built from the tag alone holds no value and sends the tag alone; only
a member the document lets be `null`, in a union with no written
discriminator, is held this way
(`a_nullable_member_of_an_inferred_union_is_held_whole_and_keeps_its_tag` in
`src/ir.rs`).

The committed measurement for #1059 is `docs/fern-measurements/worked-examples/nullable-tagged-members/`: the certified pair's tree in both enum modes (Fern CLI 5.216.0, fern-python-sdk 5.42.0), held whole by the `worked_examples` journey of that case and recorded in the departures ledger.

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
| `output:13674fa8b33c/nullable-member-discriminated-wrapper` | OGC API - Moving Features Part 1 Core (`13674fa8b33c`) | python-enums | 0 | 123 | 0 | 2 (src/fern/types/crs.py:1, src/fern/types/trs.py:1) |
| `output:13674fa8b33c/nullable-member-discriminated-wrapper` | OGC API - Moving Features Part 1 Core (`13674fa8b33c`) | literals | 0 | 122 | 0 | 2 (src/fern/types/crs.py:1, src/fern/types/trs.py:1) |
