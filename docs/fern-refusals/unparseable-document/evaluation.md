# unparseable-document: refuse

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, in default and `--fern-strict` generation.

A document that is neither JSON nor YAML has nothing to generate from. Fern stops
at `Failed to parse openapi/openapi.yml` with its reader's reason, in both stages
([check](../../openapi-surface/fern-refusals/probe-logs/unparseable-document.check.log),
[generate](../../openapi-surface/fern-refusals/probe-logs/unparseable-document.generate.log),
[record](fern-refusal.txt)); crozier stops at its own reader's, naming the line.
The two readers word a fault differently, so the class is what they agree on.
crozier always refused these; the refusal now names the class.

- An unquoted scalar holding `: ` ([probe](probe.yml)) and a key given twice in
  one mapping ([`duplicate-key`](duplicate-key-probe.yml)) are refused.
- The same text quoted generates ([`quoted-colon`](quoted-colon-control.yml)).

What Fern's reader accepts is no fault, and crozier reads it as well: a leading
byte order mark, a trailing comma in a `.json` document and a control character
inside a quoted scalar
([`tolerated-document-faults`](../../fern-measurements/naming-acceptance/README.md)).

The real documents are among the downloaded specs: `14eb90a7`, `63549389`,
`641d41d0`, `8127fc49`, `89957ef9` and `cb833f75` do not parse, and `1eb8f4b8` and
`a4256b11` give a key twice. No document of the registry's own population
carries the class.
