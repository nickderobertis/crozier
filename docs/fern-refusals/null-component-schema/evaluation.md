# null-component-schema: refuse

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, in default and `--fern-strict` generation.

A component schema with nothing under its name (`Settings:`) is `null`, which is
no Schema Object. Fern prints `Failed to parse openapi document` and `Cannot read
properties of null (reading 'x-fern-sdk-namespace')`, exits 0 and writes an SDK
holding none of the document: 35 files, no client method
([check](../../openapi-surface/fern-refusals/probe-logs/null-component-schema.check.log),
[generate](../../openapi-surface/fern-refusals/probe-logs/null-component-schema.generate.log),
[record](fern-refusal.txt)). crozier already refused the document, with a type
error of its reader that named no class; the refusal now names the schema.

Refusing departs from Fern's exit 0 by ruling `empty-sdk-refused`
([README](../README.md#intended-departures)).

The near miss is an empty schema, `Settings: {}`, which is any value and
generates ([`empty-schema`](empty-schema-control.yml)).

The real document is CDC's ReportStream (`4e5c5ec6`, one of the downloaded
specs), whose `null` where crozier wants a list is what the pool's record calls
it. No document of the registry's own population carries the class.
