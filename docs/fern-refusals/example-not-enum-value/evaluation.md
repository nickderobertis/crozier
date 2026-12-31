# example-not-enum-value: refuse

## Widened for the downloaded specs Fern refuses (2026-12-30, Fern CLI 5.216.0 / fern-python-sdk 5.42.0)

An error's example outside its enum is refused in both modes
([`error-example`](error-example-probe.yml); `617d3880`), and one its enum lists
generates ([`error-example-listed`](error-example-listed-control.yml)).

## Gap-ledger shape at Fern CLI 5.216.0 / fern-python-sdk 5.42.0

Decision: **refuse**, widened by one shape the certified-pair gap ledger
found on a document the pair refuses at `fern check` and crozier generated:
Bosch Rexroth's networkmanager v1.12.2 (`b597b5e6664a…`, `"action" is not a
valid example for this enum`). A component's `allOf` of `$ref`s declares one
property twice, as a plain string in an earlier member that requires it and
names it its `discriminator.propertyName` (`Task.action`), and as a string
enum in a later member (`TaskPing_allOf.action: [ping]`). Fern's example
builder takes each property from the earliest member declaring it, so the
example is the string's (its `example`, else the property's name), and the
check validates it against the enum. Each condition is held by a document the
pair generates: the same document's v1.10.3 (`898b849b…`) and v1.9.1
(`92449b40…`), whose `Task` discriminates on `action` but requires nothing;
the `union-inheritance/inlined-chain-inheritance` measurement's `KilnPlate`,
whose base requires `plateType` with no discriminator; and the
`type-lowering/inherited-discriminator-tags` measurement's `GroomingTask`. The
journey is `gap_ledger_refusals`'s, beside the first two as controls. No
population document's strict verdict moved.

## Component collisions retired at Fern CLI 5.216.0 / fern-python-sdk 5.42.0 (#991)

Decision: **refuse**, narrowed. Two components Fern names alike (`Thing_Item` and `ThingItem`) are one type to
the pair, the later declaration, and its check validates its example of the
earlier one, reached from a response, against that later one. crozier gives
each component its own class (the
[`colliding-component-own-class`](../../departures/evidence/colliding-component-own-class.md)
departure), so such a document is valid OpenAPI and the refusal only Fern's
limitation: crozier no longer refuses it, in either mode, with or without
`--fern-strict` (#991). An inline schema taking a component's name still
refuses: crozier types it with that component, as Fern does.

Its probe is no collision and stands. The first-letter-case enum twins of [`crozier-refuses-type-name-collision`](../../fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision/README.md) (`Mode` beside `mode`) now generate in both modes, the later `Mode` keeping the pair's name and the earlier its own `Mode2`; an inline enum taking a component's name and the merged member enum still refuse.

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

## Widened for the document-acceptance area (2026-11-01, Fern CLI 5.163.1 / fern-python-sdk 5.41.3)

Two components whose names differ only in their first letter's case are one type to the certified pair, the later declaration. Where an operation answers the earlier of two such enums and the later drops the earlier's first value (Fern's example of it), the certified pair refuses `"WALK" is not a valid example for this enum`; crozier now refuses that document with this class in both modes, through the same component-collision check that already refused the object case as `example-unexpected-property` ([`crozier-refuses-type-name-collision`](../../fern-measurements/handed-off/document-acceptance/crozier-refuses-type-name-collision/README.md), `first-letter-referenced-enum-control`). An earlier enum whose first value the later keeps generates ([`never-compared-type-name-collision`](../../fern-measurements/handed-off/document-acceptance/never-compared-type-name-collision/README.md)). Decision otherwise unchanged: **refuse**, in both modes.

## At Fern CLI 5.163.1 / fern-python-sdk 5.41.3

Decision: **refuse**, unchanged. The [probe record](fern-refusal.txt) is measured at this pair. Its 4 probe and 6 control shapes are measured at this pair too ([`shapes.tsv`](../../openapi-surface/fern-refusals/shapes.tsv)): a `-probe` is a shape Fern refuses, a `-control` one it generates from, and each `evaluation-logs/fern-<shape>.log` holds that measurement. The population carries the class on 50 documents at this pair, as at Fern CLI 5.67.1. crozier's release build refuses 50 of the 50 retrievable ones under `--fern-strict` ([`documents.tsv`](../documents.tsv)).

The evaluation below was written at Fern CLI 5.67.1 / fern-python-sdk 5.20.0. Where it cites a committed shape, that shape's log is now the 5.163.1 measurement and its verdict is its role's; a population count or a Fern log named there is that pair's.

Baseline: `2b046a72f1fb687c5ef2399d492a5fd2b57cab3b`. No SDK repair was
made to qualify this class. Checks use CPython 3.12, mypy 1.13.0 and the
generated `pyproject.toml`'s own configuration with its dependencies installed.

The [probe output](evaluation-logs/probe.log) imports its package and client
and has **zero mypy errors**. Its [public-client journey](evaluation-logs/probe.wire.log)
sends `GET /activities` with no body and parses both declared `kind` values
(`FILL`, `ACATC`) into `ActivityKind`. The probe alone would qualify the class.

Two population representatives from different publishers disqualify it:

- [Alpaca's broker description (sourcegraph, `0f91f138…`)](evaluation-logs/population-alpaca.log),
  the document the probe was isolated from, imports but reports **362 mypy
  errors**. Fern's diagnostic there is `TradeActivity.type`'s first value
  `fill` validated against `ActivityType`, the component its inline enum is
  named like once `Activity`'s `allOf`/`oneOf` merges it. The baseline's
  `Activity` declares only `account_id`, `activity_type` and `id`; its
  [journey](evaluation-logs/population-alpaca.wire.log) parses a declared trade
  activity with `type`, `qty` and `symbol` left untyped. Declared fields are
  dropped.
- [General Translation's API (github-code-search, `a43acb95…`)](evaluation-logs/population-general-translation.log)
  imports but reports **486 mypy errors**.

The class is `refuse` in both modes. No generated SDK changes.

## What Fern rejects, and what it lets through

Refused shapes, each a committed `*-probe.yml` with its Fern log, detected by
the shared example-value walker (`src/document_refusals/examples.rs`):

- a string outside a string enum in `x-fern-examples` — a response body (the
  probe), a request body
  ([fern-examples-request](evaluation-logs/fern-fern-examples-request.log)) or a
  query parameter
  ([fern-examples-query](evaluation-logs/fern-fern-examples-query.log));
- a tagged operation answering a `$ref`'d JSON object, whose optional header
  `$ref`s a string enum not listing the header's name: Fern passes the header
  its own name, whatever example or default is declared (Intercom's
  `Intercom-Version`, General Translation's `gt-api-version`;
  [header-name-enum](evaluation-logs/fern-header-name-enum.log));
- an inline enum of a `oneOf` member merged into an `allOf` owner, named like a
  later string enum component that lacks its first value
  ([merged-member-enum](evaluation-logs/fern-merged-member-enum.log)).

Accepted near misses, each a committed `*-control.yml` whose Fern log exits 0
and which the CLI journey generates identically in both modes:
[a written media example's enum value is not checked](evaluation-logs/fern-written-enum.log),
[a query parameter `$ref`ing the enum](evaluation-logs/fern-query-enum-reference.log),
[a tag equal to the `operationId`](evaluation-logs/fern-tag-equals-operation.log),
[a header name the enum lists](evaluation-logs/fern-header-name-in-enum.log),
[an untagged operation](evaluation-logs/fern-untagged-header.log), and
[`x-crozier-examples`, which pinned Fern does not read](evaluation-logs/fern-crozier-examples.log).

The [probe assertion failed with only its predicate disabled](evaluation-logs/refusal-e2e-induced-red.log)
(the probe generated 39 files), and passed again once restored. The corpus
byte-match passes with `fern-strict` off and on (189 tests each).

[All 50 population documents](evaluation-logs/population-refusals.jsonl),
measured with the finished detector, were retrieved at their digests and
refused in both modes: exit 1, no files, one class/element stderr line and the
strict cause when applicable. Four are refused by this class; the rest by
another registered class or example-value rule that fires first.

**Historical.** This record was measured at Fern CLI 5.163.1 /
`fernapi/fern-python-sdk` 5.41.3, the pair certified when it was taken; where it
says "the certified pair" it means that pair. It has not been re-measured at
the current certified pair, Fern CLI 5.216.0 / fern-python-sdk 5.42.0.
