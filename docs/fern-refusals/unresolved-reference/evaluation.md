# unresolved-reference: refuse

## Widened for the downloaded specs (2026-12-29, Fern CLI 5.216.0 / fern-python-sdk 5.42.0)

A parameter whose `$ref` names a file that is not there
([`missing-sibling-parameter`](missing-sibling-parameter-probe.yml)) is this
class to Fern. crozier refused it as well, with its reader's error and no class;
it now names the class. The downloaded specs of this kind are `078759cf`,
`6b1edaed`, `8c5f0df0`, `dda0ce81` and `e5231373`.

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

## Narrowed for the document-acceptance area (2026-11-01, Fern CLI 5.163.1 / fern-python-sdk 5.41.3)

A Response Object's `links` are no Reference Objects crozier resolves: the certified pair ignores response links and generates over a Link Object `$ref` to a declared or an absent `components/links` entry, so the reference walk no longer descends into them ([`R14`](../../fern-measurements/handed-off/document-acceptance/R14/README.md), [`crozier-refuses-component-link-ref`](../../fern-measurements/handed-off/document-acceptance/crozier-refuses-component-link-ref/README.md)). A response written as a `$ref` to a component schema stays refused: the certified pair's parse fails on it ([`crozier-refuses-dangling-component-ref`](../../fern-measurements/handed-off/document-acceptance/crozier-refuses-dangling-component-ref/README.md)). Decision otherwise unchanged: **refuse**, in both modes.

## At Fern CLI 5.163.1 / fern-python-sdk 5.41.3

Decision: **refuse**, unchanged. The [probe record](fern-refusal.txt) is measured at this pair. Its 2 probe and 2 control shapes are measured at this pair too ([`shapes.tsv`](../../openapi-surface/fern-refusals/shapes.tsv)): a `-probe` is a shape Fern refuses, a `-control` one it generates from, and each `evaluation-logs/fern-<shape>.log` holds that measurement. The population carries the class on 42 documents at this pair, as at Fern CLI 5.67.1. crozier's release build refuses 42 of the 42 retrievable ones under `--fern-strict` ([`documents.tsv`](../documents.tsv)).

What moved: A success response aliasing `#/x-fragment/…` through `components/responses` fails to resolve (`response-fragment`, now a probe), and crozier refuses it; a `default` response aliasing it still generates (`response-fragment-default` control; the Groupe PSA golden).

An error response naming an undeclared `components/responses` entry stays refused ([record](../../refusal-parity-dangling-response-ref.md)). On the `undeclared-error-response` probe, the certified pair logs `Failed to parse openapi document`, exits 0 and writes its 35-file empty SDK; on the Setu document ([log](evaluation-logs/fern-setu-document.log)) it does the same and drops 157 operations. That is class A of [`refusal-parity-ten-documents.md`](../../refusal-parity-ten-documents.md), a Fern refusal. The measured boundary is whether the named response is declared: the `undeclared-error-response` control declares it and generates 40 files. crozier refuses the probe by default, with `--enum-type literals` and with `--fern-strict`. In the same three modes it generates the control, and also the probe with the response inlined.

**Ruling `empty-sdk-refused` (the user's design review, 2026-11-01).** crozier
refuses, in default and `fern-strict` modes, every document the certified pair
turns into an empty SDK, because an empty SDK is useless and crozier refuses
rather than writes one. This is an intended departure from the pair's exit 0,
recorded under [Intended departures](../README.md#intended-departures). Each
document below was run through the certified pair on its exact bytes, SHA-256
verified, and each wrote the 35-file empty SDK. crozier refuses each with this
class in both modes:

- A response `$ref` into another path's definition: APIs.guru DigitalOcean,
  ogcincubator's dggs and jeffmikels' pro7.9.
- A parameter `$ref` into another path's definition: propresenter-remote and
  Codat's sync-for-expenses.
- An undeclared `components/responses` entry: both Setu documents.

The measurements are
[`crozier-refuses-path-pointer-ref`](../../fern-measurements/handed-off/empty-sdk-documents/crozier-refuses-path-pointer-ref/README.md),
[`unresolved-reference`](../../fern-measurements/handed-off/empty-sdk-documents/unresolved-reference/README.md) and
[`undeclared-error-response`](../../fern-measurements/handed-off/empty-sdk-documents/undeclared-error-response/README.md).
arm-server and both PagerDuty documents, whose responses `$ref` a request body
component or a `$defs` entry, are measured in
[`response-outside-responses`](../../fern-measurements/handed-off/empty-sdk-documents/response-outside-responses/README.md).

One pointer into `#/paths/` is not a refusal. A header `$ref` naming another
operation's response header resolves at the pair, which generates the whole
SDK, so crozier now generates it too (`path_header_pointer` in
`src/document_refusals.rs`). A header pointer naming no header stays refused.

A schema `$ref` to a relative file that does not exist is not this class
either: the pair types it `typing.Any` and generates. crozier does the same, and
writes one `warning:` line per reference
([`missing-relative-file`](../../fern-measurements/handed-off/empty-sdk-documents/missing-relative-file/README.md)). A missing file
named by a security scheme, a response or a parameter stays refused here.

The evaluation below was written at Fern CLI 5.67.1 / fern-python-sdk 5.20.0. Where it cites a committed shape, that shape's log is now the 5.163.1 measurement and its verdict is its role's; a population count or a Fern log named there is that pair's. The Fern logs listed under *Dated history* were taken at 5.67.1 and are kept as that record; no claim about 5.163.1 rests on them.

Baseline: `2b046a72f1fb687c5ef2399d492a5fd2b57cab3b`. No SDK repairs were
made to qualify a document for generation. Logs use CPython 3.12.3, mypy 1.13.0
and the generated `pyproject.toml` configuration with its dependencies installed.

The [probe log](evaluation-logs/probe.log) shows a successful package/client
import and zero mypy errors. Its declared required `BearerAuth` points to a
missing document. The [wire journey](evaluation-logs/probe.wire.log) shows that
the client exposes no credential argument and silently sends `GET /probe`
without Authorization, parsing its declared empty 200 as `None`. It cannot
honor the unresolved security declaration; treating it as no authentication
produces misleading output, so the probe fails the useful-wire requirement.

One population representative, [ccfos/huatuo,
`2e49fdc63bcf90614020270c9648b47cb634aad678ac045ba75cef775da8f6d1`](evaluation-logs/population.log),
also imports but has **62 mypy errors** in four files. Its required BearerAuth
points to `../components.yaml`. The [wire trace](evaluation-logs/population.wire.log)
sends `GET /openapi.json`, parses the declared JSON object, and exposes neither a
credential argument nor Authorization. The generation/type-check log records
the immutable source URL and digest. Both the typing errors and the silently
unauthenticated request independently disqualify it; further representatives
cannot rescue this class under the dispatch's conjunction rule.

The detector examines Non-Schema Reference Objects before normalization, not
Fern's source: missing relative documents, missing local targets and targets
outside the reference object's corresponding component collection are refused.
Schema and Path Item references have distinct measured behavior and are left to
their existing handling. Example/default/extension payloads are not Reference
Objects. Canonical ignore precedence uses the existing schema accessor.

Replacing the probe reference with an inline bearer scheme restores generation
with identical bytes in both modes. The [real binary recovery test was observed
failing before the detector](evaluation-logs/refusal-e2e-red.log), with the
unrelated service-auth diagnostic instead of the required reference diagnostic.
The final registry gate also checks the refusal's exit, empty output and strict
cause. [Population refusal evidence](evaluation-logs/population-refusals.jsonl)
records the retrievable documents in both modes; the registry's strict counts
and exits are derived from those runs.

YAML response status keys may be numeric. A refused population document also
contains a numeric bound beyond `u64`; the detector's structural reader can
inspect its references without changing the SDK loader's numeric contract.
Its non-reference numeric bound is ignored by this structural reader only.

[Unit mutation evidence](evaluation-logs/reference-unit-induced-red.log)
shows both the reference exemption/diagnostic test and escaped-pointer test
failing when their guarded behavior is disabled. [Additional mutation
evidence](evaluation-logs/reference-drift-induced-red.log) shows the auth
importer drift gate and the ignore-precedence CLI journey failing when their
behavior is disabled. All mutations were reverted before the final tests.
The auth predicate remains reconciled to the actual IR importer without
changing emitted SDKs. Service classification deliberately follows Fern
importer groups, rather than IR module flattening; the site-scoped lint
rationale at that grouping loop states this distinction.

A response Reference Object naming a parameter component is also a reference
into the wrong component collection, even when that parameter exists. Its
CLI recovery journey refuses it and generates when the response is inlined;
the [refusal assertion failed against the preserved starting binary](evaluation-logs/response-parameter-reference-e2e-red.log).

The accepted Groupe PSA corpus supplies a component-only response alias into
`#/x-fragment/general_error_fragment`. The [isolated Fern measurements](evaluation-logs/fern-response-fragment.log)
and [description-free control](evaluation-logs/fern-response-fragment-pure.log)
both pass check and generation. Unused response definitions are therefore not
eagerly traversed; operation response Reference Objects retain their checks.
The [CLI assertion failed before this restriction](evaluation-logs/response-component-fragment-e2e-red.log).
The accepted control generates identical bytes in both modes, while moving the
fragment reference onto the operation refuses. After this restriction, all 42
retrievable unresolved-reference documents still refuse in both modes.

The refusal boundary requires an unresolved document: providing the relative
security-scheme file is a [Fern-accepted control](evaluation-logs/fern-present-security-reference-check.log),
with [successful generation](evaluation-logs/fern-present-security-reference-generate.log)
writing 36 files. The first detector still rejected that control as undefined
auth; its [real CLI recovery assertion failed](evaluation-logs/present-security-reference-e2e-red.log).
The auth detector inspects relative scheme declarations, and since issue #351
the loader resolves a present one too (`crate::refs::resolve`), so the client
keeps the credential the referenced scheme declares: the CLI journey proves the
SDK identical, file for file, to the one from the same scheme declared inline,
and corpus row 309 (`huatuo-node-tree`, the source tree of this class's HuaTuo
representative) byte-matches Fern's tree with its bearer `token`
([Fern's check and generate over that tree](evaluation-logs/fern-huatuo-node-tree.log)). A [chained bearer declaration](evaluation-logs/fern-present-security-chain.log)
is also accepted, while a [referenced cookie declaration](evaluation-logs/fern-present-security-unimported.log)
retains Fern's service-auth refusal. The CLI journey covers all three and proves
identical emitted bytes between modes and between the two accepted declarations.
[Disabling chain traversal made the assertion fail](evaluation-logs/chained-security-reference-e2e-induced-red.log).
The reader canonicalizes file paths and guards cycles; [a mutation falsely
accepting a cycle failed its real-files unit test](evaluation-logs/security-reference-cycle-unit-induced-red.log).

## Dated history

Taken at Fern CLI 5.67.1 / fern-python-sdk 5.20.0, over a document never committed or one since re-measured in `shapes.tsv`:

- [`evaluation-logs/fern-huatuo-node-tree.log`](evaluation-logs/fern-huatuo-node-tree.log)
- [`evaluation-logs/fern-present-security-chain.log`](evaluation-logs/fern-present-security-chain.log)
- [`evaluation-logs/fern-present-security-reference-check.log`](evaluation-logs/fern-present-security-reference-check.log)
- [`evaluation-logs/fern-present-security-reference-generate.log`](evaluation-logs/fern-present-security-reference-generate.log)
- [`evaluation-logs/fern-present-security-unimported.log`](evaluation-logs/fern-present-security-unimported.log)
- [`evaluation-logs/fern-response-fragment-pure.log`](evaluation-logs/fern-response-fragment-pure.log)

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.
