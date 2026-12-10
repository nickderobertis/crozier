# A model with a field named `root` is sent as that field's value

The document's `registerFleet` body holds a list of `Manifest`, an object with a string property `root` beside an integer `tonnage`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `core/jsonable_encoder.py` unwraps the `root` key of any model's dict, as if every model holding one were a Pydantic v2 `RootModel`. crozier's leaves the model whole: a v1 custom-root model still unwraps `__root__`, and a v2 `RootModel`'s `dict()` already is its root, measured in both majors (`{'a': 'b'}` for a `UniversalRootModel` holding `{"a": "b"}`). The rule `root_field_model_wire_object` accounts for that one region of `core/jsonable_encoder.py`.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: model with a root field: b'{"manifests":["east"]}'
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
rejected `output:6024a778ac86/root-field-model-unwrapped` (maif.local-otoroshi, 2 calls). Its row reads `serviceDescriptors.0 must be object`.

Closeout re-took it on crozier at `e6dedc24d9` (`cargo build --release`) with
the committed sweep, `tools/request-validation/sweep.py --goldens all --modes
registered --mock-security stripped` (Prism 5.14.2; [the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)):
`output:6024a778ac86/root-field-model-unwrapped`'s operations, `POST
/api/import` and `POST /api/otoroshi.json`, are accepted (maif.local-otoroshi
is registered in python-enums only), so it reads `finished_rejected` 0. The
golden's other rejections belong to its two u1 rows and to its
`application/ndjson` bulk bodies, which Prism reads as text.
