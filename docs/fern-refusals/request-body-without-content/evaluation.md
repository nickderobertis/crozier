# request-body-without-content: refuse

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, in default and `--fern-strict` generation.

OpenAPI requires a Request Body Object's `content`. On an operation whose
`requestBody` has none, Fern prints `Failed to parse openapi document` and
`Cannot convert undefined or null to object`, exits 0 and writes an SDK holding
none of the document: 35 files, no client method
([check](../../openapi-surface/fern-refusals/probe-logs/request-body-without-content.check.log),
[generate](../../openapi-surface/fern-refusals/probe-logs/request-body-without-content.generate.log),
[record](fern-refusal.txt)). That is a false success, so there is no Fern output
to match. crozier used to write the operation as if it took no body, dropping
what the document meant to send without a word; it now names the operation and
writes nothing.

Refusing departs from Fern's exit 0 by ruling `empty-sdk-refused`
([README](../README.md#intended-departures)).

The rule is measured on these shapes (`shapes.tsv`):

- `requestBody: {}` on a `PUT` ([probe](probe.yml)) and on a `DELETE`
  ([`delete`](delete-probe.yml)), `content: null`
  ([`null-content`](null-content-probe.yml)), and an empty body reached through
  `components.requestBodies`
  ([`component-request-body`](component-request-body-probe.yml)) are refused.
- `content: {}` generates ([`empty-content`](empty-content-control.yml)), and so
  does a `GET`'s empty body, which Fern never reads
  ([`get`](get-control.yml)).

The real document is Asset Panda's (`8d8d90ad`, one of the downloaded specs),
where Fern gives the same empty SDK. No document of the registry's own
population carries the class.
