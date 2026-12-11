# An object path parameter is sent as the text of a Python dict

The document's `probe` takes the path parameter `probeParam`, a `ProbeParam`
object (`role`, required; `level`; `active`) in the `simple` style; its
`probe_exploded` takes the same parameter declaring `explode: true`. The
measured probe is
[`parameter-style-simple-path-object.yml`](../../openapi-surface/probes/parameter-style-simple-path-object.yml).

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`sdk_runtime_object_path.yml`](../../../crates/crozier-e2e/tests/e2e/sdk_runtime_object_path.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `core/jsonable_encoder.py` `encode_path_param` writes
`str(jsonable_encoder(obj))` for an object, and both of its URL lines read
`encode_path_param(convert_and_respect_annotation_metadata(object_=probe_param, annotation=ProbeParam, direction='write'))`,
whatever `explode` declares. crozier's `encode_path_param` takes `explode`
and writes an object's properties through `_simple_style_pairs`; its exploded
URL line passes `, explode=True`. The rule
`object_path_parameter_simple_style` in `src/departures/wire_serialization.rs`
accounts for the region of `core/jsonable_encoder.py`, and
`object_path_parameter_explode` in `src/departures/sdk_runtime.rs` for the URL
line. A `crozier compare` of crozier's output against the pair's tree is
`matched`.

## The run

`crates/crozier-e2e/tests/e2e/sdk_runtime_wire.py JOURNEY SDK_SRC` calls the
generated sync client over real HTTP, to a server it runs on a free local port,
and checks the raw request it receives, under `uv run --no-project --python 3.11
--with pydantic==<v> --with httpx==0.28.1 --with typing_extensions==4.16.0`.
Against the pair's tree, the `object-path` journey fails under Pydantic
1.10.26 and 2.14.1 alike (exit 1):

```text
object-path: the segment is '/probes/role,admin,level,5,active,true', not "/probes/%7B'role':%20'admin',%20'level':%205,%20'active':%20True%7D"
```

crozier's SDK before this departure (crozier `main` `7ebfe02f8a`) sends the same
request. With the departure the journey prints `object-path: ok` under both
majors: `/probes/role,admin,level,5,active,true` and
`/exploded/role=admin,level=5,active=false`, a property holding None left out
(`sdk_env_object_path_parameters_send_their_simple_style` in
`crates/crozier-e2e/tests/e2e/sdk_runtime.rs`, run by `just test-sdk-env`).
The whole-request validator decodes such a segment into its object before
validating it, and rejects one whose object lacks the required `role`
(`sdk_env_the_validator_decodes_a_simple_object_path_segment`).
