# A required `type: null` JSON body is not sent

The document's `cancelSignal` takes a required `application/json` body whose schema is `type: null`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's method takes `request: typing.Optional[Nothing] = None` and sends `json=request`, so the request carries no body and no content type. crozier's call sends `content=b"null"` with `"content-type": "application/json"` in its `headers`; the signature is unchanged. The rule `required_null_json_body` pairs the `content` line with Fern's `json=request,`, and `required_null_json_body_header` accounts for the header lines.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: required null JSON body: (None, b'')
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
rejected `output:32a44711edc4/null-body-not-sent` (marimo-plugins, 4 calls: `Body parameter is required`). Prism reads a JSON `null` body as absent: a hand-made `PUT` with `Content-Type: application/json` and the body `null` gets 422 `Body parameter is required`, as an empty one does. Manager ruling a2 records Prism's rejection of the corrected request as Prism's limitation.
