# `optional-array-request-body`

**Kind:** `usefulness`, by manager ruling g2 (2026-12-01). Measured on the
certified-pair gap ledger's witness `69d12c15` (F5Networks'
`f5-appsvcs-templates` `docs/openapi.yml`), once crozier stopped refusing that
document (`af58704867`, a flow mapping value written against its plain key).

## The specification

```yaml
delete:
  summary: Delete FAST Applications
  description: Delete multiple FAST managed Applications (all if no body is provided).
  operationId: deleteFASTApplications
  requestBody:
    required: false
    content:
      application/json:
        schema:
          type: array
          items: {type: string, description: "Application paths (e.g., 'tenant/app')"}
```

## What the certified pair writes

Fern CLI 5.216.0 / fern-python-sdk 5.42.0 (the certified-tree store's
`69d12c15…/python_enums/tree`) makes the body required, so the call the
description names, deleting every application by sending no body, cannot be
written:

```text
def delete_fast_applications(
    self, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
) -> FastApplicationDeleteResponse:
reference.md: **request:** `typing.List[str]`
```

## What crozier writes

```text
def delete_fast_applications(
    self,
    *,
    request: typing.Optional[typing.Sequence[str]] = None,
    request_options: typing.Optional[RequestOptions] = None,
) -> FastApplicationDeleteResponse:
reference.md: **request:** `typing.Optional[typing.List[str]]`
```

Both sides' worked examples pass the same `request=[…]`, which binds to either
signature.

## The rule

`optional_array_body::optional_array_body_signature` is a region rule over a
method's argument lines: every argument is Fern's, in Fern's order, except one
`request: <list type>` that crozier writes `request:
typing.Optional[<list type>] = None`, and the source document declares a JSON
request body that is an array and not required.
`optional_array_body::optional_array_body_doc_line` pairs the docstring's
`request : <list type>` and reference.md's `**request:**` line the same way.
Their unit tests refuse a required body, another argument changed beside it, a
body made optional without its default, and a non-list type. The crozier-e2e
journey `gap_ledger_repairs::sdk_env_an_optional_array_body_may_be_omitted` generates
the shape and calls the method with no body through the generated client.
