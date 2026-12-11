# An object field of a urlencoded body is sent as its Python repr

The document's `startCampaign` body is `application/x-www-form-urlencoded` with an object field `crew` (`Crew`: a string `captain`, a list `roster` and an object `quarters`) and no `encoding`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's runtime hands the encoded object to httpx, which writes its Python repr. OpenAPI's default for a form field declaring no `encoding` is style `form` with `explode`, so crozier's `core/http_client.py` (`_explode_form_objects`, called where a urlencoded body's data is prepared) makes each property a field of its own and writes a property holding an object or a list, which form style leaves undefined, as its JSON text. Manager ruling a2 chose this encoding over deepObject or JSON text. The rule `form_object_field_exploded` accounts for that one region of `core/http_client.py` and the `json` import it needs.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: object form field: {'name': ['spring'], 'crew': ["{'captain': 'ada', 'roster': ['bo', 'cy'], 'quarters': {'deck': 3}}"]}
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
rejected `output:6a22f318010b/form-object-field-python-repr` (laposta, 1 call: `list_ids must be object`) and `output:c2dba85d94e7/form-object-field-python-repr` (mosip-esignet, 1 call: `claims must be object`). Prism deserializes no urlencoded object property whose `encoding` declares no `style` (`deserializeFormBody`, `@stoplight/prism-http/dist/validator/validators/body.js`), so it rejects every encoding of one. Probed with hand-made requests against a document with an object property `claims`: the flattened `latitude=1&longitude=2` gets 422 `must have required property 'claims'`, the JSON text `claims={...}` gets 422 `Request body property claims must be object`, and deepObject `claims[latitude]=1` gets 422 `must have required property 'claims'`. Manager ruling a2 records Prism's rejection of the corrected request as Prism's limitation.

Closeout re-took it on crozier at `e6dedc24d9` (`cargo build --release`) with
the committed sweep, `tools/request-validation/sweep.py --goldens all --modes
registered --mock-security stripped` (Prism 5.14.2; [the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)):
laposta's `POST /campaign` is still rejected once per mode, now with `Request
body must have required property 'list_ids'`: the flattened request this
departure sends, which the probe above shows Prism rejects whatever the
encoding (manager ruling a2). No call is rejected for the Python repr, so
`output:6a22f318010b/form-object-field-python-repr` reads
`finished_rejected` 0.
