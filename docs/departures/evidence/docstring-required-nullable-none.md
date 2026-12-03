# `docstring-required-nullable-none`

**Kind:** `fern-defect`. Found by full-schema validation of the worked calls
the example-value journeys generate (manager ruling `a10`).

## What the certified pair writes

osparc-simcore-webserver's `UserAccountRestPreRegister` (OpenAPI 3.1.0)
requires `phone`, declared `anyOf: [{$ref: PhoneNumberStr}, {type: 'null'}]`.
The generated signature types `phone` optional. The pair's golden
(`tests/fixtures/osparc-simcore-webserver/expected/`, Fern CLI 5.216.0 /
fern-python-sdk 5.42.0) passes `phone=None` in `reference.md`, but its
`users/client.py` docstring call of `pre_register_user_account` leaves `phone`
out, so the body that call sends lacks the required property.

Validated with jsonschema 4.26.0 (Draft 2020-12, the source document
registered as one resource) against
`#/components/schemas/UserAccountRestPreRegister`, using the body each
docstring call sends:

```text
$ python ev.py tests/fixtures/corpus-sources/osparc-simcore-webserver/openapi.json
fern docstring rejected: 'phone' is a required property
crozier docstring accepted
```

`ev.py` builds the docstring's body `{"firstName": "firstName", …,
"country": "country"}`, then the same body with `"phone": null`, and prints
`best_match` of each one's errors.

## What crozier writes

The docstring call passes `phone=None`, as `reference.md` does. The same holds
for a typeless property the schema makes nullable (`expected: {nullable:
true}`).

The rule's cases are `a_required_nullable_property_is_passed_none_in_the_docstring`
in `src/departures/required_nullable.rs`. The journey
`gap_ledger_examples::a_string_item_of_an_object_list_and_a_nullable_unknown_take_the_pair_s_values`
asserts the docstring line. Its full-schema twin sends every worked call
through the generated SDK and validates each request against the whole schema.
