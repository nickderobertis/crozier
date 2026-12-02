# A `[]` argument's worked call and parameter list name no argument

**Kind:** `fern-defect`. The independently authored
[Harbor Ledger document](../../fern-measurements/handed-off/snippet-rendering/snippet-rendering/openapi.yml)
declares two query parameters whose wire names end in `[]`: the required
`codes[]` of `GET /berths` and the required `ids[]` of `DELETE /berths`. Its
unedited complete certified tree sits beside it as `fern-expected/`, generated
by Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3 (packaged preview
layout, organization/package `fern`, project `default_package_name`, no
audience filter, `pydantic_config.enum_type: python_enums`).

The certified SDK's methods take `codes` and `ids`
(`src/fern/berths/client.py` declares
`codes: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None` on the
sync and async `list_berths`, lines 30 and 121, and `ids` of the same type on
`release_berths`, lines 69 and 168, and its docstring examples pass `codes=["codes[]"]`). Its `reference.md` worked calls
instead pass `codes_array=[` (line 90) and `ids_array=[` (line 159). The same
spelling reaches a real document: arawa/workspace's `uids[]` is
`uids_array=[` in both of its `reference.md` calls, beside methods taking `uids`
(the handed-off comparison in
[`../../fern-measurements/handed-off/snippet-rendering/README.md`](../../fern-measurements/handed-off/snippet-rendering/README.md)).

The parameter lists carry the same name: the certified `reference.md` documents
`**codes_array:**` (line 117) and `**ids_array:**` (line 178), names neither
method declares. A form property is listed the same way: DaniWeb Connect's
`POST /users/invites` form body declares `emails[]`, the certified
`users/client.py` declares `emails: typing.Optional[typing.List[str]] = OMIT`
(line 87), and the certified
[`reference.md`](../../../tests/fixtures/daniweb-connect/expected/reference.md)
lists `**emails_array:**` (line 4617) beside it; its `metadata0values[]` …
`metadata2values[]` properties are listed `metadata0values_array` … on every
operation taking them. crozier lists each one under the argument its method
declares (#829).

## Executed certified-output evidence

With the SDK's HTTPX and Pydantic dependencies installed, execute the committed
[proof script](bracket-query-parameter-call-keyword.py) against the certified
tree:

```sh
python docs/departures/evidence/bracket-query-parameter-call-keyword.py \
  docs/fern-measurements/handed-off/snippet-rendering/snippet-rendering/fern-expected/src \
  --reference docs/fern-measurements/handed-off/snippet-rendering/snippet-rendering/fern-expected/reference.md \
  --expected invalid
```

Run on 2026-11-17 (Python 3.14.7, HTTPX 0.28.1, Pydantic 2.13.5), it exited 0
and printed:

```text
{"bindings": {"AsyncFernApi.list_berths": "got an unexpected keyword argument 'codes_array'", "AsyncFernApi.release_berths": "got an unexpected keyword argument 'ids_array'", "FernApi.list_berths": "got an unexpected keyword argument 'codes_array'", "FernApi.release_berths": "got an unexpected keyword argument 'ids_array'"}, "requests": 3, "undeclared": {"AsyncFernApi.list_berths": ["codes_array"], "AsyncFernApi.release_berths": ["ids_array"], "FernApi.list_berths": ["codes_array"], "FernApi.release_berths": ["ids_array"]}}
```

The script imports the actual certified package, parses each worked call out of
`reference.md` with Python's AST, and binds its keyword arguments to
`inspect.signature` of the actual sync and async methods: every binding raises
`TypeError`. It looks up each name the method's parameter list documents in
the same signatures: `codes_array` and `ids_array` are not there
(`undeclared`). It then calls each method with the argument it does declare, through the
public client over a socket to a local HTTP server, and asserts the request the
server receives carries the values under the `codes[]` and `ids[]` wire names, so the defect is the documentation's alone.
Run the same way over crozier's generated tree with `--expected valid`, every
binding succeeds (`codes binds`, `ids binds`), every listed name is declared
(`"undeclared": {}`), and the same requests are sent.

## The rule

`bracket_query_parameter_call_keyword` admits only a README or `reference.md`
line whose sole change replaces `<name>_array=` with `<name>=`, for a query
parameter `<name>[]` the source document declares, and a `reference.md`
parameter-list line whose sole change replaces `**<name>_array:**` with
`**<name>:**`, for such a query parameter or a form-encoded or multipart body
property `<name>[]`. A header with a `[]` name, a JSON body property, an
undeclared name, a changed indentation, value or annotation, and every code file
still fail. The unit tests
`bracket_query_call_keywords_admit_only_the_declared_parameter_spelled_out` and
`bracket_parameter_list_entries_admit_only_a_declared_query_parameter_or_form_property`
hold those cases; the measurement's crozier-e2e journey compares the whole tree
with this departure applied and fails an unexplained byte beside it.

## A multipart `[]` property's placeholder list

The cached witness `2af57889ca35…` (gap
`example-value:2af57889ca35/files-group-bracket-array-example`) is Uploadcare's
API. Its `createFilesGroupRequestBody` is multipart, with an array property
`files[]` (no property example). The body example declares two file UUIDs:
`files[]: [d6d34fa9-…, b1026315-…/-/resize/x800/]`. The pair's
`reference.md` passes `files_array=["files[]"]`, which is both the undeclared
`_array` keyword and its own wire name as a placeholder. crozier passes
`files=[…]` with the declared items. `bracket_array_renamed`
(`src/departures/declared_values.rs`) claims that block pair. Fern's block
must be `<name>_array=` holding exactly `["<wire>"]`, and crozier's must be
`<name>=` at the same indent, in the same differing run, holding exactly the
declared strings. The docstring's same-keyword case is
`declared-example-over-placeholder`'s.
