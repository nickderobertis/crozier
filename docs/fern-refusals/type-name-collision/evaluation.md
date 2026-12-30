# type-name-collision

## Widened for the downloaded specs Fern refuses (2026-12-30, Fern CLI 5.216.0 / fern-python-sdk 5.42.0)

Two shapes are the document's fault, and crozier refuses each in both modes:

- Two `operationId`s of one tag that name one request type
  ([`operation-ids-of-one-name`](operation-ids-of-one-name-probe.yml);
  Redocly's `deletePetBy"Id` and `delete\PetById`, `ba77a8ec` and `c071d2bd`).
  Fern names one request type for both. crozier wrote one method over the other.
  Names that stay apart generate
  ([`operation-ids-of-distinct-names`](operation-ids-of-distinct-names-control.yml)).
  In two tags Fern still refuses
  ([`operation-ids-of-one-name-two-tags`](operation-ids-of-one-name-two-tags-probe.yml)),
  but the document is sound and crozier writes two methods of two clients, so it
  generates.
- One `operationId`, which OpenAPI requires to be unique, in two tags, each
  taking a path parameter beside a body, inline or referenced
  ([`operation-id-in-two-tags-path-and-array-body`](operation-id-in-two-tags-path-and-array-body-probe.yml),
  [`operation-id-in-two-tags-path-and-referenced-body`](operation-id-in-two-tags-path-and-referenced-body-probe.yml);
  3GPP's `AmfContext3gpp`, `ded63f92`). Without the path parameter Fern names no
  request type
  ([`operation-id-in-two-tags-array-body`](operation-id-in-two-tags-array-body-control.yml),
  [`operation-id-in-two-tags-referenced-body`](operation-id-in-two-tags-referenced-body-control.yml)).

One shape is [a limit of Fern's in a document that breaks OpenAPI](../README.md#a-limit-of-ferns-in-a-document-that-breaks-openapi). A tag's body or response that is an `allOf` of a component
and an inline object restating one of its properties makes Fern lay
the component out in the tag's file, declaring its inline enums and objects a
second time ([`restated-parent-duplicate-operation-id`](restated-parent-duplicate-operation-id-probe.yml),
[`restated-parent-foreign-path-parameter`](restated-parent-foreign-path-parameter-probe.yml),
[`restated-parent-pathless-key`](restated-parent-pathless-key-probe.yml)). An
inline object that only adds or requires properties extends the component
([`extended-parent-duplicate-operation-id`](extended-parent-duplicate-operation-id-control.yml),
[`required-parent-duplicate-operation-id`](required-parent-duplicate-operation-id-control.yml)).
crozier points both uses at one type, so 17 sound documents with the shape are
`fern-limitation` rows; `01787936`, `5258d869`, `8cc92147`, `343e9266` and
`797ae6a0` break OpenAPI too and are refused.

## Widened for the downloaded specs (2026-12-29, Fern CLI 5.216.0 / fern-python-sdk 5.42.0)

Fern declares each error an operation answers (`BadRequestError` for a 400)
beside the root types. It steps aside for a component keyed exactly like the
error ([`exact-error-component`](exact-error-component-control.yml)) but not for
one only its cased name makes the same: `bad_request_error` is refused as already
declared, whether or not the 400's body names it
([`cased-error-component`](cased-error-component-probe.yml), the downloaded
`54f4fd60`; Gcore's `conflictError` is refused the same way, its
[check log](../../openapi-surface/fern-refusals/logs/e9e3e8c2e24db88e950ae00c1faf5cb82e43bd7853ac70d16757ac91dfd7bf45.check.log)).
crozier wrote both classes under one name; it now refuses the document, in both
modes.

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

Three shapes the certified pair declares once are no refusal: a multipart-only component's nested inline types, which crozier now moves off the root with the component; a component its SDK group places in a tag's package, which is its own declaration there ([`crozier-refuses-type-name-collision`](../../fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision/README.md)); and two components whose names differ only in their first letter's case, which the certified pair merges into the later declaration, refusing only where an operation's example of the earlier one fails against it — `example-unexpected-property` or `example-not-enum-value`, which crozier's example checks refuse first ([`crozier-refuses-type-name-collision`](../../fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision/README.md)'s `first-letter-*` probe and controls; [`never-compared-type-name-collision`](../../fern-measurements/handed-off/document-acceptance/never-compared-type-name-collision/README.md)). The class's probe and its other evidence still refuse. Decision otherwise unchanged: **refuse**, in both modes.

## At Fern CLI 5.163.1 / fern-python-sdk 5.41.3

Decision: **refuse**, unchanged. The [probe record](fern-refusal.txt) is measured at this pair. The population carries the class on 199 documents at this pair (104 at Fern CLI 5.67.1). crozier's release build refuses 199 of the 199 retrievable ones under `--fern-strict` ([`documents.tsv`](../documents.tsv)).

The evaluation below was written at Fern CLI 5.67.1 / fern-python-sdk 5.20.0. Where it cites a committed shape, that shape's log is now the 5.163.1 measurement and its verdict is its role's; a population count or a Fern log named there is that pair's. The Fern logs listed under *Dated history* were taken at 5.67.1 and are kept as that record; no claim about 5.163.1 rests on them.

Baseline: `2b046a72f1fb687c5ef2399d492a5fd2b57cab3b`. Decision: **refuse**.
No generator repair is made.

The probe imports but reports one mypy error under the generated pyproject configuration. GET /a and GET /b parse their declared fields, but both exported response types use GetThingResponse, creating an ambiguous public identifier. This fails both the type-check and identifier bar.
[generate](evidence/type-name-collision.generate.log), [import](evidence/type-name-collision.import.log), [mypy](evidence/type-name-collision.mypy.log), [wire](evidence/type-name-collision.wire.log)

Retrievable population representative `5d331361f37ae9aa5c3184c8033a37158ea686373c7ec67b79ccdf68aae12114` (source locator in generation log):
The representative imports but reports 72 mypy errors under its own generated pyproject configuration. The zero-error bar fails. A baseline HTTP journey sends both declared close-event PUT routes and parses both 204 responses as None.
[generate](evidence/5d331361f37ae9aa5c3184c8033a37158ea686373c7ec67b79ccdf68aae12114.generate.log), [import](evidence/5d331361f37ae9aa5c3184c8033a37158ea686373c7ec67b79ccdf68aae12114.import.log), [mypy](evidence/5d331361f37ae9aa5c3184c8033a37158ea686373c7ec67b79ccdf68aae12114.mypy.log)

Population wire journey: [real SDK HTTP boundary](evidence/5d331361f37ae9aa5c3184c8033a37158ea686373c7ec67b79ccdf68aae12114.wire.log).

All 104 retrievable population documents refuse with exit 1 and no output under strict mode: [measurements](evidence/population-strict.log).

Pinned Fern controls: [type-collision-different-context.pinned-fern](evidence/type-collision-different-context.pinned-fern.log), [type-collision-nested-exact.pinned-fern](evidence/type-collision-nested-exact.pinned-fern.log), [type-collision-nested-snake.pinned-fern](evidence/type-collision-nested-snake.pinned-fern.log), [type-collision-root-camel.pinned-fern](evidence/type-collision-root-camel.pinned-fern.log), [type-collision-root-exact.pinned-fern](evidence/type-collision-root-exact.pinned-fern.log), [type-collision-root-snake.pinned-fern](evidence/type-collision-root-snake.pinned-fern.log), [type-collision-same-module.pinned-fern](evidence/type-collision-same-module.pinned-fern.log).

Integration with the `documents` family (refusals-documents) measured one
boundary of the namespaced-enum rule. A tag or SDK-group enum named like a root
schema is refused as already declared for a query parameter
([same values](evidence/namespaced-query-enum-same.pinned-fern.log),
[different](evidence/namespaced-query-enum-diff.pinned-fern.log),
[tag](evidence/namespaced-query-enum-same-tag.pinned-fern.log),
[tag, different](evidence/namespaced-query-enum-diff-tag.pinned-fern.log)),
but pinned Fern checks and generates a header parameter's
([same values](evidence/namespaced-header-enum-same.pinned-fern.log),
[different](evidence/namespaced-header-enum-diff.pinned-fern.log),
[tag](evidence/namespaced-header-enum-diff-tag.pinned-fern.log)), as the
`generator-missing-type` header controls also show. Header-parameter enums,
named with the IR's own request-context helpers, are therefore exempt from
both namespace rules; the [CLI journey fails with that exemption removed](evidence/namespaced-header-enum-induced-red.log).
A reserved-expansion route `{+accountId}` draws both an unreferenced path
parameter and the camelCase collision from [Fern](evidence/reserved-expansion-path.pinned-fern.log);
the document-family check names it first.

The detector also covers a declared type name (`x-fern-type-name` or
`x-crozier-type-name`) that two component schemas resolve to. Pinned Fern
merges the two into one type. It generates the merge when the schemas are the
same: the authored probe
[`376-350-declared-type-name-shared`](../../openapi-surface/handwritten/376-350-declared-type-name-shared/)
holds Fern's tree, which crozier byte-matches. When they differ, its
`fern check` fails on the merged type's example: both components declaring the
name ([probe](evidence/376-350-declared-type-name-shared-differing.yml),
[pinned Fern](evidence/376-350-declared-type-name-shared-differing.pinned-fern.log)),
and one declaring a name the other holds as its key
([probe](evidence/376-350-declared-type-name-taken.yml),
[pinned Fern](evidence/376-350-declared-type-name-taken.pinned-fern.log)).
crozier refuses those two in both modes, naming both components.

The detector also covers an inline schema declaring a type name, which
crozier lifts into a type of that name. Fresh independently authored probes
were generated with CLI 5.67.1 and Python SDK 5.20.0 through
`tools/fern-goldens/generate-fern-fixture.sh` with its default settings. Pinned
Fern takes the declaration as the type already holding the name. An inline
enum declaring `Finish` beside an object component `Finish`
([probe](evidence/inline-declared-type-name-component.yml),
[pinned Fern](evidence/inline-declared-type-name-component.pinned-fern.log))
fails its check with `Expected example to be an object`. Two inline enums
declaring `Finish` with different values
([probe](evidence/inline-declared-type-name-inline.yml),
[pinned Fern](evidence/inline-declared-type-name-inline.pinned-fern.log))
fail with `"satin" is not a valid example for this enum`. These are name-only
faults: crozier refuses both in both modes, naming the operation, the type and
the schema already holding it, and never generates the inline schema under a
derived name. When the inline schema is the component's own
([probe](evidence/inline-declared-type-name-same.yml),
[pinned Fern](evidence/inline-declared-type-name-same.pinned-fern.log)),
Fern merges the two and generates; crozier references the component and
matches that tree. A distinct declared name beside the component
([probe](evidence/inline-declared-type-name-control.yml),
[pinned Fern](evidence/inline-declared-type-name-control.pinned-fern.log))
generates in both, and so does the hand-written `film-shot-planner` golden.

The detector also covers the request types of a `stream-condition` split. Pinned
Fern gives an operation declaring `x-fern-streaming`'s `stream-condition` two
methods, and it synthesizes a request type for each: `{Ctx}Request` and
`{Ctx}StreamRequest`. `Ctx` is the PascalCase of the SDK method name, or else
of the `operationId`. A component schema already holding either name is
`already declared in this file`. It does not matter whether the schema is the
operation's own body or any other component. These fresh probes show the
refusal at check and at generate:

- a body schema named `LookupRequest` for `operationId: lookup`
  ([probe](evidence/stream-split-request-name.yml),
  [pinned Fern](evidence/stream-split-request-name.pinned-fern.log));
- one named `LookupStreamRequest`
  ([probe](evidence/stream-split-stream-request-name.yml),
  [pinned Fern](evidence/stream-split-stream-request-name.pinned-fern.log));
- one named `FindRequest` for `x-fern-sdk-method-name: find`
  ([probe](evidence/stream-split-sdk-method-request-name.yml),
  [pinned Fern](evidence/stream-split-sdk-method-request-name.pinned-fern.log)).

The adjacent control checks and generates: the same `LookupRequest` body under
`x-fern-sdk-method-name: find`
([probe](evidence/stream-split-sdk-method-control.yml),
[pinned Fern](evidence/stream-split-sdk-method-control.pinned-fern.log)).
crozier byte-matches that control's tree. The fault is name-only: the document
is valid OpenAPI, and every operation, body and response in it would generate
if one name changed. Because the fault is only a name, crozier refuses it in both
modes, with `type-name-collision: POST /lookups stream-condition request type
LookupRequest collides with component schema "LookupRequest"`. It never
generates the split under a repaired name.

## Dated history

Taken at Fern CLI 5.67.1 / fern-python-sdk 5.20.0, over a document never committed or one since re-measured in `shapes.tsv`:

- [`evidence/type-collision-different-context.pinned-fern.log`](evidence/type-collision-different-context.pinned-fern.log)
- [`evidence/type-collision-nested-exact.pinned-fern.log`](evidence/type-collision-nested-exact.pinned-fern.log)
- [`evidence/type-collision-nested-snake.pinned-fern.log`](evidence/type-collision-nested-snake.pinned-fern.log)
- [`evidence/type-collision-root-camel.pinned-fern.log`](evidence/type-collision-root-camel.pinned-fern.log)
- [`evidence/type-collision-root-exact.pinned-fern.log`](evidence/type-collision-root-exact.pinned-fern.log)
- [`evidence/type-collision-root-snake.pinned-fern.log`](evidence/type-collision-root-snake.pinned-fern.log)
- [`evidence/type-collision-same-module.pinned-fern.log`](evidence/type-collision-same-module.pinned-fern.log)

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.
