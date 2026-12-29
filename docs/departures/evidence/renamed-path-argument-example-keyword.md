# The worked call of a renamed path argument

**Kind:** `fern-defect`. Measured at Fern CLI 5.216.0 / fern-python-sdk 5.42.0.

The measurement
[`prefixed-body-argument-in-path`](../../fern-measurements/naming-acceptance/prefixed-body-argument-in-path/)
is `PUT /files/{fileId}/labels/{labelKey}` with a query `key` and the JSON body
`Label`, which declares `key` and `value`. Google Drive v2's
`PUT /files/{fileId}/properties/{propertyKey}` is the real shape. The body's `key`
clashes with the query's, so the certified pair takes it as `label_key`. That is
the path parameter's own name, so the path parameter becomes `label_key_`:

```python
def update(self, file_id: str, label_key_: str, *, key=None, label_key=OMIT, value=OMIT, request_options=None)
```

Its docstring example passes `label_key_="labelKey"`, but `README.md` (both calls)
and `reference.md` write:

```python
client.labels.update(
    file_id="fileId",
    label_key="labelKey",
)
```

That binds the path's value to the body's argument and omits the required path
parameter. Run against each side's own tree (2026-12-29, Python 3.12.14, httpx
0.29.0, pydantic 2.14.4, through `httpx.MockTransport`):

```text
Fern's call, Fern's SDK:       TypeError: LabelsClient.update() missing 1 required positional argument: 'label_key_'
crozier's call, crozier's SDK: PUT https://api.example.com/files/fileId/labels/labelKey {}
```

crozier passes `label_key_="labelKey",`, the keyword its method and docstring
name. Every signature and every other byte of the line are Fern's.

The line rule admits only a `README.md` or `reference.md` line that is
`NAME=value,` on Fern's side and `NAME_=value,` on crozier's, in a tree some raw
method of which declares both `NAME_` and `NAME`. A path parameter named
`request_options` is [`renamed-request-options-docs`](renamed-request-options-docs.md)'s.
Its unit test rejects another file, a changed value and a method taking only one
of the two names.
`naming_acceptance::naming_acceptance_documents_generate_as_the_certified_pair_does`
holds the untouched tree to the certified one under the ledger.
