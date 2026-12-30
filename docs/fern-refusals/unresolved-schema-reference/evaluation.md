# unresolved-schema-reference: refuse

## Widened for the downloaded specs (2026-12-29, Fern CLI 5.216.0 / fern-python-sdk 5.42.0)

A component schema that only groups others (`Payments: {Payment: {...}}`) is not
walked for a reference into it: a required property naming
`#/components/schemas/Payments/Payment` is refused with this class's phrase
([`grouped-schema-required`](grouped-schema-required-probe.yml), the downloaded
`171d0769`), which crozier generated from before. Where only an optional property
names it Fern drops nothing and generates
([`grouped-schema-optional`](grouped-schema-optional-control.yml)), as crozier
does. Decision unchanged: **refuse**, in both modes.

## At Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, unchanged. The Fern goldens run 44880783817
re-took the [probe record](fern-refusal.txt) at this pair, and Fern still refuses
the probe as recorded. Every shape, confirmation and reduction the registry
carries for the class was retaken at this pair (`fern-refusals.py shapes`,
`confirm` and `reduce`, one Fern run at a time), each keeping its role's
verdict (`shapes.tsv` is unchanged), and `fern-refusals.py check` holds them
there. crozier's behaviour is unchanged: the e2e gate still runs its probe in
both modes. The sections below are history at the pairs they name.

## At Fern CLI 5.200.0 / fern-python-sdk 5.41.25

Decision: **refuse**, unchanged. The Fern goldens run 43423270787
re-took the [probe record](fern-refusal.txt) at this pair, and Fern still refuses
the probe as recorded. Every shape, confirmation and reduction the registry
carries for the class was retaken at this pair (`fern-refusals.py shapes`,
`confirm` and `reduce`, serially), each with its role's verdict, and
`fern-refusals.py check` holds them there. crozier's behaviour is unchanged: the
e2e gate still runs its probe in both modes. The sections below are history at
the pairs they name.

## At Fern CLI 5.163.1 / fern-python-sdk 5.41.3

Decision: **refuse**, unchanged. The [probe record](fern-refusal.txt) is measured at this pair. Its 9 probe and 19 control shapes are measured at this pair too ([`shapes.tsv`](../../openapi-surface/fern-refusals/shapes.tsv)): a `-probe` is a shape Fern refuses, a `-control` one it generates from, and each `evaluation-logs/fern-<shape>.log` holds that measurement. The population carries the class on 48 documents at this pair (49 at Fern CLI 5.67.1). crozier's release build refuses 48 of the 48 retrievable ones under `--fern-strict` ([`documents.tsv`](../documents.tsv)).

What moved: A required reference to a definition that admits `null` generates (`defs-nullable-target`, `definitions-nullable-target` controls; AgenticDriver), and crozier no longer refuses it; one that does not is still refused. The shapes the older naming filed as controls but Fern refuses are probes.

The evaluation below was written at Fern CLI 5.67.1 / fern-python-sdk 5.20.0. Where it cites a committed shape, that shape's log is now the 5.163.1 measurement and its verdict is its role's; a population count or a Fern log named there is that pair's. The Fern logs listed under *Dated history* were taken at 5.67.1 and are kept as that record; no claim about 5.163.1 rests on them.

Baseline: `2b046a72f1fb687c5ef2399d492a5fd2b57cab3b`. No SDK repair.
Measurements use CPython 3.12.3, mypy 1.13.0 and the generated
`pyproject.toml` configuration with its declared dependencies.

The [probe package and client import](evaluation-logs/probe.log), and mypy
reports zero errors. Its required `attributes` field names an absent schema,
`custom_attributes`; crozier annotates the argument as `Any`. The
[public client journey](evaluation-logs/probe.wire.log) preserves the outer
wire field on `POST /contacts` and parses the empty 204 as `None`. The intended
inner type cannot be compared with an absent declaration; this is not evidence
that the unresolved reference has a useful typed representation.

One representative, [NVIDIA table-structure description published by
JithendraNara,
`01c4f9b4d87421faa2cb1fbb053bf6d1ac53cb8f02aeace1c8180320a415120e`](evaluation-logs/population.log),
imports its package and client but reports **six mypy errors in one file**.
Its required response `usage` refers to `$defs/UsageInfo`, an object with a
required numeric `images_size_mb`. Crozier annotates `usage` as `Any`. The
[public client journey](evaluation-logs/population.wire.log) sends the declared
image request and preserves the valid response values, including the raw usage
dictionary. Its own type-checking failure nevertheless disqualifies the package,
so this class is `refuse` in both modes.

The pinned [probe run](evaluation-logs/fern-probe.log) confirms a false success:
Fern reports failure resolving `custom_attributes`, then check and generation
exit 0 and emit a package from an unparsed document. The same failure occurs
for required fields through [definitions](evaluation-logs/fern-deep-definitions-field.log),
[$defs](evaluation-logs/fern-deep-defs-field.log),
[response fields](evaluation-logs/fern-required-response-field.log),
[nullable references](evaluation-logs/fern-nullable-required-field.log),
[nullable roots](evaluation-logs/fern-nullable-root.log), and
[an optional known child with a required unresolved field](evaluation-logs/fern-optional-known-child.log).

Fern accepts [a supplied definition](evaluation-logs/fern-defined-field.log),
[a standard properties fragment](evaluation-logs/fern-deep-field.log),
[a property named definitions](evaluation-logs/fern-definitions-property-name.log),
[missing response roots](evaluation-logs/fern-missing-response-root.log),
[missing request roots](evaluation-logs/fern-missing-request-root.log),
[deep response roots](evaluation-logs/fern-deep-response-root.log),
[optional request fields](evaluation-logs/fern-optional-field.log),
[optional response fields](evaluation-logs/fern-optional-response-field.log),
[optional definition fragments](evaluation-logs/fern-optional-deep-field.log),
[explicit optional request examples](evaluation-logs/fern-explicit-optional-request.log),
[required arrays of unresolved items](evaluation-logs/fern-required-array.log),
and unused schemas containing [optional](evaluation-logs/fern-unused-missing-field.log),
[required](evaluation-logs/fern-unused-required-field.log), or
[deep](evaluation-logs/fern-unused-deep-field.log) references.
The detector follows schemas bound to operations and diagnoses the measured
required-field resolution failure; it does not blanket-refuse deep or missing
references. The CLI journey preserves every accepted control with identical
bytes in both modes, and covers an ignored operation and both supported
ignore-extension spellings on the offending schema.

[All 49 population documents](evaluation-logs/population-refusals.jsonl) were
retrieved at their recorded digests and refused in both modes: exit 1, no files,
one class/element line, with `fern-strict` as the strict-mode cause. Where another
registered structural refusal is diagnosed first, the log records that actual
class. The measurement uses a preserved build of the finished detector.

The [CLI assertion fails with only the required-field resolution predicate disabled](evaluation-logs/refusal-e2e-induced-red.log),
writing 36 files for the probe instead of refusing. This deliberately records
an induced earlier state; the finished source restores the predicate.

The corpus byte-match exposed an overbroad union walk on Tally, whose required
`payload` names an absent schema inside `MultipleChoiceBlock`, the 23rd member
of its `Block` union. Pinned Fern resolves only a union's first member there:
an unresolved required field in the [first `oneOf` member](evaluation-logs/fern-union-first-member.log)
or [first `anyOf` member](evaluation-logs/fern-anyof-first-member.log) still
fails, while one in a [later `oneOf` member](evaluation-logs/fern-union-second-member.log),
[a later inline member](evaluation-logs/fern-union-inline-second-member.log) or
[a later `anyOf` member](evaluation-logs/fern-anyof-second-member.log) checks
and generates cleanly. The detector now follows only the first `oneOf` or
`anyOf` member, and every `allOf` member. The [CLI assertion fails with only
that rule removed](evaluation-logs/union-member-e2e-induced-red.log), refusing
the later-member control. Remeasured with the corrected detector, all 49
population documents still refuse in both modes; one is now first diagnosed
as `heap-exhausted` rather than by the narrowed inline-header check.

A required field whose pointer names `properties` is walked rather than
resolved, and pinned Fern does not fail it (crozier#358). It generates a bare
`Any` for [`Named/properties/absent`](../../openapi-surface/authored-probes/358-absent-required-property/fern.log)
and for an undeclared head,
[`Missing/properties/absent`](../../openapi-surface/authored-probes/358-undeclared-head-properties-required/fern.log),
and `str` for
[`Named/properties/label/$defs/inner`](../../openapi-surface/authored-probes/356-defs-required-property/fern.log).
The detector refused all three until then: a false refusal, now removed, with
each case byte-matching Fern's tree under `authored_probe_measurements_match_fern`
and generating identically in both modes. A required pointer without the word
still fails Fern when it reaches nothing:
[`Named/items` on an object with no `items`](evaluation-logs/fern-nested-items-required.log)
is a false success like the probe's, and
[`nested-items-required-probe.yml`](nested-items-required-probe.yml) is
refused in both modes. No population document's refusal names a `properties`
pointer, so no population row moves.

## Dated history

Taken at Fern CLI 5.67.1 / fern-python-sdk 5.20.0, over a document never committed or one since re-measured in `shapes.tsv`:

- [`evaluation-logs/fern-probe.log`](evaluation-logs/fern-probe.log)
