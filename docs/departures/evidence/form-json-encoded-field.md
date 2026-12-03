# A urlencoded field declared `application/json` is sent repeated or as a Python repr

The document's `setFlags` body is `application/x-www-form-urlencoded` with an `encoding` declaring `contentType: application/json` for its `messages` (an array of integers) and `settings` (an object) fields.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's request call passes `"messages": messages` and `"settings": convert_and_respect_annotation_metadata(object_=settings, ...)` into `data={...}`, so httpx repeats the list per item and writes the object's Python repr. crozier passes each as JSON text, `json.dumps(jsonable_encoder(...))`; the rule `form_json_encoded_field` pairs each `data={...}` block with Fern's, and `form_json_encoded_field_import` accounts for the `json` and `jsonable_encoder` imports a file needs only for them.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: JSON-encoded form fields: {'messages': ['4', '8', '15'], 'op': ['add'], 'settings': ["{'mute': True}"]}
```

crozier's SDK before this departure (crozier `main` `99b13e932e`) sends the
same request under both majors. With the departure, the check holds and the
script prints `wire-serialization: ok` under both majors:
`sdk_env_requests_reach_the_wire_as_their_schemas_declare` in
`crates/crozier-e2e/tests/e2e/wire_serialization.rs` (run by `just
test-sdk-env`), which generates the document and runs the script under each
Pydantic major.

## Prism

The spike's full request validation of the registered goldens (Prism 5.14.2)
rejected `output:486c52ec40e7/form-json-encoded-field` (zulip, 17 calls), `output:cffb1099324c/form-json-encoded-field` (zulip-jentic, 14) and `output:e7f6eb40cfb6/form-json-encoded-field` (zulip-jentic-entry, 14), each `body.messages must be array`. Prism decodes no urlencoded property by its declared content type: `deserializeFormBody` in `@stoplight/prism-http/dist/validator/validators/body.js` deserializes a property only where its `encoding` declares a `style`, and never parses JSON. Probed with hand-made requests against a document declaring `messages: {contentType: application/json}`, both `messages=[4,8,15]` (the JSON text) and `messages=4&messages=8` get 422 `Request body property messages must be array`. Prism therefore rejects the corrected request too; manager ruling a2 records that as Prism's limitation, not a wire-serialization cause.
