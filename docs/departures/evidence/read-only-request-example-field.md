# `read-only-request-example-field`

**Kind:** `usefulness`. Measured by the certified-pair gap ledger
(`example-value:898b849bffad/readonly-property-in-declared-request-example`),
classified crozier-more-useful.

## The document

The cached witness `898b849bffad…` is Bosch Rexroth ctrlX's network
interfaces API (OpenAPI 3.0.0). `POST /interfaces` (`createInterface`) takes a
body typed `OneOfInterface`, an undiscriminated
`oneOf [Interface, VlanInterface]`, and declares the named example
`#/components/examples/interfaceRequest`:

```json
{"value": {"name": "bridge0", "kind": "bridge", "link": true}}
```

`Interface.properties.link` is server-populated:

```json
{"description": "Boolean that describes the current link status of an interface",
 "example": true, "readOnly": true, "type": "boolean"}
```

## What the certified pair writes

The pair is Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0. Its
README.md, `reference.md` and `src/fern/interfaces/client.py` docstrings (sync
and async) pass the read-only link status in the request:

```python
client.interfaces.create_interface(
    request=Interface(
        name="bridge0",
        link=True,
        kind=Kinds.BRIDGE,
    ),
)
```

## What crozier writes

The same call without `link=True`. crozier leaves a `readOnly` property out of
every request example. The pair does the same where the body is a model or an
array of union items (`emit.rs`' `request_examples_omit_read_only_model_fields`
and `request_examples_omit_read_only_hoisted_and_union_fields`), so this
union-body example is the pair's outlier. The SDK model keeps the field for
responses either way.

## The parity rule

`src/departures/read_only.rs` records, for each class a worked call can build,
the wire names its schema declares `readOnly: true`, itself or through the schema
a property's `$ref` names: a component's own properties, those of its `$ref` and
`allOf` parents, and for a union's variant wrapper (`Union_Tag`) those of the
union and the variant. In a worked example it claims a run of lines that only
Fern's side holds (nothing inserted beside it) and that is exactly one keyword
argument, passed to a call of such a class (`request=Interface(`), naming one of
that class's own read-only properties: one `<kw>=…,` line, or a value opened on
its first line whose later lines sit deeper until the line closing it.

Any other argument, and a read-only value crozier writes differently, are
refused. So is an argument of a client method, or of another class, that only
shares the name: until 2026-12-31 the rule read the name alone, and explained an
optional query list `id` of two documents as read-only
([`minimal-worked-call-optional-parameter`](minimal-worked-call-optional-parameter.md)
is its departure). The module's unit tests and
`comparison_rules::a_read_only_field_is_excused_only_inside_the_model_that_declares_it`
hold both halves.
