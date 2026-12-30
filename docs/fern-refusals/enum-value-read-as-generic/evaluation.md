# enum-value-read-as-generic: refuse

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, in default and `--fern-strict` generation, a document
that also breaks a rule of OpenAPI.

A string enum value written `NAME<...>` reads as Fern's own generic type syntax.
Fern stops with `Cannot reference generic VEC<STRING> from enum`
([check](../../openapi-surface/fern-refusals/probe-logs/enum-value-read-as-generic.check.log),
[generate](../../openapi-surface/fern-refusals/probe-logs/enum-value-read-as-generic.generate.log),
[record](fern-refusal.txt)). A value that never closes the bracket
(`MAP<STRING`) is a plain name and generates
([`unclosed-bracket`](unclosed-bracket-control.yml)).

Any string is a valid enum value, so the shape alone is a limit of Fern's and
crozier generates it. The probe's document, like the one real document
(`1b166a08`, a downloaded spec), also gives two operations one `operationId`, which
OpenAPI forbids. crozier refuses what Fern refuses unless the document is
valid OpenAPI ([the rule](../README.md#a-limit-of-ferns-in-a-document-that-breaks-openapi)),
and the refusal names both the value and the broken rule.
