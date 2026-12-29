# Worked-example values their own schema rejects

[`inventory.tsv`](inventory.tsv) lists every worked-example value Fern writes,
in the `README.md`, `reference.md` and client docstrings of every Fern tree a
golden comparison reads, that an in-scope keyword or format of the schema it
documents rejects — and what crozier writes there instead. The trees are the
population [`tests/fixtures/departures-ledger.tsv`](../../../../tests/fixtures/departures-ledger.tsv)
keys on: corpus goldens and their overlays, flat goldens, hand-written
fixtures, and the measurement and probe trees.

## How the values are found

Nothing here matches names or text. crozier's example writer knows the schema
behind every value it writes: each parameter, body field, model field and
alias carries the in-scope keywords of its source schema
([`src/example_values.rs`](../../../../src/example_values.rs)), read through
`$ref`s and `allOf` members, a discarded `allOf` included. After an example is
built, [`src/emit/example_repair.rs`](../../../../src/emit/example_repair.rs)
validates each scalar value, each list's length and items, each map's values and
each model constructor's fields against those keywords, and records every value
they reject with the line it lands on. crozier byte-matches Fern on every tree
before the repair, so the value the writer built is Fern's value; the golden
comparison checks that Fern's own line holds it.

A value is rejected when it fails one of these:

- a string's `pattern`, `minLength`, `maxLength`, `enum` or `const`;
- a number's `minimum`, `maximum`, `exclusiveMinimum` (3.1's number or 3.0's
  `true`), `exclusiveMaximum` or `multipleOf`;
- an array's `minItems` or `maxItems`, and `uniqueItems`, whose repeated
  items are dropped, the list padded back to `minItems` with distinct items
  where dropping them breaks it (constraint uniqueItems=true);
- `format` `date`, `date-time`, `time`, `uuid`, `email`, `uri`, `url`
  (an http, https or ftp URL), `byte` (base64), `duration` (ISO 8601),
  `ipv4`, `ipv6` or `hostname`, and the `int32` and `int64` ranges;
- a scalar's `oneOf` or `anyOf`, where every alternative is decidable here (no
  nested composition but one of objects alone, which admits no scalar —
  vocode's uuid voice beside a discriminated union of voice configs — no not
  or if keyword, every reference resolving) and
  one of them admits the value's JSON type: the value must satisfy exactly
  one alternative's (`oneOf`) or at least one's (`anyOf`) type and keywords
  above. Its constraint column holds the keyword, an equals sign and the
  count of members, such as oneOf=2.
- an object's schema, where no object satisfies it (the unsatisfiable
  schemas below): an `allOf` some name of which, required and declared by
  one part, a part closed to further properties and declaring others does
  not declare (constraint allOf= and the count of such closed parts), or an
  undiscriminated `oneOf` of objects each of whose members accepts only
  objects another, open member also accepts (oneOf= and its count).

Any other keyword or format neither rejects a value nor blocks a repair.
`not` is among them, and so is a `oneOf` or `anyOf` read on a list, and any
other reading of an object. A `date` or `date-time` property
crozier types as `datetime.date` or `datetime.datetime` is a constructed
object, not a string, and is not read.

## Columns

The first line is the header. Each row has eight tab-separated fields, and rows
sort by `golden`, `file`, `line` and `argument`:

| Column | Holds |
| --- | --- |
| `golden` | the Fern tree's path, spelled as the departure ledger spells it |
| `file` | the path inside that tree |
| `line` | Fern's 1-based line |
| `argument` | the keyword argument; inside a body, the dotted path to the value (`request.sender.html_url`), a list item as `[index]` |
| `fern_value` | the value as Fern writes it |
| `constraint` | the first rejecting keyword and its declared value, such as `pattern=^(0|[1-9][0-9]*)$` |
| `mechanism` | the id of the departure covering the row's mechanism, or `-` where none applies |
| `disposition` | one of the six below |

## Dispositions

- `repaired`: crozier writes a value the schema accepts instead: the
  specification's own declared example for that schema, else its `default`,
  each only when the schema accepts it, else a value constructed
  deterministically to satisfy every keyword above (for a `oneOf` or `anyOf`,
  the first value built from its alternatives in order — each one's declared
  example or default, or a value its own keywords accept — that the whole
  schema accepts). A declared value the
  schema rejects gives way first to Fern's own construction for its slot,
  where the schema accepts that. A list Fern writes empty takes the items the
  schema's own shape builds.
- `declared-in-spec`: the value is a list the specification spells out
  itself, which stays. A declared scalar is never kept invalid: it is
  `repaired`.
- `out-of-scope-keyword`: only a keyword or format outside the set above
  rejects the value.
- `residual-undecidable`: crozier cannot decide validity: a pattern it cannot
  compile, or a keyword behind a `$ref` that does not resolve.
- `residual-unconstructible`: a value may satisfy every keyword, but crozier
  cannot build one: a pattern holding a lookaround or backreference, a list
  Fern writes empty whose schema's shape builds no items, or a `uniqueItems`
  list whose padding would need distinct items crozier cannot build.
- `unsatisfiable-schema`: the schema provably accepts no value of the type it
  is generated as, so the specification contradicts itself and no value
  crozier could write is valid. crozier assigns it only with that proof: the
  view is complete, an `enum` or `const` names the only values allowed, and
  every one of them of the value's kind — none, for an integer whose `enum`
  lists only strings — is rejected by a keyword in scope or excluded by a
  `not` of nothing but an `enum` or `const`. The enum's own example selection
  (`pattern-narrowed-enum-example`) reads the whole schema the same way and
  keeps Fern's member only there. An object's proof is one of two
  (`ValueConstraints::object_rejection`): a closed `allOf` part lacks a name
  the value must hold, or every member of an undiscriminated `oneOf` of
  objects is subsumed by another, open one — that member requires no name
  the first does not, and every name both declare it declares alike (the
  same scalar type, the same declaration otherwise, tag values it allows) —
  so every object holding natural values matches two members or none. A
  scalar property's own keywords are set aside in that reading: where only
  a contrived value (one breaking a property's keyword in all members but
  one) matches exactly one member, crozier keeps Fern's value rather than
  write it. A body argument is recorded once per call, at its first body
  argument (`request.audio_url`), and every argument of that body keeps
  Fern's value. Every golden comparison proves each such row again from the
  parsed source document (`Context::admits_nothing`), and fails where the
  proof does not hold.

Every row that is not `repaired` keeps Fern's bytes.

### The contradictory schemas

The `unsatisfiable-schema` rows are the specification's contradictions, not a
value Fern or crozier chose:

- APIs.guru's Visual Studio Online document
  (`registered-literals-apis-guru-openapi-directory-a0bd29a9`) declares
  `AzureLocation`, `ResourceSubtype`, `ResourceType` and `DiskType` as
  `type: integer, format: int32` with an `enum` of strings such as
  `"0 (Default)"`. No integer is one of them. Validated on 2026-11-21 with
  `validate.py` and jsonschema 4.26.0 against `ResourceSubtype` at
  `src/fern/vnet_pool_definitions/client.py:78`, it exited 1:

  ```text
  fern subtype=1: rejected: 1 is not one of ['0 (Default)', '2 (ShrunkBlob)', '3 (FullBlob)', '4 (UserParametersBlob)', '5 (PrebuildHash)', '6 (VnetInjected)']
  crozier subtype=1: rejected: 1 is not one of ['0 (Default)', '2 (ShrunkBlob)', '3 (FullBlob)', '4 (UserParametersBlob)', '5 (PrebuildHash)', '6 (VnetInjected)']
  ```

- The `dossier-status` measurements intersect `DossierStatus` (`draft`,
  `sealed`, `maxLength: 5`) with `pattern: ^(?!draft$).*$`: `draft` fails the
  pattern and `sealed` the length.
- The `harbour-window` probes give `Charter.window` `TideWindow` (`slack`,
  `flood`, `ebb`, `neap`) beside `maxLength: 4`, `not: {enum: [ebb, neap]}`
  and `pattern: ^(?!slack$).*$`: every member fails one of them.

- raybot's `CommandInputs` (the `inputs` of `POST /commands`) is a `oneOf`
  whose `StopInputs` and `ScanLocationInputs` branches are both bare
  `{type: object}`. Every object matches both, so no value matches exactly
  one. Validated on 2026-12-07 with `worked_calls_validate.py` (jsonschema
  4.26.0) over crozier's tree in both modes: the three calls of `POST /commands`
  are rejected with `{'key': 'value'} is valid under each of {'type': 'object'},
  {'type': 'object'}`. Re-validated at `4e0ef9d82f`, the three are still the
  only rejected calls, and the other 98 are accepted.
- AssemblyAI's `TranscriptParams` (`registered-literals-atacan-assemblyai-b306bf44`)
  is an `allOf` of two branches that each set `additionalProperties: false`
  over different properties. The required `audio_url` is then a property the
  other branch forbids. The five calls of `POST /v2/transcript` are rejected
  in both modes (`Additional properties are not allowed`).
- portfoliooptimizer.io's alpha and beta request bodies
  (`example-value:01a45aac0be5/overlapping-oneof-risk-free`) are a `oneOf`
  whose two branches differ only in an optional property (`riskFreeRate` or
  `riskFreeReturns`) and neither closes its properties, so every valid value
  matches both. At the closeout re-take (2026-12-10, crozier `e6dedc24d9`, the
  committed sweep with security stripped) its 2 calls are rejected in
  `python-enums` and `literals` for that cause; the golden byte-matches, so the
  call is the pair's.
- Harbor's control API (`harbor-hf-control`) declares `reviewed_confirmation`
  as a bare `{const: true}`, which Fern types as a string and documents as
  `"reviewed_confirmation"`. No string is `true`.

The object rows, one proof each (members as `name {required} (declared)`;
every member is open unless marked closed):

- AssemblyAI's `TranscriptParams`
  (`registered-literals-atacan-assemblyai-b306bf44`, and the `10ca68af`,
  `215ec23d` and jentic `2011299d` copies; `allOf=2`) is closed with no
  property of its own, over a closed part declaring only `audio_url` and
  requiring it, and a closed `TranscriptOptionalParams` that declares
  `speech_models` (required) and every option but not `audio_url`. A body
  holding `audio_url` breaks the second part; one without it, the first.
- Benchling's `EntryCreateAttachments` (`benchling-api-v2-alpha`, `allOf=2`)
  takes a closed `EntryCreate` requiring `name` and `folderId` and a closed
  `EntryAttachments` declaring only `attachmentText` and `attachments`; its
  assembly fragments are the `allOf` of a closed `AssemblyFragmentShared`
  and a bin part requiring `binId`, which the shared part does not declare.
- Raybot's `CommandInputs` (`raybot`, `oneOf=11`, e2f76bafaae4's
  command-inputs-required-missing) lists `StopInputs` and
  `ScanLocationInputs`, both `{} ()`: every object matches both, so none
  matches exactly one. Fern's `{"key": "value"}` stays.
- Portfolio Optimizer's alpha and beta bodies (`portfoliooptimizer.io`,
  `oneOf=2`, 01a45aac0be5's overlapping-oneof-risk-free) are
  `{benchmarkReturns, portfolios} (benchmarkReturns, portfolios,
  riskFreeRate: number)` and `{benchmarkReturns, portfolios}
  (benchmarkReturns, portfolios, riskFreeReturns: array)`: each requires
  what the other requires and declares the shared names alike, so the
  natural body Fern writes, with `riskFreeRate=0.01`, matches both; only a
  body breaking `riskFreeReturns`'s type in one would match one.
- Palo Alto's IPSec `lifetime` (`paloalto-remote-networks`, `oneOf=4`,
  2e2e9a87's empty-lifetime-oneof) is `{} (seconds)`, `{} (minutes)`,
  `{} (hours)` and `{} (days)`, each an integer: Fern's `{}` and the natural
  `{"seconds": 180}` match all four.
- Notehub's alert route (`registered-literals-blues-notehub-js-9c5b2b63`,
  `oneOf=3`, 9c5b2b63a991's empty-alert-route-oneof) is
  `SlackWebHookNotification {} (message_type, text, url)`,
  `SlackBearerNotification {} (channel, message_type, text, token)` and
  `EmailNotification {} (email)`: no member requires a name, and those both
  Slack members declare they declare alike, so any natural route matches
  at least two.
- OpenEPCIS's passport body (`openepcis-dpp-ready`, `oneOf=2`,
  cf7b3e6ef5a6's overlapping-oneof-compressed-full) is
  `DigitalProductPassportCompressed` (the `DppEnvelope` and an open object)
  and `DigitalProductPassportFull` (the same envelope and an optional
  `elements` array): both require the envelope's seven names, so the
  compressed body Fern writes matches both.
- Webflow's item publish body (`webflow-v2`, `oneOf=2`, a765cfec420d's
  publish-item-oneof-ambiguous) is `{} (itemIds)` and `{} (items)`: Fern's
  `ItemIDs(item_ids=[…])` matches both.
- Otoroshi's `AuthModuleConfig` (`otoroshi`, `oneOf=5`) is five open
  configs requiring nothing and declaring no tag, so Fern's
  `OtoroshiAuthBasicAuthModuleConfig()` matches all five; MAIF's JWT
  `source` (`maif.local-otoroshi`, `oneOf=3`) is `InQueryParam {type, name}`,
  `InHeader {type, name, remove}` and `InCookie {type, name}`, each `type`
  and `name` a string, so Fern's `InQueryParam(name=…, type=…)` matches
  `InQueryParam` and `InCookie`.
- FLIR's focus body (`flir-camweb`, `oneOf=3`) is `{} (autofocus)`,
  `{} (distance)` and `{} (position)`, the last two integers: Fern's
  `DeviceFocusUpdateAutofocus()` matches all three.

One row of the same ruling falls outside that reading, is recorded
nowhere in the inventory, and keeps Fern's (the specification's own) value:

- Webflow's static-content nodes (`webflow-v2`, a765cfec420d's
  node-required-properties-missing; `pages.update_static_content`'s
  `nodes`) are a `oneOf` of six objects, each declaring `nodeId` as a
  string: `{nodeId, text}`, `{nodeId, propertyOverrides}`,
  `{nodeId, choices}`, `{nodeId, placeholder}`, `{nodeId, value}`, and
  `{nodeId} (nodeId, value, waitingText)`. The last requires only `nodeId`,
  so every documented node matches its own member and that one too. The
  only nodes matching exactly one member are the last member's holding no
  other member's required name — a node with no content to update — so the
  documented list stays rather than be stripped to one.

## Mechanisms

Fern's constructions are a string's own name, its fixed `"string"` and
`"value"` placeholders, a string its fallback writer sizes by the declared
lengths, the fixed numbers `1`, `1000000` and `1.1`, a list's fixed item count
(none, where it has no item to write), an enum's first member, and a declared
integer past 2^53 written as the double nearest it; beside them, Fern writes a
value the specification declares as it stands. Each but the enum's member and
the rounded integer is one `schema-rejected-*` `fern-defect` entry of
[`assets/departures.yml`](../../../../assets/departures.yml), whose rule in
[`src/departures/rejected_examples.rs`](../../../../src/departures/rejected_examples.rs)
reads the parsed source document. It accounts for a line only where Fern's
value is that construction's, a source schema rejects it, and crozier's is the
value that schema's repair chooses. An enum's first member is corrected, where
it can be, by the earlier `pattern-narrowed-enum-example` entry, and a rounded
integer by the earlier `int64-example-rounded-out-of-range` entry; their rows
name them. A declared value names `schema-rejected-declared-example`; where
crozier keeps a declared value over Fern's placeholder
(`declared-example-over-placeholder`) and the schema rejects both, the row is
Fern's placeholder's, under its own construction's entry. A declared list
crozier keeps names no mechanism.

## Regenerating it

```sh
just departures-ledger
```

The recipe ([`crates/crozier-e2e/departures-ledger.sh`](../../../../crates/crozier-e2e/departures-ledger.sh))
regenerates the inventory in the same pass as the departure ledger: every golden
comparison runs with `CROZIER_RECORD_EXAMPLE_INVENTORY` set and records its
golden's rows instead of checking them, and `write_example_values_inventory`
merges them. Review the diff before committing it; never edit a row by hand.

Outside that recipe every golden comparison holds its golden's rows to what it
finds, as it holds the ledger's, so a stale or missing row fails the comparison
that reads the golden
([`crates/crozier-e2e/tests/e2e/example_values_inventory.rs`](../../../../crates/crozier-e2e/tests/e2e/example_values_inventory.rs)).
A repaired row also fails it unless its mechanism's departure was applied at
that line, which validates crozier's generated value against the source
document; a path parameter's scalar `oneOf` or `anyOf` repaired to its
declared example may stand under `anyof-path-param-schema-example` instead
(Supabase's `branch_id_or_ref`). A value of an argument only crozier's call
passes, because the body's schema demands it, or an object holding fields
crozier adds to Fern's construction for the same reason
(`unsatisfied-body-example-arguments`), or a value of a field only crozier's
model holds (`empty-object-query-example`), is no value Fern wrote and has no
row.
`the_inventory_holds_to_its_format_and_names_only_compared_goldens` holds the
file to this format.
