# `example-contradicted-union-variant`

**Kind:** `fern-defect`. Measured by the certified-pair gap ledger
(`example-value:84d010e463ca/oneof-declared-example-variant-choice`; manager
ruling g3).

## The document

The cached witness `84d010e463ca…` is NGINX Controller's API Management
document (OpenAPI 3.0.0). `POST`/`PUT .../apps/{appName}/components[/{componentName}]`
take a `Component` body whose `desiredState` is
`ComponentDesiredState`, an undiscriminated union:

```json
{"oneOf": [{"$ref": "#/components/schemas/ComponentWebDesiredState"},
           {"$ref": "#/components/schemas/ComponentTcpUdpDesiredState"}]}
```

Each alternative is an `allOf` of `ComponentStateCommon` and an object listing
its required properties. Merged through those `allOf` members:

| alternative | required | missing from the example |
|---|---|---|
| `ComponentTcpUdpDesiredState` | `backend`, `componentType`, `ingress` | `componentType` |
| `ComponentWebDesiredState` | `backend`, `ingress` | none |

The request body's declared example, `#/components/examples/ComponentRequest`,
gives `desiredState` the keys `backend`, `ingress`, `publishedApiRefs` and
`security`, and no `componentType`.

## What the certified pair writes

The pair is Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0. Its
`reference.md` and `src/fern/components/client.py` docstrings construct the
TCP/UDP alternative, inventing the discriminating value the example omits:

```python
    desired_state=ComponentTcpUdpDesiredState(
        component_type=ComponentTcpUdpDesiredStateComponentType.TCPUDP,
        ingress=ComponentIngressCommon(
        ...
        backend=TcpUdpBackend(
```

Validating the declared `desiredState` with the pair's own pydantic models
(pydantic 2.14.4) gives:

```text
ComponentTcpUdpDesiredState fails: 1 validation error for ComponentTcpUdpDesiredState
  componentType
    Field required [type=missing, ...]
ComponentWebDesiredState validates
```

So the pair documents the request as the one shape the document's own example
rules out.

## What crozier writes

`desired_state=ComponentWebDesiredState(ingress=ComponentWebIngress(...),
backend=WebBackend())`, with that alternative's imports. That is the
alternative the declared value satisfies, and the call binds.

## The same defect in a list's items

The cached witness `2388cbc096b2…` (gap
`example-value:2388cbc096b2/anyof-flow-item-member-choice`) types
`WorkflowDefinition.flow` as an array whose items are `anyOf [Section, Step]`.
`Section` requires `name`, `order`, `type` and `steps`; `Step` requires
`name`, `order` and `type`. The request body's declared example gives `flow`
two items. The second (`name: Print and send catalog`, `type: STEP`,
`assignedTo`) declares no `steps`, so it fails `Section` and satisfies `Step`.
The pair's README, `reference.md` and workflows docstrings construct it as
`Section(...)` and invent the missing list, `steps=[Step(name="name",
order=1.1, type=ItemType.STEP)]`. crozier constructs `Step(...)` with the
item's declared fields.

## The parity rule

`src/departures/example_variant.rs` first collects, from the source document,
every (property, contradicted class, fitted class) triple: a property whose
undiscriminated `oneOf`/`anyOf` (or whose array items') lists component
`$ref`s, and a declared object value for it (or for one of its items) (any `components.examples` entry or request media `example` /
`examples`, at any depth) that lacks a property of one alternative's merged
`required` list and holds every property of another's.

It then claims, in an example file:

- the whole constructor `<kw>=<Contradicted>(` … `)` on Fern's side paired,
  in the same differing run, with `<kw>=<Fitted>(` … `)` on crozier's at the
  same indent, where `<kw>` names the property; for a list item, the bare
  `<Contradicted>(` and `<Fitted>(` inside the property's `<kw>=[` list; then
- once no such argument differs, a run of differing lines made only of import
  lines (`from … import …`, or a parenthesised list's `Name,`, or the lone `)`
  closing a `from … import (` the same run opens), and only in a file whose
  Fern side still constructs a contradicted alternative.

It refuses the reverse switch, any other class, the same item switch under
another list's keyword, and an import difference in a file with no
contradicted alternative. Its unit tests are in that module; the
`crozier compare` journey is in
`crates/crozier-e2e/tests/e2e/invalid_example_compare.rs`.

## A member whose required enum the example omits

PandaDoc's section upload (sha256 prefix `c5c97a55`) declares its recipients as items
such as `{role: Client, email: client@pandadoc.com}`, typed by a union of
`CreateDocumentRecipient` and `CreateDocumentRecipientGroup`. The stored tree (the
certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) constructs the group,
inventing its `name` and its `type`. Validated with `jsonschema` 4 against each
component of the document:

```text
CreateDocumentRecipient       {role, email}  valid
CreateDocumentRecipientGroup  {role, email}  'name' is a required property; 'type' is a required property
```

crozier's `CreateDocumentRecipient(role="Client", email="client@pandadoc.com")` is the
item the document declares.

The journey
`comparison_rules::a_union_with_a_discriminator_still_constructs_the_member_its_example_fits`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:c5c97a55b982/union-example-heuristic-required-enum`.
