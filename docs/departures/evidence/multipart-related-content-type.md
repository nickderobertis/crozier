# A `multipart/related` body is sent as `multipart/form-data`

The document's `createContext` body is declared only as `multipart/related`, with a JSON part `jsonData` and a binary part `binaryData`; its `uploadLog` body, `multipart/form-data`, is the control, which both sides send as `multipart/form-data` (the journey's `multipart/form-data body` check holds on the pair's tree and on crozier's).

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's request call sends the parts with `files={...}` and `force_multipart=True`, which httpx encodes as `multipart/form-data`. crozier's call adds `"content-type": "multipart/related"` to its `headers`, and its `core/http_client.py` (`_multipart_related`, called in the sync and async `request` and `stream`) encodes the same parts under `multipart/related; boundary=<boundary>`. The rule `multipart_related_runtime` accounts for that region of `core/http_client.py`, and `multipart_related_header` for the header lines.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: multipart/related body: ('multipart/form-data; boundary=...', {'jsonData': ('application/json', b'{"latitude": 1.5, "longitude": 2.5}'), 'binaryData': ('application/octet-stream', b'\x01\x02')})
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
rejected `output:99913b59c5d1/multipart-related-sent-as-form-data` (free5gc-pdu-session, 1 call) and `output:aca024baae23/multipart-related-sent-as-form-data` (free5gc-namf-communication, 1 call). Its rows read `415 Supported content types: multipart/related`. Prism parses only `multipart/form-data` and urlencoded bodies (`deserializeAndValidate`, `@stoplight/prism-http/dist/validator/validators/body.js`), so a correct `multipart/related; boundary=...` request against a probe document declaring `jsonData`/`binaryData` moves from 415 to 422 `Request body must be object`. Manager ruling a2 records that as Prism's limitation.

Closeout re-took it on crozier at `e6dedc24d9` (`cargo build --release`) with
the committed sweep, `tools/request-validation/sweep.py --goldens all --modes
registered --mock-security stripped` (Prism 5.14.2; [the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)):
`output:99913b59c5d1/multipart-related-sent-as-form-data` (`POST
/sm-contexts`) and `output:aca024baae23/multipart-related-sent-as-form-data`
(`PUT /ue-contexts/{ueContextId}`) each get one rejection, `422 Request body
must be object`, not the `415` the gap recorded. That is the probe's result
for a correct `multipart/related` request, so neither call is rejected for the
gap's cause and both read `finished_rejected` 0.
