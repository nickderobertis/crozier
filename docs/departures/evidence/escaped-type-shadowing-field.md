# A model field named after a type its annotation reads cannot build

The document's `Reading` declares `label` (a string), `str` (a described
optional string) and `int`; its `Gauge` declares only an undescribed optional
`str`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`sdk_runtime_type_shadowing.yml`](../../../crates/crozier-e2e/tests/e2e/sdk_runtime_type_shadowing.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's `types/reading.py` writes `str: typing.Optional[str] = pydantic.Field(default=None)`
and its `types/gauge.py` `str: typing.Optional[str] = None`. Both escape `int`
to `int_` already. crozier writes each `str` as `str_`, a
`typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="str"), pydantic.Field(alias="str", ...)] = None`
field, and adds to `gauge.py` the `import typing_extensions` and
`from ..core.serialization import FieldMetadata` lines that annotation needs.
The rule `escaped_type_shadowing_field` in `src/departures/sdk_runtime.rs`
pairs each statement with Fern's, and `escaped_type_shadowing_import` the two
imports. A `crozier compare` of crozier's output against the pair's tree is
`matched`, applying `escaped-type-shadowing-field` at `types/reading.py:13`
and `types/gauge.py:6`, `:8` and `:12`.

## The run

`crates/crozier-e2e/tests/e2e/sdk_runtime_wire.py JOURNEY SDK_SRC` calls the
generated sync client over real HTTP, to a server it runs on a free local port,
and checks the raw request it receives, under `uv run --no-project --python 3.11
--with pydantic==<v> --with httpx==0.28.1 --with typing_extensions==4.16.0`.
Against the pair's tree, the `type-shadowing` journey fails while the model's
class is built (exit 1):

```text
pydantic 1.10.26: RuntimeError: error checking inheritance of FieldInfo(extra={}) (type: FieldInfo)
pydantic 2.14.1:  PydanticSchemaGenerationError: Unable to generate pydantic-core schema for FieldInfo(annotation=NoneType, required=False, ...)
```

crozier's SDK before this departure (crozier `main` `7ebfe02f8a`) fails the
same way under both majors; three operations of the hand-written
`impedance-complex-reading` fixture were pinned with the 2.14.1 message. With
the departure the journey prints `type-shadowing: ok` under both majors: the
model builds, `record_reading` sends `{"reading": {"label": ..., "str": ..., "int": ...}}`
and the response's `str` key parses into `str_`
(`sdk_env_type_shadowing_fields_build_and_keep_their_wire_keys` in
`crates/crozier-e2e/tests/e2e/sdk_runtime.rs`, run by `just test-sdk-env`).
