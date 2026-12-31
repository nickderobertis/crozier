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

### A form body

A URL-encoded or multipart form is the same case. GlitchTip's
`POST /api/embed/error-page/` (`e5477342e0d2`, OpenAPI 3.0.3) takes an
`application/x-www-form-urlencoded` body whose `name`, `email` and `comments`
are each `type: string, nullable: true` and all in `required`. The pair's stored
trees, in both enum modes, pass
`apps_event_ingest_embed_api_submit_embed_error_page_request_name=None`,
`..._request_email=None` and `comments=None` in `reference.md`, and none of the
three in the `src/fern/client.py` docstring.

Validated with jsonschema 4.26.0 against the operation's own form schema, with
`nullable: true` read as OpenAPI 3.0 defines it (null beside the declared type):

```text
fern docstring rejected: 'name' is a required property; 'email' is a required property; 'comments' is a required property
crozier docstring accepted
```

Both calls were also made through the pair's own `literals` SDK over an
`httpx.MockTransport`. The body each one sends:

```text
fern docstring    b''
crozier docstring b'name=&email=&comments='
```

A form property whose name a query parameter already has is passed under its
prefixed argument (`<request>_request_name`), which the rule reads as the
property `name`. The case is
`a_required_nullable_property_is_passed_none_in_the_docstring`, and the journey
is `spec_pool_example_calls::a_required_nullable_enum_or_form_field_is_none`.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:e5477342e0d2/form-required-nullable-none`.

Where the argument belongs to a constructor Fern writes on one line, the
added `content=None,` keeps ruff's magic trailing comma, so crozier writes
the constructor exploded. In the witness 37659aafcad6 (both enum modes),
Fern writes `messages=[AgentsCompletionRequestMessagesItem_User()],` and
crozier writes `messages=[`, `AgentsCompletionRequestMessagesItem_User(`,
`content=None,`, `)`, `],`. Those lines, without `content=None,`, read as
Fern's line once whitespace and trailing commas are set aside. The rule
claims that block, from the line opening the bracket to the line closing it,
as one region.

Across the 73 cause witnesses (both enum modes, 142 of 144 compares
matched; the other two are 68028386d898's `reference.md` field order, a
residual this departure does not touch), the departure is applied in these
files, each in both modes, with the count of lines it claims per mode:

| Witness | File | Lines |
|---|---|---|
| 062746a4d99e | `src/fern/ocr/client.py` | 2 |
| 2d86ea520482 | `src/fern/v2/client.py` | 2 |
| 362dc67a9918 | `src/fern/workspaces/client.py` | 2 |
| 37659aafcad6 | `src/fern/agents/client.py` | 2 |
| 37659aafcad6 | `src/fern/chat/client.py` | 2 |
| 37659aafcad6 | `src/fern/ocr/client.py` | 2 |
| 430e7085ab70 | `src/fern/ocr/client.py` | 2 |
| 7924e56fa847 | `src/fern/flows/client.py` | 4 |
| 817aa4025119 | `src/fern/agents/client.py` | 2 |
| 817aa4025119 | `src/fern/chat/client.py` | 2 |
| 817aa4025119 | `src/fern/ocr/client.py` | 2 |
| 9b98fc3c14e6 | `src/fern/skill/client.py` | 10 |
| 9b98fc3c14e6 | `src/fern/source_ingestion/client.py` | 4 |
| b345018ddbe5 | `src/fern/deployments/client.py` | 2 |
| b345018ddbe5 | `src/fern/projects/client.py` | 8 |
| f08478d34372 | `src/fern/agents/client.py` | 2 |
| f08478d34372 | `src/fern/chat/client.py` | 2 |
| f08478d34372 | `src/fern/ocr/client.py` | 2 |

The rule's cases are `a_required_nullable_property_is_passed_none_in_the_docstring`
and `a_none_argument_exploding_its_constructor_is_the_departure_too`
in `src/departures/required_nullable.rs`. The journey
`gap_ledger_examples::a_string_item_of_an_object_list_and_a_nullable_unknown_take_the_pair_s_values`
asserts the docstring line. Its full-schema twin sends every worked call
through the generated SDK and validates each request against the whole schema.

## A property that can only be null

An authority-binding document (sha256 prefix `ba0847aa`, OpenAPI 3.1) requires
`priorCheckpoint` and `nextPhaseIndex`, each `{type: 'null'}` in some alternatives. The
stored tree (the certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0) leaves them
out of the worked call, which the schema refuses for the missing required property; null
is the only value it admits, and crozier passes `None`.

The journey `comparison_rules::a_null_only_required_property_is_passed_none` holds the
rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:ba0847aa7946/null-only-required-field-none`.
