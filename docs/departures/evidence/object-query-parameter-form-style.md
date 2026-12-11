# An object query parameter is always sent deepObject-style

The document's `findBerths` takes three object query parameters in the `form` style, `near` (declared, exploded), `window` (the query default) and `range` (`explode: false`), and a `deepObject` control, `within`.

## The pair

Fern CLI 5.216.0 with `fernapi/fern-python-sdk` 5.42.0
(`assets/scaffolding/metadata.json`) generated the crozier-authored document
[`wire_serialization.yml`](../../../crates/crozier-e2e/tests/e2e/wire_serialization.yml) (packaged, organization `fern`, python-enums), through
`tools/fern-goldens/fern-references.py`'s `run_fern` under the host's Fern
generation lock; the tree's `.fern/metadata.json` reads 5.216.0 / 5.42.0.

The pair's runtime writes every object query parameter deepObject-style, whatever style it declares. crozier's request call follows each `form`-style object parameter's entry with `**form_object_query("near", near)` (`explode=False` where it declares that), which clears the parameter's own entry and puts its properties onto the URL, or one joined value; the `within` entry is left as Fern writes it. The rule `object_query_parameter_form_style` accounts for the `core/query_encoder.py` region defining the helper, and `object_query_parameter_form_style_line` for the entries and the import.

## The run

`crates/crozier-e2e/tests/e2e/wire_serialization_runtime.py SDK_SRC` calls every
operation of the document once through the generated async client, over real
HTTP to a server it runs on a free local port, and checks the request it
receives, under `uv run --no-project --python 3.11 --with pydantic==<v> --with
httpx==0.28.1 --with typing_extensions==4.16.0`. Against the pair's tree, under
Pydantic 1.10.26 and 2.14.1 alike (exit 1):

```text
wire-serialization: form-style object query parameters: [('near[latitude]', '1.5'), ('near[longitude]', '2.5'), ('window[name]', 'ada'), ('window[age]', '36.5'), ('window[active]', 'true'), ('range[name]', 'bo'), ('range[age]', '7.5'), ('range[active]', 'false'), ('within[latitude]', '3.5'), ('within[longitude]', '4.5')]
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
rejected `output:481043a3e30d/object-query-deepobject-encoding` (happy-hamster, 1 call: `query coordinates must have 'latitude'`) and `output:8833361ab842/object-query-style-ignored` (mnahkies-openapi-code-generator-e2e, 2 calls). Probed with hand-made requests: for a `form`/exploded object parameter (declared or by default) `latitude=1.1&longitude=2` passes and `coords[latitude]=...` gets 422; for `explode: false`, `coords=latitude,1.1,longitude,2` passes.

Closeout re-took it on crozier at `e6dedc24d9` (`cargo build --release`) with
the committed sweep, `tools/request-validation/sweep.py --goldens all --modes
registered --mock-security stripped` (Prism 5.14.2; [the closeout
record](../../byte-match-ledger-measurements/README.md#closeout-at-the-finished-tree-2026-12-10)):
`output:481043a3e30d/object-query-deepobject-encoding`'s `GET /locations` call
is accepted in python-enums and literals, so the gap's cause is gone
(`finished_rejected` 0). happy-hamster's two remaining rejections are `GET
/locations/search/{query}`, whose worked call sends no `Coordinates` at all
(the parameter is optional). A hand-made `GET /locations/search/x` with no
query string gets the same `coordinates must have required property
'latitude'` from Prism, which validates an absent optional exploded object as
an empty one.
