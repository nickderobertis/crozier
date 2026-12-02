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
- an array's `minItems` or `maxItems`;
- `format` `date`, `date-time`, `time`, `uuid`, `email`, `uri`, `url`
  (an http, https or ftp URL), `byte` (base64), `duration` (ISO 8601),
  `ipv4`, `ipv6` or `hostname`, and the `int32` and `int64` ranges;
- a scalar's `oneOf` or `anyOf`, where every alternative is decidable here (no
  nested composition, no not or if keyword, every reference resolving) and
  one of them admits the value's JSON type: the value must satisfy exactly
  one alternative's (`oneOf`) or at least one's (`anyOf`) type and keywords
  above. Its constraint column holds the keyword, an equals sign and the
  count of members, such as oneOf=2.

Any other keyword or format neither rejects a value nor blocks a repair.
`not` is among them, and so is a `oneOf` or `anyOf` read on a list or an
object. A `date` or `date-time` property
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
  keeps Fern's member only there. Every golden comparison proves each such
  row again from the parsed source document
  (`Context::admits_nothing`), and fails where the proof does not hold.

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
passes, because the body's schema demands it
(`unsatisfied-body-example-arguments`), or of a field only crozier's model
holds (`empty-object-query-example`), is no value Fern wrote and has no row.
`the_inventory_holds_to_its_format_and_names_only_compared_goldens` holds the
file to this format.
