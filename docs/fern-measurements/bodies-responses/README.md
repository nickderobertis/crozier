# Request bodies, forms and responses

Each case below is a from-scratch document measured against Fern CLI 5.216.0
with `fernapi/fern-python-sdk` 5.42.0 (its `fern-expected/.fern/metadata.json`
records both), registered in [`../cases.tsv`](../cases.tsv) so `just
fern-references measurements` regenerates it, and held whole by
[`crates/crozier-e2e/tests/e2e/bodies_responses.rs`](../../../crates/crozier-e2e/tests/e2e/bodies_responses.rs).
The `*-literals` directories beside them are older measurements with their own
`evidence.md`.

| case | ticket | what the certified pair does |
|---|---|---|
| `single-member-union-body` | #888 | A body naming a one-member `oneOf`/`anyOf` around an object component spreads the member's fields into keyword arguments; the union's model is still declared. |
| `inline-union-body-content-type` | #890 | An inline union body sends the JSON `content-type` only when its schema has a `title` or `description`, discriminated or not. Both enum modes (`expected-literals/`). |
| `titled-shared-single-body` | #892 | A titled component passed whole as `request` and posted by two operations keeps the header on its parameterless one. |
| `body-requiredness-shapes` | #903 | `anyOf: [free-form object, null]` is `Optional[...] = None` though required; an inline `oneOf` body is required though `required: false`. |
| `schemaless-error-media` | #913 | An error body reads its first declared media: no schema or `{}` is `typing.Any` though a typed media follows. |
| `inline-error-component-name` | #914 | An inline error object named as a component model already is declares nothing; the component's nested model stays. |
| `superseded-error-types` | #915 | A later inline error body replaces the earlier one's model; the earlier one's nested models stay declared. |
| `multipart-only-body-collision` | #916 | Two multipart-only components whose names collide on one class keep no model. |
| `composed-form-body` | #917 | A form body composed only of inline `allOf` members sends every member's field, multipart and urlencoded. |
| `composed-reference-body` | #985 (Benchling) | A JSON body that is an `allOf` of two `$ref`s alone (Benchling's `CreateAndFinalizeAssembly`) is both parents' fields in member order, beside a sibling posting one parent whole. Each parent stays a root model with its hoisted types, the docstring call passes the later parent's fields first, and a field typed by a discriminated union carrying its own example (`BeadRef`, naming `WOOD`) is worked as the union's first member, `BeadRef_Glass`. Before, the operation fell outside crozier's body subset and its whole tag had no client. |
| `multipart-binary-reference` | #918 | A part referencing a binary component, plain or nullable, is the `bytes` alias sent raw in `data=`. |
| `multipart-binary-required-part` | #918 | The same part required. Transport matches; every worked call passes the part as the `bytes` its `FormFile` annotation takes (`file=b"file"` in `README.md`, `reference.md` and `client.py`), where the certified pair passes the `str` `file="file"` — the [`binary-form-part-example`](../../departures/evidence/binary-form-part-example.md) departure. |
| `header-body-collision` | #926 | A body property whose argument name a header takes is renamed. Inlined bodies send it correctly in both generators; a shared component body is sent with the header's value by the certified pair, the catalogued [`body-query-parameter-value`](../../departures/evidence/body-query-parameter-value.md) departure, proven on the wire by `tests/runtime/test_header_body_collision.py`. |
| `request-convert-decision` | #938 | A nullable scalar alias body is sent raw; a map of a union alias goes through the converter. |
| `unknown-response-guard` | #939 | A success response naming a component declared `typing.Any` keeps the empty-body guard. |
| `non-component-ref-body` | #950 | A body `$ref` to a missing schema outside `components` is `typing.Any`, and the operation keeps its method. |
| `request-bodies-sent` | spec-pool screen, 2026-12-28 | Which bodies a method takes and sends. A urlencoded map (typed, component, `type: object` or `{}`) is one `request` sent whole through `data=`, required even where the body is not; a urlencoded union's call passes its media example. The first binary media type declared wins, whatever its schema and whatever JSON is beside it (`application/gzip`, `application/zip`, `application/pdf`, `image/png`), so `application/octet-stream` wins only when written first. A `required: false` inline array is a required `request` (crozier keeps the [`optional-array-request-body`](../../departures/evidence/optional-array-request-body.md) departure) converted as the bare list; an array without `items` is `Sequence[Any]`. A parent whose property the body requires is inlined without its `readOnly` properties, one the body only extends keeps them. A map beside `null` is optional with optional values and sends no content type. `minimum`, `maximum`, `multipleOf`, `minLength` and `pattern` each give a scalar body its content type; a 3.1 `exclusiveMinimum` alone does not. `multipart/mixed` is a form of its schema's named parts (none for a string) and streams as a response. A body that `$ref`s a base whose `discriminator.mapping` names the components extending it, with no `oneOf`, is one `request` sent whole; Markdown imports that base's enum ahead of the member's own types. |
