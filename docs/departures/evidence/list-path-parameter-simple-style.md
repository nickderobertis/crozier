# A list path parameter is sent as the text of a Python list

The document's `getBerths` path parameter `ids` is an array of integers, in the default `simple` style.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `core/jsonable_encoder.py` `encode_path_param` writes `str(jsonable_encoder(obj))`, `[4, 8, 15]`. crozier's joins a list's items with commas, `4,8,15` (`_simple_style_items`), as `quote_path_param` does for each percent-encoded item. The rule `list_path_parameter_simple_style` accounts for that one region of `core/jsonable_encoder.py`.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: list path parameter: '/berths/[4,%208,%2015]'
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
rejected `output:5ea2e1160610/list-path-param-str-serialized` (daniweb-connect, 12 calls). Its row reads `path id.0 must be integer (sent /apps/[1])`.
