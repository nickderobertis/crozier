# A boolean header goes onto the wire as Python's `True`

The document's `X-Harbour-Request` header, `type: boolean`, rides every operation, so both sides promote it to the client constructor; `findBerths` also takes its own boolean `X-Dry-Run`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `core/client_wrapper.py` writes `headers["X-Harbour-Request"] = str(self._harbour_request)` and its `raw_client.py` `"X-Dry-Run": str(dry_run) if dry_run is not None else None`. crozier writes `str(...).lower()` on both lines, which the rule `boolean_header_wire_text` in `src/departures/wire_serialization.rs` pairs with Fern's.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: client boolean header: {... 'x-harbour-request': 'True', ...}
wire-serialization: operation boolean header: {... 'x-dry-run': 'False'}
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
rejected `output:0c8259f6f991/ocs-apirequest-header-python-bool` (remeasured-arawa-workspace-0c8259f6, 15 calls: `header ocs-apirequest must be boolean (sent "True")`). A request whose boolean header reads `true` passes, and one reading `True` gets 422 `Request header parameter x-flag must be boolean` (probe document with a required `X-Flag: {type: boolean}` header, hand-made requests with `curl`).
