# A JSON response of an XML-serialized model fails to parse

The document's `getCargo` operation answers `Cargo` under `application/json` and
`application/xml`. `Cargo` is an XML-serialized object (`xml: {name: cargo}`)
with a required string `name`, an inline child element `hold` (a `Hold`) and a
required wrapped array `crateIds`, which Python names `crate_ids` under the wire
alias `crateIds`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

Because `Cargo` has an inline child, the pair's model defines its own keyword
`__init__(self, *, name, hold=None, crate_ids, **extra_attributes)`, which takes
Python field names. The pair's `core/pydantic_utilities.py` `parse_obj_as`
validates a model that declares a Pydantic alias with its input's wire keys.
Pydantic routes validation of a model with its own `__init__` through that
`__init__` under both majors. `crateIds` then lands among the extra XML
attributes, and the required `crate_ids` is missing. crozier's `parse_obj_as`
first dealiases such a model's input to field names, using the same
`convert_and_respect_annotation_metadata` the certified runtime already applies
to every other input. The rule `xml_model_response_field_names` accounts for
that one region of `core/pydantic_utilities.py`. It sits after the
`discriminated-union-v1-wire-keys` change in the same function.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls
`get_cargo(7)` through the generated async client, over real HTTP to a server it
runs on a free local port. The server answers
`{"name": "tide", "hold": {"deck": 3}, "crateIds": ["c1", "c2"]}`. The script
runs under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree it
exits 1 under both Pydantic majors (the pair's request-side failures, which
the other departures' notes record, are omitted here):

```text
pydantic 1.10.26:
wire-serialization: XML model JSON response: (ParsingError(), ValidationError(model='ParsingModel[Cargo]', errors=[{'loc': ('__root__',), 'msg': "Cargo.__init__() missing 1 required keyword-only argument: 'crate_ids'", 'type': 'type_error'}]))
pydantic 2.14.1:
wire-serialization: XML model JSON response: (TypeError("Cargo.__init__() missing 1 required keyword-only argument: 'crate_ids'"), None)
```

crozier's SDK without this departure fails the same check under both majors.
With the departure, the check holds and the script prints `wire-serialization:
ok` under both majors:
`sdk_env_requests_reach_the_wire_as_their_schemas_declare` in
`crates/crozier-e2e/tests/e2e/wire_serialization.rs` (run by `just
test-sdk-env`), which generates the document and runs the script under each
Pydantic major.

## Prism

The spike's request validation of the registered goldens reached
swagger-petstore (`e1a2480ffa44`). A Prism 5.14.2 mock of its document answers
`GET /pet/10` with HTTP 200:

```text
{"id":10,"name":"doggie","category":{"id":1,"name":"Dogs"},"photoUrls":["string"],"tags":[{"id":-9007199254740991,"name":"string"}],"status":"available"}
```

The golden's committed Fern tree (`tests/fixtures/swagger-petstore/expected`),
called as `FernApi(base_url=<mock>, api_key="k").pet.get_pet_by_id(10)`,
rejects that response under both majors. The model is `Pet`, whose inline
`category` gives it its own `__init__`:

```text
pydantic 1.10.26: ValidationError: Pet.__init__() missing 1 required keyword-only argument: 'photo_urls' (type=type_error)
pydantic 2.14.1:  TypeError: Pet.__init__() missing 1 required keyword-only argument: 'photo_urls'
```

crozier's SDK for the same document returns the `Pet` under both majors.
