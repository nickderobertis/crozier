# security-scopes-not-list: refuse

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, in default and `--fern-strict` generation.

A Security Requirement names each scheme with a list of scopes. Where an
operation writes `bearer: true`, `fern check` passes and `fern generate` exits 1
with `Expected list. Received true.`
([generate](../../openapi-surface/fern-refusals/probe-logs/security-scopes-not-list.generate.log),
[record](fern-refusal.txt)). crozier already refused the document, with a type
error of its reader that named no class; the refusal now names the operation and
the scheme.

- Scopes that are an object, `bearer: {}`, are refused the same way
  ([`object-scopes`](object-scopes-probe.yml)).
- Scopes written as nothing at all, `- bearer:`, are no scopes and generate
  ([`null-scopes`](null-scopes-control.yml)); crozier refused those too, which was
  the `null-security-scopes` cause.
- The same `bearer: true` in the document's own `security` is never read and
  generates ([`document-scopes`](document-scopes-control.yml)).
- A scheme `components.securitySchemes` does not declare is
  `endpoint-auth-undefined`, which `fern check` reports first.

The real documents are Fosscord's three copies (`2dd7286f`, `7a84a5a5`,
`c9a21fac`, among the downloaded specs). No document of the registry's own
population carries the class.
