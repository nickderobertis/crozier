# `sibling-bound-variant-value`

**Kind:** `fern-defect`. Found by full request validation of the
qredence-fleet-rlm golden (`settings.update_settings_policy`, gap
`example-value:1b408ec81711/policy-patch-placeholders`).

## The document

`SettingsPolicyPatchRequest` is an object whose `oneOf` arms restate some of
its sibling `properties` with no type:

```yaml
SettingsPolicyPatchRequest:
  oneOf:
  - properties:
      scope: {not: {type: 'null'}}
      path: {not: {type: 'null'}}
      value: {not: {type: 'null'}}
    required: [revision, scope, path, value]
  # ... two more arms
  properties:
    revision: {type: string, pattern: '^[0-9a-f]{64}$'}
    scope:
      anyOf:
      - {type: string, minLength: 1, maxLength: 128, pattern: '^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$'}
      - {type: 'null'}
    path:
      anyOf:
      - {type: string, minLength: 1, maxLength: 128, pattern: '^[a-z][a-z0-9_.]*$'}
      - {type: 'null'}
  additionalProperties: false
  type: object
```

## What the certified pair writes

It hoists the first arm as `SettingsPolicyPatchRequestPath` with `scope`,
`path` and `value` typed `typing.Any`, and its worked call passes
`scope={"key": "value"}, path={"key": "value"}`. A validator checks the body
against the sibling declarations too. Against a Prism 5.14.2 mock of the
document, the pair's values with the `revision` the variant cannot carry
added:

```text
422 Unprocessable Entity
sl-violations: [{"location":["request","body","scope"],"code":"type","message":"Request body property scope must be string"}, ...]
```

## What crozier writes

The same `typing.Any` fields, with `scope="scope", path="path"`: the wire
name, as the pair names a string field, written only where the declaration's
own keywords accept it. Where they reject it (`code: anyOf [{type: string,
pattern: '^[0-9]+$'}, null]`), the value those keywords are satisfied by
(`code="0"`), never the placeholder they also reject. Against
the same mock, crozier's values with `revision` added return `200 OK`.

`revision` itself is a requirement the variant does not declare. That is the
known Fern bug user ruling u1 matches, so crozier does not add it.

The cases are `a_restated_property_passes_the_value_its_sibling_declaration_takes`
in `src/departures/sibling_bound.rs` and the journey
`gap_ledger_examples::a_typeless_restated_property_passes_a_value_its_sibling_declaration_accepts`,
whose full-schema twin sends each worked call through the generated SDK and
validates the request against the whole schema.
