# length-bound-not-number: refuse

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, in default and `--fern-strict` generation.

JSON Schema's `minLength` and `maxLength` are numbers. Where a string property
writes one as a string, `minLength: '1'`, `fern check` passes and `fern generate`
exits 1 with `minLength: Expected number. Received "1".`
([generate](../../openapi-surface/fern-refusals/probe-logs/length-bound-not-number.generate.log),
[record](fern-refusal.txt)). crozier already refused the document, with a type
error of its reader that named no class; the refusal now names the property and
the bound.

The near miss writes the bound as a number and generates
([`number-bound`](number-bound-control.yml)).

The real document is `b38ec179`, one of the downloaded specs. No document of the
registry's own population carries the class.
