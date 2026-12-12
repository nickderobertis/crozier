# A wildcard binary body is sent as a JSON string under the JSON alternative

The document's `create_widget` offers `*/*` over `FileContent`
(`{type: string, format: binary}`) and then `application/vnd.create+json`
over the `CreateWidget` object; its method takes `request: FileContent`, bytes.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`sdk_runtime_wildcard_binary.yml`](../../../crates/crozier-e2e/tests/e2e/sdk_runtime_wildcard_binary.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `widgets/raw_client.py` sends the bytes as `json=request`. crozier
sends `content=request` with `headers={"content-type": "*/*"}`, the media type
the argument's type was read from; the signature and every other line are the
pair's. The rule `wildcard_binary_transport` in `src/departures/sdk_runtime.rs`
pairs the transport line and `wildcard_binary_header` accounts for the header
block, only where the source document declares such a body. A
`crozier compare` of crozier's output against the pair's tree is `matched`.

## The run

`crates/crozier-e2e/tests/e2e/sdk_runtime_wire.py JOURNEY SDK_SRC` calls the
generated sync client over real HTTP, to a server it runs on a free local port,
and checks the raw request it receives, under `uv run --no-project --python 3.11
--with pydantic==<v> --with httpx==0.28.1 --with typing_extensions==4.16.0`.
Against the pair's tree, the `wildcard-binary` journey fails under Pydantic
1.10.26 and 2.14.1 alike (exit 1): the server receives base64 text as a JSON
string, under `application/json`, whose alternative's object schema rejects it.

```text
wildcard-binary: the body is the raw bytes: b'"iVBORw0KAHJhdw=="'
```

crozier's SDK before this departure (crozier `main` `7ebfe02f8a`) sends the same
request; the whole-request validator pinned it as `POST /create`'s
`is not of type 'object'` on `binary_request_media_types_are_preserved`. With
the departure the journey prints `wildcard-binary: ok` under both majors: the
body is the caller's bytes under `*/*`
(`sdk_env_wildcard_binary_bodies_send_raw_bytes` in
`crates/crozier-e2e/tests/e2e/sdk_runtime.rs`, run by `just test-sdk-env`).
