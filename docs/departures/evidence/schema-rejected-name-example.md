# A string example written as its own name

Where a string parameter or property declares no example Fern uses, Fern's
worked example passes the parameter's or property's own name as its value,
whatever the schema says. discord's `SnowflakeType` is
`{type: string, pattern: "^(0|[1-9][0-9]*)$", format: snowflake}`, and its
committed golden (Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3,
corpus row `discord-com`) passes `guild_id="guild_id"` 186 times in
`src/fern/client.py` and 93 times in `reference.md`; the pattern rejects every
one. The API answers a call shaped like the example with a 4xx, so the example
is invalid for its own schema: a defect under the defect rule.

crozier writes, in this order, the schema's own declared example, its declared
`default`, each only when the schema accepts it, or a value constructed to
satisfy every in-scope keyword: `"0"` here, the shortest string the pattern
matches. The argument, its place and every other line are Fern's. Every value
this departure repairs is a `schema-rejected-name-example` row of
[the inventory](invalid-example-values/inventory.tsv).

## Executed evidence

Generated and validated on 2026-10-25 with crozier at this change, Python
3.14.7 and jsonschema 4.26.0, whose format assertions the
[validator](invalid-example-values/validate.py) completes with the standard
library where jsonschema needs an optional package:

```sh
crozier generate python --spec tests/fixtures/corpus-sources/discord-com/openapi.json \
  --output /tmp/discord --package-name fern --project-name default_package_name --no-config
python3 docs/departures/evidence/invalid-example-values/validate.py \
  tests/fixtures/corpus-sources/discord-com/openapi.json /components/schemas/SnowflakeType \
  tests/fixtures/discord-com/expected/src/fern/client.py:9367 \
  /tmp/discord/src/fern/client.py:9367 guild_id
```

It exited 0 and reported:

```text
fern guild_id='guild_id': rejected: 'guild_id' does not match '^(0|[1-9][0-9]*)$'
crozier guild_id='0': accepted
```

The same holds for a `format` the name does not satisfy: discord's
`sender.html_url` (`format: uri`) is `"html_url"` in Fern's examples and
`"https://example.com"` in crozier's.

## The rule

The comparison's rule reads the parsed source document. It accepts an example
line of `README.md`, `reference.md` or a client module's docstring only where
the two lines differ in literals alone, Fern's literal is the name of a
parameter or property the document declares, that node's schema rejects it,
and crozier's is the value the repair chooses for that schema.
`each_rejected_example_rule_accounts_for_its_repair_and_nothing_else` in
`src/departures.rs` holds that a replacement the schema rejects, a change to a
value the schema accepts, the same change outside a documented example, and a
comparison without the source document all still fail.

## A path parameter renamed beside a body property

Some path parameters share a name with a property of the same operation's body.
The method takes such a parameter as `<name>_path_param`, and the rule reads
that keyword as the parameter. Two examples follow.

- **Witness.** The capability-evaluations API's `POST
  /v1/capability-evaluations/{evaluation_id}/executions` has a path
  `evaluation_id` (`format: uuid`) beside a body `evaluation_id`.
- **The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0).** Its
  `reference.md` and `capability_evaluations/client.py` docstrings pass
  `evaluation_id_path_param="evaluation_id"`, which is not a UUID.
- **crozier.** It passes the format's sample
  `d5e9c84f-c2b2-4bf4-b4b0-7ffd7a9ffc32`, a valid UUID.

The case is
`a_renamed_path_parameter_s_rejected_name_is_repaired_under_its_new_keyword` in
`src/departures.rs`.

## A renamed path parameter's declared example

openmeter's `api/openapi.yaml` and `api/openapi.cloud.yaml` (`ec733eac0c7c`,
`e38935942578`) declare `POST /api/v1/apps/{id}/stripe/webhook` with a path `id`
(`pattern` of a ULID, `example: 01G65Z755AFWAKHE12NY0CQ9FH`) beside a body `id`.
The certified pair (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) renames the
argument `id_path_param`, drops the declared example and passes the renamed
name, `"idPathParam"`, which the pattern rejects. crozier passes the declared
ULID. The rename alone does not drop the example: the body's
`data.object: {}`, a required typeless property, leaves Fern's importer without
an example, and its fallback names every argument. In the measured document
[`spec-pool-departures`](../../fern-measurements/worked-examples/spec-pool-departures/openapi.yml)
the pair passes `"idPathParam"` for `app_webhook`, whose body requires
`payload: {}`, and the declared ULID for `rename_app`, the same operation without
it; its rows in `tests/fixtures/departures-ledger.tsv` pin the repair.
The index counts `{name}PathParam` among a path parameter's names, so
the repair is recognised; `compare_explains_the_pair_s_calls_by_their_departures_and_nothing_else`
in `crates/crozier-e2e/tests/e2e/spec_pool_examples.rs` drives it through
`crozier compare`.

## A wrapped list beside another departure's argument

hearthchain's `Transaction` body (`4fbb31b4d457`) requires `proofs`, a list of
128-digit hexadecimal `Proof`s declaring no example, and two read-only
properties crozier passes (`allof-required-body-argument`). In its client
docstrings the pair writes `proofs=["proofs"],` on one line; crozier's valid
128-character value wraps over three lines, followed by those two arguments.
`rejected_examples::wrapped_repeated_item_region` pairs the wrapped list with
Fern's one line where the line before is the one the alignment pairs and the
line after is no deeper than the list on either side, so the next argument is
left to its own rule.

## A repaired argument crozier writes elsewhere in the constructor

In the cached witness `68028386d898…` (gap
`example-value:68028386d898/pattern-rejected-amount-placeholder-in-reordered-call`),
`PositiveAmount` (`type: string`, `pattern: ^\d+(\.\d+)?`) types the
`amount` of `PublicBlockchainTransactionDestination`,
`IbanTransferDestination` and `PeerAccountTransferDestination`. In
`reference.md` the pair writes `amount="amount"` first in each constructor.
crozier writes its repair, `amount="0"`, last in the constructor, in a keyword
order that ruling g4 keeps as a residual of its own. The line rule never sees
the two lines paired. `rejected_examples::moved_line_region` judges the same
repair across the move, in two steps. First it puts Fern's line back in Fern's
place, after the line paired with Fern's line above it. Then it drops
crozier's repaired copy, which now stands in the same constructor beside an
exact copy of Fern's line. Each step requires that both lines pass the same
keyword at the same indent, within the constructor opened by a paired line,
and that `holds` accepts the pair. A moved value the schema also rejects is
refused.

The spec-pool witness search measured two more spellings, which the recogniser
missed until #1159. The closeout re-measure of 2026-12-27
(`docs/byte-match-ledger-measurements/comparisons.tsv`, 0 files differing in both
enum modes) explains each by this departure:

| gap | document | what the recogniser reads |
|---|---|---|
| `output:4fbb31b4d457/wrapped-docstring-call-departure-unrecognised` | hearthchain/node-jvm (`4fbb31b4d457`) | a repaired `proofs` item in a docstring call that Ruff wraps over three lines |
| `output:e38935942578/renamed-path-param-declared-example-dropped` | openmeter's cloud API (`e38935942578`) | a path parameter renamed `id_path_param`, passed its declared ULID where the pair passes the placeholder `"idPathParam"` |
| `output:ec733eac0c7c/renamed-path-param-declared-example-dropped` | openmeter's API (`ec733eac0c7c`) | the same |

## Two calls that end alike

A game's administration API (sha256 prefix `2fe49c51`) has two operations of one client
taking the same pool, whose `items` are UUIDs. The stored tree (the certified pair, Fern
CLI 5.216.0 / fern-python-sdk 5.42.0) works `items=["items", "items"]` in both, which
the `uuid` format refuses, and crozier repairs both, over several lines. The rule paired
the second repaired list with Fern's first line again. It now skips a Fern line already
paired.

The journey `comparison_rules::two_calls_ending_alike_each_keep_their_repaired_list`
holds the rule, with a near miss it reports.

The [measurement record](../../byte-match-ledger-measurements/causes.tsv) holds this gap
as `output:2fe49c51ba80/repeated-wrapped-name-example-overlaps`.
