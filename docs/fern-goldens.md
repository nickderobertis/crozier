# Maintaining Fern goldens

Every committed Fern reference crozier byte-matches against is Fern's output at
the certified pair `assets/scaffolding/metadata.json` declares. Two things keep
them current:

- **[Route A](#add-or-change-a-fixture)**, local: adding or repairing one
  fixture runs Fern on your machine and publishes nothing.
- **[The weekly run](#the-weekly-run)**, hosted: every Monday the **Fern
  goldens** workflow checks the newest Fern against every reference, and
  proposes the result as one pull request. It never pushes to `main`.
  [Route B](#route-b--a-dispatch-of-the-workflow-operator-only) is an
  operator's dispatch of it, at pinned versions or over a diagnostic subset.

Publishing a golden redistributes generated output derived from somebody else's
API document, so the source's licence has to permit it. Which licences do —
and which do not, and why each half was decided that way — is stated once, in
[`corpus-licensing.md`](corpus-licensing.md). Screen a candidate against it
before Route A or Route B spends a generate.

## One Fern run at a time on a host

Two Fern runs overlapping on one host spoil any measurement that has to run
alone, so Fern generations on a host run one at a time. **Every crozier Fern
entry point holds the host's Fern generation lock itself, so callers run those
entry points unwrapped.** Only a Fern run made outside them — a bare `fern`
invoked by hand — is wrapped in
`flock "${XDG_CACHE_HOME:-$HOME/.cache}/crozier/fern-generation.lock" <command>`.
Never wrap a crozier entry point in `flock` on that lock: the outer hold records
no holder, so the entry point waits on it and the two deadlock.

The entry points that hold it, each for its whole Fern interval — from its
first Fern check or generation to its end:

- `fern-references.py generate` (`just fern-references`), for the whole family;
- `fern-refusals.py`'s Fern-running subcommands (`measure` through
  `just fern-refusals-measure`, `probe`, `finding`, `shapes`, `confirm`,
  `reduce`), from the first Fern run to the command's exit;
- `weekly.py shard`, across its items;
- `fern-goldens generate` (`just fern-goldens-generate`) and `fern-goldens run`
  (`just fern-goldens`), across the generation;
- `generate-fern-fixture.sh`, around its Fern run, and the scripts looping over
  it, `fern-overlay-goldens.sh` and `generate-corpus-fixtures.sh`
  (`just fixtures-generate-corpus`), for their whole run;
- `witness_screen.py`'s Fern screen (`just witness-screen`, and
  `golden-reach-search.py screen`, which runs it), across its check and
  generation;
- `output-insensitive-remeasure.py`, from its first Fern generation to its end;
- `just test-fern-probe-refusal`, around its Nx run.

`certified_tree.py` takes no lock and needs none: publication is atomic and
first-wins, and each of its callers (`fern-references.py`,
`generate-fern-fixture.sh`, `witness_screen.py`) holds the lock while it runs
Fern.

**Nesting.** An entry point started inside another's hold shares that hold
rather than taking the lock a second time. The holder exports
`CROZIER_FERN_GENERATION_LOCK_HOLDER=<its pid>` and records that pid in
`fern-generation.lock.holder` beside the lock while it holds it; a process is
inside the hold when the variable it inherited names the recorded pid and that
pid is the process or one of its ancestors. Where the platform offers no
parent lookup (no `/proc` and no `ps`, as on Windows), the inherited variable
naming the recorded pid is the hold, so a nested entry point there shares its
parent's hold too rather than deadlocking on it; where a lookup exists but fails,
no ancestry is proven and the process waits. So `weekly.py shard` holds the lock
and each `fern-references.py generate` it starts, and each script that one
delegates to, runs inside the same hold. A variable leaked into an unrelated
process, or left over from a released hold, is not a hold. The one
implementation is
[`tools/fern-goldens/fern_generation_lock.py`](../tools/fern-goldens/fern_generation_lock.py)
(`hold()` for Python, `run --label L -- COMMAND` for shell); a new Fern entry
point takes it there and joins the cases of
`tools/fern-goldens-git/tests/fern_generation_lock_test.py`.

While another process holds the lock, an entry point prints one line naming the
lock and the holder's pid, then waits. A suite that drives an entry point with a
doubled `fern` sets `XDG_CACHE_HOME` to a scratch directory, so it never waits
on a real Fern run on the same host.

## Add or change a fixture

Before spending a generate on a shape, check
[`fern-limitations.md`](fern-limitations.md): it records, with the measured
evidence and the pair each measurement ran at, which shapes Fern discards,
ignores or refuses — a golden cannot pin a style Fern throws away — and which
candidate pools are exhausted.

Work on one corpus row at a time, through
[Route A](#route-a--the-local-docker-loop-any-agent): any agent or maintainer
with Docker and the `fern` CLI runs it end to end on one machine, with no push
and no remote state. The hosted workflow is no route for adding a fixture: it
publishes only a run over the whole inventory at a new Fern, and a
[Route B dispatch](#route-b--a-dispatch-of-the-workflow-operator-only) with `items` over one fixture shows what Fern
writes for it without changing anything.

### Route A and the weekly run resolve the same generator image and configuration

Verify this before trusting a locally generated golden, by naming where each
resolves each of the two. They agree because the weekly run regenerates every
item through the recipe Route A runs, with only the pair moved:

| | Route A (local) | the weekly run (hosted) |
|---|---|---|
| **generator image** | `just fern-goldens-generate --version X` → `tools/fern-goldens/fern-goldens` `generate()`, which validates `X` and passes it to the generator script | each shard moves `metadata.json` to the candidate pair and runs `fern-references.py generate <family> <item>`, which runs that same `fern-goldens generate --version X` for a `CORPUS.md` row |
| **generator config** | `tools/fern-goldens/generate-fern-fixture.sh`, which reads the fixture's row from [`fern-generator-config.txt`](../tests/fixtures/fern-generator-config.txt) and writes `generators.yml` | identical — the workflow has no generator-config input and no second config site |

Both therefore emit one `generators.yml` naming `fernapi/fern-python-sdk` at the
resolved version, and both apply the corpus-wide `pydantic_config.enum_type:
python_enums` that `generate-fern-fixture.sh` writes for every `expected/` golden
(crozier's default renders string enums as real `enum.Enum` classes). Only its `--enum-type literals` mode, which
produces the [literal-enum goldens](#literal-enum-goldens), leaves it unset. A fixture's own non-default settings — audiences,
`client_class_name`, `extra_fields` — reach the same block from
`fern-generator-config.txt`, so a golden generated locally is the artifact the
hosted run would have regenerated. A `CORPUS.md` row's provenance records that
row's settings (`fern_generator_config`), and a golden is current only for the
Fern CLI its own `.fern/metadata.json` records, so a changed setting or a new CLI
at the same generator version regenerates it rather than skipping it.

### Route A — the local Docker loop (any agent)

Needs Docker, the `fern` CLI, Rust, and Ruff; publishes nothing. `just setup-fern`
installs and starts what is missing (it also runs from the session-start hook, so
it is usually already done).

1. Create a feature branch. Add or update one numbered, eight-cell `CORPUS.md`
   row with its unique spec name, credential-free HTTPS source URL, and pinned
   source ref. A direct spec URL must end in `.json`, `.yaml`, or `.yml`. A
   multi-file source adds one `tree` record per document to
   [`corpus-remote-ref-pins.tsv`](../tests/fixtures/corpus-remote-ref-pins.tsv):
   repository-relative path, immutable URL at that row's commit, and SHA-256.
   Include the root document. The pin guard verifies the exact fetched file
   set, every digest, and that relative references stay within it. Fern receives
   those files under `openapi/` at their pinned relative paths; crozier receives
   the root at the same location in its cached tree. A generator setting no
   OpenAPI document can express needs no new spec: give the
   already-registered source a second row name and declare the setting for that
   name in `fern-generator-config.txt`.
2. Register the same name as a `Corpus` in `crates/crozier-e2e/tests/e2e.rs` with `unmatched: &[]`,
   add the `#[test]` that drives it, and — for a fetched `link-ok` spec — add its
   `just test-corpus-match` line;
   `every_registered_corpus_is_wired_into_the_gate` fails without both. Commit
   this registration on its own: it is a complete, reviewable change, and the
   golden it names does not exist yet.
3. Read the pin the corpus is on — every golden records the generator it was
   produced by, so take the version from provenance rather than from prose:

   ```sh
   pin=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["fern_python_sdk_version"])' \
     tests/fixtures/eos.local/expected/.crozier-fern-golden.json)
   ```

   Any managed golden's `expected/.crozier-fern-golden.json` answers the same;
   they agree, because a corpus-wide upgrade moves all of them together.
4. Generate the one fixture at that pin:

   ```sh
   just setup-fern                       # no-op when the prerequisites are there
   just fern-goldens-generate --version "$pin" --fixture <name>
   ```

   Always pass `--version`. Omitting it resolves the latest stable tag from
   Docker Hub, which turns a fixture add into a Fern upgrade. Success prints
   `generated <name> at fernapi/fern-python-sdk:<pin>` and installs
   `tests/fixtures/<name>/expected/` atomically, provenance included; failure
   leaves any prior golden untouched and writes a per-fixture log under
   `.local/fern-goldens/generation-logs/`.
5. Measure the first comparison with `just fixtures-gaps <name>`. It reports the
   exact divergent files as a ready-to-paste `unmatched` array.
6. Repair **Crozier** until that list is empty — never the golden. `just
   fixtures-diff <name> [<file-substring>]` prints the normalized diff of exactly
   the bytes the gate compares (`-` = Fern, `+` = Crozier). Re-run
   `just fixtures-gaps <name>` after each generator fix. Regenerating is only
   needed if the spec, the version, or the fixture's generator config changed;
   a Crozier fix does not invalidate the golden.
7. Prove it with the real gate rather than by eye: `just test-corpus-match`,
   which fetches every `link-ok` spec and runs every row's byte-match line,
   including the one step 2 added. Steps 5 and 6 are the fast inner loop — they
   perform the same comparison over one fixture — but this recipe is the tier CI
   runs, so it is what "byte-matched" means. Then commit the golden and the
   generator fix.

### Flat goldens

A fixture can also carry Fern's **flat** output as `expected-flat/`, beside its
packaged `expected/`. That is the tree `fern generate --local` writes to a
`local-file-system` output path without `--preview`, which crozier reproduces
with `--layout flat` (see [`matching.md`](matching.md#the-flat-layout)).
[`flat-goldens.txt`](../tests/fixtures/flat-goldens.txt) declares every flat
golden, and `crates/crozier-e2e/tests/e2e.rs::FLAT_GOLDENS` must list exactly its rows.

- **The script's layout option.** `tools/fern-goldens/generate-fern-fixture.sh --layout
  flat <fixture> <pin>` runs that local-file-system generation, strips comments,
  and installs the result atomically as `tests/fixtures/<fixture>/expected-flat/`.
  It refuses a fixture `flat-goldens.txt` does not declare. It runs Fern with no
  `FERN_TOKEN`, as the measurement did. The fixture's row in
  `fern-generator-config.txt` supplies its settings, as for the packaged form.
  `--layout packaged`, the default, is the unchanged `--preview` run into
  `expected/`.
- **Provenance** is the packaged form's with `"layout": "flat"` added: the
  vendored-spec record the script writes, or the manifest record `fern-goldens`
  writes for a `CORPUS.md` row. Packaged records carry no `layout` key, so no
  packaged golden goes stale over it.
- **Route A** for a hand-authored fixture: declare it in `flat-goldens.txt`, add
  its `FLAT_GOLDENS` entry and `flat_goldens!` test in `crates/crozier-e2e/tests/e2e.rs`, run the
  script's flat mode at the pin, then measure with `just fixtures-gaps
  <fixture>`. A flat golden whose directory has no spec names the fixture whose
  source it uses in its row's second column
  (`swagger-petstore-organization|swagger-petstore`).
- **`fern-goldens generate` and the weekly run** refresh the flat golden of
  every declared `CORPUS.md` row in the same generation as its packaged one,
  from the same fetched spec. The flat golden has its own currency check. A row
  whose packaged golden is current but whose flat one is stale regenerates only
  the flat one. A failed flat refresh keeps the prior `expected-flat/` and fails
  the item. Comparison needs no extra input: `just fixtures-diff <fixture>`
  reports the fixture's flat golden after its packaged one.
- **A fetched-spec flat test needs its `just test-corpus-match` line**, like its
  packaged sibling. `every_registered_corpus_is_wired_into_the_gate` fails without
  it.

### Literal-enum goldens

A targeted set of registered fixtures (`KINDS` in
`crates/crozier-e2e/tests/e2e/overlay_goldens.rs`, chosen so that together they reach every enum shape
crozier generates: named, inline-property, parameter, sanitized-name, optional
and nullable enums) also carries `expected-literals/`: Fern's output for the
same spec, pins and settings with
`pydantic_config.enum_type` left unset (fern-python-sdk's `literals` default),
which crozier reproduces with `--enum-type literals`.

- **It is an overlay of `expected/`.** Fern's literals output differs from the
  python-enums tree only where an enum appears, so the directory holds just the
  files whose bytes differ, plus `.crozier-overlay.json`: the Fern
  versions, and the `expected/` files Fern does not emit in that mode
  (`core/enum.py`). The gate in `crates/crozier-e2e/tests/e2e/overlay_goldens.rs` rebuilds the full tree
  as `expected/` minus those files plus the overlay, and compares it with the
  corpus's own residuals. The gate also fails when a listed fixture lacks the
  overlay, when an overlay sits outside the list, and when the overlay's Fern
  version differs from `expected/`'s provenance. Add a fixture to the set only
  for an enum shape the set does not yet reach.
- **Generate it locally**, after `expected/` is current:
  `tools/fern-goldens/fern-overlay-goldens.sh [--jobs N] --enum-type literals <fixture>...` runs
  `tools/fern-goldens/generate-fern-fixture.sh --enum-type literals` per fixture with the
  spec `expected/` was generated from (the vendored `openapi.yml`, the committed
  corpus source, or `just fetch-corpus` for a row with pinned remote refs), the
  version its provenance records, and its `fern-generator-config.txt` row. It
  needs what Route A needs and logs to `.local/fern-overlay/`.
- **The weekly run refreshes it** (the `overlays` family), in the same shard as
  the `expected/` it is reduced against and after it. After a local regeneration
  of `expected/`, rerun the script for the affected fixtures; the version check
  above names each stale one.
- **Other settings use the same mechanism.** `expected-default-max-retries/` is
  Fern with `default_max_retries: 0` for crozier's `default-max-retries: 0`, on
  `enum-query-param` and `openfigi.com`
  (`tools/fern-goldens/fern-overlay-goldens.sh --default-max-retries 0 <fixture>...`). It
  reaches only the root `client.py` and `core/client_wrapper.py`. A new setting
  gets a `KINDS` entry and the fewest fixtures that reach what it changes, never
  a copy of the corpus.

### Moving a remote-`$ref` pin forward

A corpus row whose document names another document by absolute URL is only
reproducible if that URL is immutable, so
[`../tests/fixtures/corpus-remote-ref-pins.tsv`](../tests/fixtures/corpus-remote-ref-pins.tsv)
records the substitution — `corpus_name`, the `mutable_url` upstream writes, the
`pinned_url` replacing it, and the SHA-256 of the bytes that URL serves.
`tools/corpus/fetch-corpus.sh` applies a row's records to the fetched document before
publishing it, so Fern generates from, and crozier byte-matches against, the same
pinned inputs. The manifest also records complete multi-file trees as `tree`
rows; those use one row revision and one digest per member.

The provenance rides along: `expected_state` writes those records into
`expected/.crozier-fern-golden.json` for a row that has them, and omits the key
entirely for a row that does not — which is what keeps every other golden
current, since `is_current()` byte-compares that file.

So the procedure is the ordinary one, and the manifest is its only input:

1. Edit the row's record — the new `pinned_url`, and the `sha256` of the bytes it
   serves (`curl -fsSL <pinned_url> | sha256sum`).
2. Run `just lint-corpus-remote-ref-pins`. That row's state file no longer matches
   `expected_state`, so the row is stale.
3. Re-vendor the row's committed source (`just corpus-sources vendor --fixture
   <name>`), which refetches it, applying the new pin and verifying its digest;
   then regenerate the row at the certified pair with `just fern-references corpus
   <name>` ([Route A](#route-a--the-local-docker-loop-any-agent)), which reads that
   committed copy, and commit the source, the tree and its provenance.

No other row is touched. A record whose
`mutable_url` the fetched document does not reference fails the fetch rather than
applying nothing, so a manifest left behind by a root-`$ref` bump surfaces at
step 3 rather than silently pinning nothing.

### Exact known upstream failures

`calorieninjas.com` is the single registered exception across the whole corpus,
recorded at the certified `fernapi/fern-python-sdk` version. Its source
operation has no `operationId`, and Fern emits unnamed methods (`def (` and `_raw_client.(`) before Ruff rejects the
SDK. [`known-fern-failure.json`](../tests/fixtures/calorieninjas.com/known-fern-failure.json)
binds the exception to the exact generator version, corpus name/ref/URL, exit
code, six ordered syntax diagnostics and source lines, Ruff summary, and failed
command.

Generation always retries that fixture, even after an exact reproduction. Only
the normalized fingerprint is warning-only; a changed exit, diagnostic, source
line, command, corpus identity, malformed registration, or unexpected Fern
success is fatal. The registration is therefore not a suppression an operator can
reach for: it is bound to this one spec's measured failure, so it cannot be
copied onto a corpus whose golden merely started diverging, and a fixture
carrying both a registration and an `expected/` tree is an error. There is
deliberately no `expected/` tree: the former
unprovenanced snapshot came from an unidentified older Fern and could not support
a byte-parity claim. Comparison validates the registration and drives Crozier
over the real cached spec as a subprocess, including the assertion that Crozier
names the operation where Fern emits `def (`. A missing golden is otherwise a
hard harness error. When a future Fern version generates a complete valid SDK,
remove the failure registration and generate its provenanced tree (Route A);
CalorieNinjas then rejoins normal byte comparison.

Everything above holds at the registration's own version. At any other — the
candidate pair a weekly run or a `--version` regeneration checks — Fern's outcome
decides the registration like any other reference, and none of the three ends
the run:

- the same exit and fingerprint carry it: the registration is restated at the
  candidate version, and the weekly run counts it as no difference;
- a different exit or fingerprint rewrites it at the candidate with the failure
  Fern now gives, and Fern generating the fixture replaces it with the new
  `expected/` tree. `fern-goldens` lists both in
  `.local/fern-goldens/known-upstream-failure-changes.txt`, and the weekly run
  decides each a diff its pull request carries under **Known upstream Fern
  failures that changed**.

A fingerprint is Fern's own Ruff rejection of the SDK where the log shows one,
and otherwise the errors Fern's generator printed after `[error]`
(`fern_errors`), held as strictly at the registration's own version. A failure
of the machine rather than Fern (no Docker daemon, a full disk, the network, a
registry refusing a pull: `INFRASTRUCTURE_ERROR` in `fern-goldens`), or a log
with no Fern error at all, rewrites nothing: it is an ordinary generation
failure and the registration stands.

## Regenerating every reference family

A move of the certified pair — `cliVersion` and `generatorVersion` in
[`../assets/scaffolding/metadata.json`](../assets/scaffolding/metadata.json),
the one place the pair is declared — regenerates every committed Fern
reference, family by family. Each family is one command, which runs Fern one
generation at a time in a scratch workspace outside the checkout, holding the
host's [Fern generation lock](#one-fern-run-at-a-time-on-a-host) for the whole
family, and writes each item where its gate reads it:

```sh
just fern-references-list <family>              # the family's item names, one per line
just fern-references <family>                   # every item, at the certified pair
just fern-references <family> <item>...         # exactly the named items
just fern-references <family> --version V --cli-version C [<item>...]   # another pair
just fern-references-check [<family>...]        # every item's inputs, without Fern
```

Each generation also keeps Fern's untouched tree — before any comment
stripping or overlay reduction — in the host's certified-tree store, so another
measurement of the same document at the same pair and enum mode reuses it
instead of generating again. `fern-references`, the witness screen and
`fern-overlay-goldens.sh` publish there. The store's key, its layout and which
generations it keeps are stated once, in
[`tools/fern-goldens/certified_tree.py`](../tools/fern-goldens/certified_tree.py)'s
docstring; `python3 tools/fern-goldens/certified_tree.py find <document>
--enum-type <mode>` prints an entry's path.

`check` validates every item without starting Fern, Docker or a network
request: each input its generation reads exists (its document, hand-written
fixture, overlay base tree, and the files `cases.tsv`, `certified-trees.json`
and the probe and refusal registries name), and each `evidence.toml` and
`evidence.md` it restates states a restatable pair of well-formed release
versions, and a well-formed digest where it names one. It prints `<family> <item>: <reason>` per broken item to
stderr and exits 1 when any is. `generate` runs the same per-family validation first and
refuses a broken item with that line, so the two never disagree. The
`fern-references-check` project's test runs it over the real tree in crozier's
pull-request gate, rerun by a change to any path it reads, so a change that
breaks a weekly input fails its own pull request.

| family | what it writes | through |
|---|---|---|
| `corpus` | `tests/fixtures/<fixture>/expected/` and `expected-flat/` | `fern-goldens generate` for a `CORPUS.md` row, `generate-fern-fixture.sh` for a vendored fixture |
| `overlays` | `tests/fixtures/<fixture>/expected-literals/` and `expected-default-max-retries/` | `fern-overlay-goldens.sh --jobs 1` |
| `handwritten` | `docs/openapi-surface/handwritten/<fixture>/fern-expected/`, with `evidence.toml`'s versions and `digest` | the probe workspace below |
| `measurements` | `docs/fern-measurements/<group>/<case>/fern-expected/` (or the case directory itself where it is the tree, as a `<case>/expected-literals/` variant kept beside its case is), or the case's Contract A `fern-refusal.txt` where its committed reference is Fern's refusal (a case Fern now generates from gets its tree and is reported), each `<stem>.fern.log` beside its `<stem>.openapi.*` refused document, and a case's pinned run its `measurement.json` records (its log and Fern's raw `raw_client.py`), as [`cases.tsv`](fern-measurements/cases.tsv) declares each case's document, enum mode, layout and overlay base (every committed Fern tree there must be a row's, or `check measurements` names it), restating each case's `evidence.toml`/`evidence.md`; and `parameter-literals/<fixture>`, which re-measures that a parameter fixture's literals tree (its document under `docs/openapi-surface/handwritten/`, or under `parameter-lowering/` for a proof retired there) is its python-enums tree less `core/enum.py` and records the metadata and digest | the probe workspace below |
| `probes` | `docs/openapi-surface/probe-expected/<name>/`, or its Contract A refusal record, with `MANIFEST.tsv`'s digest | the probe workspace below |
| `authored-probes` | `docs/openapi-surface/authored-probes/<case>/fern.log` and `fern-expected/` | the probe workspace below |
| `departure-evidence` | `docs/departures/evidence/<id>/fern-reference/`, a departure note's own Fern tree, under the settings its `fern-reference.json` records | the probe workspace below |
| `refusals` | `docs/fern-refusals/<class>/fern-refusal.txt`, `findings.tsv`, and each `<class>/evidence/<stem>.pinned-fern.log` whose probe document sits beside it | `fern-refusals.py probe` / `finding` with `--jobs 1` |
| `output-insensitive` | each comparison record [`output-insensitive.tsv`](openapi-surface/output-insensitive.tsv) cites, with its crozier twin, at the pair `metadata.json` certifies; a record whose trees now differ leaves the table and fails its item | `output-insensitive-remeasure.py --only <record>` |
| `witness-screens` | every filed witness candidate whose latest screen ran Fern at a pair (`<ledger dir>/<owner>/<repo>/<commit>/<path>`): earlier-pair screens labelled `historical`, then a live screen at the pair appended to its own ledger, keeping its disposition; one that no longer passes what that disposition claims fails its item | `witness_screen.py historical`, then `screen --ledger`, with `CROZIER_WITNESS_SCREEN_PAIR` naming the pair |

The probe workspace is the one `generate-fern-fixture.sh` scaffolds, built by
`tools/fern-goldens/fern-references.py` itself so it can write outside
`tests/fixtures/`. Run `corpus` before `overlays`, and `handwritten` before
`measurements`: an overlay is reduced against the tree it overlays. A probe
whose outcome changes form (a tree Fern now refuses, or a refusal it now
generates from) is written and reported, because its `MANIFEST.tsv` row's form
and verdict are a Contract A decision; an authored probe Fern now refuses moves
to the refusal registry. Likewise a refusal class whose probe no longer
reproduces its recorded refusal (Fern generates from it, refuses it with another
diagnostic, or runs past the probe's time bound) keeps its record and is
reported as a changed outcome, not a generation failure: `fern-refusals.py
probe` exits 3 and writes the change to `--changes`, and a weekly run lists it
under **Refusal classes whose Fern outcome changed**. A time-bound overrun is
labelled `unsettled`, naming the bound (`--timeout`, default 900 seconds, or
`CROZIER_FERN_REFUSALS_PROBE_TIMEOUT`): a run cut short says nothing about
whether Fern refuses given more time or memory. A probe that could not run at
all (a missing document, no `fern` on PATH, a crashed harness) still fails its
item. Two families refuse an override their delegate cannot
honour: `overlays` takes no `--version` (each overlay is generated at the version
its golden's provenance records, so run `corpus` first), and `refusals` takes
neither flag (`fern-refusals.py` measures at the pair `metadata.json` declares).
Omitting `--version` here keeps the certified pair;
`just fern-goldens-generate` without `--version` still resolves the newest
stable Fern tag.

Witness screens are records of a search, not references, so a move does not
regenerate them. Once the goldens carry the new pair, `python3
tools/witness-search/witness_screen.py historical` labels every committed
screen measured at an earlier pair as that pair's history, which no live
decision reads as a measurement; a candidate is re-measured at the new pair by
screening it again (`golden-reach-search.py screen`, or `witness_screen.py
screen`).

## The weekly run

[`fern-goldens.yml`](../.github/workflows/fern-goldens.yml) runs every Monday at
05:17 UTC from `main`, and on **Actions → Fern goldens → Run workflow**. Each of
its jobs is one phase of [`tools/fern-goldens/weekly.py`](../tools/fern-goldens/weekly.py),
which holds every decision, so the YAML stays thin and the tests drive the real
phases.

1. **Resolve** (`plan` job). The pair to check is the newest stable Fern CLI
   (the npm `fern-api` package) and the newest stable `fernapi/fern-python-sdk`
   Docker Hub tag. A dispatch's `fern-cli-version` and `fern-version` pin
   either exactly. A run over the whole inventory whose pair is the certified
   one, or is already a row of
   [`fern-pair-checks.tsv`](../tests/fixtures/fern-pair-checks.tsv), ends green
   here with a summary line saying so, and changes nothing.
2. **Plan** (`plan` job). Every family `fern-references.py list` names — corpus
   goldens and their flat golden, the literal and default-max-retries
   overlays, hand-written `fern-expected/` trees, measurement cases, probes,
   authored probes, departure evidence and the refusal registry's class,
   finding and evidence records — grouped into units that must generate in one
   shard: an overlay after the golden it is reduced against, a measurement after
   the hand-written tree it overlays, and every item of a family that rewrites
   one shared table (`probes`' `MANIFEST.tsv`, `refusals`' `classes.tsv` and
   `findings.tsv`). The units are packed into the **fewest shards** whose
   predicted generation fits the
   [`crozier-fern-goldens-weekly-minutes`](../.github/budgets.yaml) budget with a
   25% margin, each predicted from
   [`generation-seconds.tsv`](../tools/fern-goldens/generation-seconds.tsv) (an
   item no run has timed yet is planned at the mean corpus rate). The shard
   count therefore grows with the inventory, never from a hand-edited constant.
   Each item `weekly.py`'s `ISOLATED_ITEMS` names (today the refusal class
   `heap-exhausted`) is planned in no shard but in a job of its own, numbered
   after the shards and recorded after them in `plan.json`'s `shards` list,
   marked `"isolated": true` (omitted on a shard), so every reader counting
   that list's items — the weekly minutes budget's among them — still finds
   every item; see [An item in a job of its own](#an-item-in-a-job-of-its-own).
3. **Shard** (one `shard` job per planned shard, and one `isolated` job per
   isolated item beside them, at most 20 at once, each with a
   `timeout-minutes` inside GitHub's six-hour limit). The shard moves
   `metadata.json` to the candidate pair and regenerates each item through
   `fern-references.py generate <family> <item>`, timing it. Its artifact,
   `fern-goldens-shard-<n>`, carries every file each item wrote, each item's log
   and the shard's `result.json` (per item: its seconds, outcome and files). An
   item whose generation fails is one such outcome, not the shard's failure. An
   isolated job runs the same steps and the same `weekly.py shard` phase over
   its one item, uploading `fern-goldens-isolated-<n>`.
4. **Assemble** (`assemble` job). One job combines every shard into one tree,
   the `fern-goldens-bundle` artifact, with the measured seconds written back
   into `generation-seconds.tsv` and the candidate pair into `metadata.json`. A
   planned shard that uploaded no result has each of its items carried as
   `not-generated`, naming the shard; an isolated job that uploaded none
   carries its one item so, naming the job. `classes.tsv` and `findings.tsv`,
   which a shard's refusal items and an isolated refusal item each rewrite one
   row per item, are merged row by row into what one job running all of them
   would write.
5. **Decide** (`decide` job). It installs every cargo tool
   [`install-dev-tools.sh`](../scripts/install-dev-tools.sh) lists from
   prebuilt binaries (`taiki-e/install-action`) and proves each, with `just`,
   `node`, `bun`, `cargo` and `uv`, through `tools/ci/require-tools.mjs` before
   `just bootstrap`, as `ci.yml`'s lanes do, so bootstrap builds none from
   source: run 43809697471's decision stopped in `cargo install` when
   cargo-machete 0.10.1, just released, did not compile on the runner's Rust.
   The bundle is laid over a checkout and every
   statement of the pair restated (`certified_pair.py restate`), so the tree is
   the one the pull request would carry; crozier is built from it, so its own
   version stamps are the candidate pair's. `apply` then runs the departures
   ledger recipe (`just departures-ledger`) over that tree. When it succeeds the
   regenerated ledger is the tree's; it refuses, writing nothing, while any
   comparison fails (a week Fern and crozier differ), and main's ledger is kept
   and the refusal recorded. Either way the departures ledger is never a match:
   rows the regenerated ledger changes from main's, or a refusal, make the run
   a diff whose pull request carries that ledger and lists each changed row
   under **Departures ledger**. Every item is then decided by
   crozier's own comparison and nothing else, through the gates
   [`decision-gates.tsv`](../tools/fern-goldens/decision-gates.tsv) names:
   - **per item**: each corpus golden and its flat golden, through `just
     fixtures-diff <fixture>` (`report_fixture_diffs`: the parity engine, the
     departure catalog and the golden's ledger rows), summary-only
     (`CROZIER_DIFF_SUMMARY_ONLY=1`): building the text diffs took netbox.dev's
     reporter past 16 GB over run 41564405289's tree (375 MiB without them), so
     a report names the differing files and their regressions, and the decision
     and the pull request say that `just fixtures-diff <corpus>` prints the
     text. A difference outside the
     corpus's `unmatched` list, or a crozier generation failure, is a diff; so
     is a corpus whose departure ledger rows drifted (stale or unrecorded),
     which the reporter states before it compares that corpus's files, so the
     decision and the pull request name its rows and say its files were not
     compared; any other comparison the reporter could not process is one that
     could not run;
   - **per family**: every other family, through the crozier-e2e suite
     (the tests `just test-e2e` runs, printing only what fails, which hold the overlay, hand-written,
     measurement, probe, authored-probe, departure-evidence and refusal-class
     gates, and every corpus golden's own test), and for the refusal registry
     also `tests/refusal_registry.rs` and `fern-refusals.py check`. A failing
     gate is a diff, and the pull request lists under that family every item
     whose name or regenerated files its report names, with the report's lines
     for it (or the report's tail, when it names none).

   Each per-item comparison is one single-threaded process (the corpus reporter
   formats file by file), so `decide` runs them `--jobs` at once (default: one
   per CPU it may use), starting each in the planned order and starting another
   beside a running one only while `--reserve-gib` (default 6) of memory is
   still available — over the 5.7 GiB the largest single comparison, corpus
   `bunq.com`, grew to over run 41564405289's tree. That reserve is read only
   as a comparison starts, and one can grow after it has started, so while
   more than one runs and less than `--floor-gib` (default `COMPARISON_FLOOR_GIB`) is available,
   `decide` stops the one it started last, with everything it started, logs
   `… stopped: memory available …`, and runs it again alone once the others
   are done; its rerun's verdict is the one recorded. Stopping the newest until
   one is left never needs more memory than running each alone. Run
   42566793545's second decision job died 54 minutes into this step with *The
   hosted runner lost communication with the server* and no log of where, so
   `decide` also writes `decide: running <comparisons>; memory available …`
   every `--heartbeat-seconds` (default `HEARTBEAT_SECONDS`). The per-family gates run
   alone after them, since each runs a whole suite across every core. One at a
   time, in a container held to the job's runner (4 CPUs, 16 GB), the first 143
   corpus items took about 19 seconds each — about 100 minutes for the
   inventory, past what the job's `timeout-minutes` leaves after setup.
   The decision is recorded in the planned order whatever order the comparisons
   finish in.

   An item that failed or was not generated goes through no gate, nor does a
   corpus item that reproduced its registered known upstream Fern failure
   exactly (it has no golden; the suite holds its registration, and the
   decision and the pull request name it as a known Fern failure reproduced);
   every other item is decided. A comparison that cannot run is a failure, never a pass. The
   `fern-goldens-decision` artifact holds the decision and every gate's report.
6. **Publish** (`publish` job, a run over the whole inventory only), under
   `RELEASE_PLZ_TOKEN` — the PAT `release-plz.yml` uses, since a pull request
   the default `GITHUB_TOKEN` opens triggers none of crozier's required checks.
7. **Conclude** (`conclude` job, after any decision). Red when an item failed
   or was not generated, naming each; green otherwise.

### An item in a job of its own

In run 43809697471 (Fern CLI 5.216.0 / fern-python-sdk 5.42.0) `shard (0)`
ended 89.3 minutes into generation with *The hosted runner lost communication
with the server*, keeping no log, and all 385 of its items reached the decision
as never compared. Shard 0 alone carried the refusal probes, `heap-exhausted`
among them, which `fern-refusals.py` runs with
`NODE_OPTIONS=--max-old-space-size=16384` and a 900-second bound per stage on a
16 GB runner.

The `spike-shard-loss` spike (report
`crozier-fern-byte-match-5-216-0-5-42-0-spike-shard-loss-report`, harness
`tools/fern-refusals/measure-stage.sh` on branch
`nick/crozier-fern-byte-match-5-216-0-5-42-0/spike-shard-loss`) measured that
probe at that pair (Node v20.20.2, `ubuntu:26.04`): under a 16g ceiling both
stages end `timeout` at about 903 s, peaking at 10,686 MiB (check) and 10,787
MiB (generate) with no OOM kill, growing linearly at 8.9 to 12.5 MiB/s in the
Fern CLI's own Node process and bounded only by the 16 GiB heap, not by the
runner. It ruled out a disk filling, a process tree outliving its bound and a
hang. What it established:

- **The loss's cause is not established.** Attempt 2's shard 0 completed
  (385 items, `heap-exhausted` `unsettled` in 1,803.8 s), so the loss did not
  recur.
- **Memory starvation by `heap-exhausted` is the one remaining candidate the
  workflow controls.**
- **No memory bound keeps its evidence.** A 12g ceiling did not bite on that
  host (so it could not have stopped a starved runner either), a 6g ceiling
  turned `timeout` into a silent `exit:137`, and a 4,096 MB heap turned it into
  `exit:134` with Node's FATAL heap message. Each changes the outcome
  `docs/fern-refusals/heap-exhausted/` records.

So the run isolates the probe instead, its heap and bound unchanged: `plan`
places it in no shard but in a job of its own (`ISOLATED_ITEMS`), which runs
through the same `fern-references.py` → `fern-refusals.py probe` invocation as
a shard would. Its outcome and evidence are therefore unchanged by
construction. Its result reaches `assemble` and `decide` like any shard
item's, and the refusal tables it shares with the other refusal items are
merged into what one shard would have written. When its runner is lost, every
shard's items are still generated and compared, and `decide` names
`heap-exhausted` alone as not compared, with that reason. Shard 0 shed the
probe's 1,806 planned seconds, and the plan's prediction fell from 136.8 to
133.2 minutes inside the same budget. No job or shard timeout was raised, and
no memory bound applies to the probe.

### The pull request it opens

There is one, on the branch **`fern-goldens/update`**, labelled
**`fern-goldens`** (created when missing), titled `test(fern-goldens):
regenerate at Fern CLI <cli> / fern-python-sdk <generator>` — a Conventional
Commit, as the required `lint` lane's title check asks. A later run updates it rather
than opening another, and pushes the branch only with a lease on what it read.

- **Diff** — crozier's comparison fails for at least one item, a reference
  could not be regenerated, or an item was not checked (below). The pull request carries every regenerated
  reference, the new pair in `metadata.json` and the measured seconds. It is
  not auto-merged: crozier's checks on it show what crozier must change, and
  the retarget is a person's.
- **No diff** — every comparison passes. The pull request adopts the pair:
  `metadata.json` at the new pair, every regenerated reference, crozier's
  matching version stamps wherever the tree states the pair (so the pair drift
  check stays green), the measured seconds and one `fern-pair-checks.tsv` row
  (`fern_cli_version`, `fern_python_sdk_version`, `checked_on`, `outcome`). It
  is auto-merged once crozier's required checks pass.

**The body is bounded; the decision artifact is whole.** A week Fern changes
every SDK fails hundreds of items: run 42566793545 failed 725 and left 329
unchecked, and its body, which listed every one, overran GitHub's limit
(`BODY_LIMIT`; this section names `tools/fern-goldens/weekly.py`'s constants) so no
pull request opened. So the body states
every kind of result with its count and lists a bounded sample of each, and
`decide` never refuses to write it:

- **Comparison totals** — the failing items per family, the changed known
  failures and refusal probes, the references not regenerated, and the
  **not compared** count: every item not checked plus every corpus reference
  whose files the comparison never reached (ledger drift).
- **Failures by family** — each family's total and its first `SAMPLE_NAMES` names.
- **Items not checked** — each shard that uploaded no result, with how many
  references it left uncompared per family and why; then the items grouped by
  reason, each group's count and its first `SAMPLE_NAMES` names.
- **References not compared**, **Known upstream Fern failures reproduced**,
  **Known upstream Fern failures that changed**, **Refusal classes whose Fern
  outcome changed** and **Not regenerated** — listed whole up to `SECTION_LINES` entries,
  else that many and a line saying how many it left out.

A section that left anything out says `<n> of <total> … left out of this body`
and points at the run's `fern-goldens-decision` artifact, whose `decision.json`
keeps every item with its reason, log and report. The comparison reports, the
departures ledger rows and the changed known failures' content then spend only
the room left, and anything still past the limit is trimmed at a line, never
refused.

A row whose source `tests/fixtures/corpus-sources.tsv` records is generated,
and compared, from its committed copy under `tests/fixtures/corpus-sources/`,
staged by `corpus_sources.py prepare` once every file matches its recorded
SHA-256 and the row's remote-ref pins: `fern-goldens generate` never asks
upstream for it, so a row whose pinned URL now answers 404 stays regenerable,
and a missing or altered copy is refused (under **Not regenerated**) rather than
replaced by a fetch. Refreshing a copy from upstream is `just corpus-sources
vendor`'s, kept apart from regeneration. Only a row the manifest does not record
yet — one being added, before it is vendored — is fetched, and a fetched root a
recorded row's URL serves with other bytes than its record is refused before it
reaches the cache.

`subsloth`, `viskit-studio` and `docu-goapiserver` are three such rows: their
pinned raw URLs answer 404 (run 44880783817 reported all three), and their
committed copies match the SHA-256 their rows record (`36c6ed02…`, `a28619a0…`
and `bd1f3d25…`). At Fern CLI 5.216.0 / fern-python-sdk 5.42.0 they were
regenerated from those copies by hand; the weekly run now regenerates them the
same way as every other row.

**How the 5.216.0 / 5.42.0 certification was decided.** Its decide evidence
came from a copy of run 44880783817's `fern-goldens-bundle`, never committed or
published. That bundle was generated over `5847794b05`. `apply` refuses a
checkout at any other commit, and the certifying branch had already committed
the bundle and its fixes on top of that base. So the copy's `base` was
repointed to the branch's head, `1c6f950a89`. In the copy, subsloth's two
literals-overlay files were the tree's. With those two changes `apply` re-laid
nothing, restated nothing and only ran `just departures-ledger`, which
regenerated the ledger with no changed rows. `decide` then passed all 427 of
its gates. A SHA-256 comparison of the published bundle against the finished
tree (`7e8e4dc9fb`) compared 3,520 files. All but those two are identical:
`tests/fixtures/subsloth/expected-literals/.crozier-overlay.json` and its
`.fern/metadata.json`. The bundle's overlay names `fern_python_sdk_version` and
`generatorVersion` 5.41.25: its shard reduced it against subsloth's committed
5.41.25 base, which the run could not regenerate. In the tree that base was
regenerated at the pair from the committed copy (`36c6ed02…`, the SHA-256
`corpus-sources.tsv` records, verified by `just lint-corpus-sources`), and the
overlay was re-reduced against it through `fern-references.py generate
overlays`. The re-reduction changes only those two version fields to 5.42.0.
The regenerated base records Fern CLI 5.216.0 / fern-python-sdk 5.42.0.
`subsloth_matches_fern_output`, the overlay gate and `just fixtures-diff
subsloth` (0 differing files) all compare crozier against it.

The repair of every invalid worked-example value (`schema-rejected-declared-example`,
the seeded empty lists, and the `unsatisfiable-schema` rows) changed emitted
examples in 49 trees after that run, so the closeout was taken again the same
way. A fresh copy of the same published bundle, whose `base` is `5847794b05`,
was repointed to the branch's head `4f20c90041`, with subsloth's two
literals-overlay files the tree's. `apply` re-laid all 1,441 items and
regenerated the departures ledger and the example-values inventory with no
changed row. `decide` then passed all 427 of its gates, 0 failing and 0 not
checked, the whole-suite comparison running 1,093 tests with the documentation
audit and the inventory gate over every compared golden. Its only notes are the
ones above: calorieninjas.com's reproduced known failure, `heap-exhausted`
still unsettled, and the three references it could not fetch.

The branch then re-took the output-insensitive comparisons, a witness screen
and its census records at the pair, so the closeout was taken a third time the
same way. A fresh copy of the published bundle (`base` `5847794b05`) was
repointed to the branch's head `4b42d4c265`, with the same two subsloth
literals-overlay files the tree's. `apply` re-laid all 1,441 items and
regenerated the departures ledger and the example-values inventory, leaving
the tree unchanged. `decide` passed all 427 gates, 0 failing and 0 not checked.
Its whole-suite comparison ran 1,093 tests, all passing, with the documentation
audit and the inventory gate over every compared golden, and it reported the
same notes.

The closeout of the witness rescreen (#993), taken over the tree with the
generator and proof-tooling changes merged, also needed three records later
changes had moved since the bundle. The published bundle carries the earlier
`json-binary-path-literals/evidence.md` and the earlier `example-unexpected-property`
refusal and probe log, so in a fresh copy (`base` `5847794b05`, repointed to the
branch's head `5a63dea650`) those three files and subsloth's two literals-overlay
files were the tree's. `apply` re-laid all 1,441 items and regenerated the
departures ledger and the example-values inventory, leaving the tree unchanged.
`decide` passed all 427 gates, 0 failing and 0 not checked. Its whole-suite
comparison ran 1,169 tests, all passing, and it reported the same notes.

A refusal class whose probe the candidate pair no longer refuses as recorded is
likewise a diff, never a failure: the class keeps its record, and the pull
request's **Refusal classes whose Fern outcome changed** section names it with
its recorded refusal and Fern's outcome now (`generates`, `refuses-otherwise`,
or `unsettled` with the time bound it ran past). What that means for the class
is decided from the pull request.

### How a failure shows

**One item never hides the rest.** An item whose generation fails — a broken
crozier input (a missing document, an evidence note with no restatable pair,
which `fern-references.py check` catches on the pull request that breaks it)
or any other error of that item — and every item of a planned shard or
isolated job that uploaded no result are carried through the assembly and named, by family,
item, one-line reason and log path (inside `fern-goldens-bundle`), in the
assembly, decision and conclusion summaries and in the decision artifact. The
pull request's **Items not checked** section lists them whole when there are
at most `SECTION_LINES`, else groups them by reason (above); either way it names each shard
that uploaded no result and how many references that left uncompared, so a
shard lost to infrastructure is read off the pull request itself. Every other
item is still decided. A complete run still
publishes: it pushes `fern-goldens/update` and opens or updates the one
`fern-goldens` pull request with auto-merge off, never records a
`fern-pair-checks.tsv` row, and then concludes **red** (the `conclude` job).
With every item checked, a run concludes green on a match and on a diff alike.

Any other failure before publication ends the run red with its step summary
naming each failure, and touches no branch, pull request or record: a bundle
whose integrity fails (a shard whose items or files disagree with its plan or
with each other, a shard at another pair or base, a symbolic link an item left,
a malformed record, or two shards writing one file, other than the refusal
tables' rows above, which fail only when two jobs change one row differently
or one rewrites rows beyond its own), a comparison that cannot
run, or a missing `RELEASE_PLZ_TOKEN` (which the `plan` job checks before any
Fern runs).

**A runner that dies mid-job still leaves its place in the log.** A runner
that shuts down (`The runner has received a shutdown signal`, exit 143) writes
no summary and uploads nothing, so the `decide` job's log says how far it got
as it goes: `weekly.py resources --before <step>` prints the free disk and
available memory before bootstrap, apply and build, and `decide` prints, as it
runs, `comparison <n>/<total> (<family> <item>) started: <command>; disk free
…, memory available …` and `… ended: <verdict> in <seconds>s; disk free …,
memory available …`. Each comparison that started and never ended is one the
runner died in, its start line saying what was left as it began (one at a
time, that is the log's last line).

A failure during publication — pushing the branch, labelling, opening or
updating the pull request, or enabling auto-merge — also ends the run red; its
summary lists the steps that completed. Every write reads the remote first, so
the next run reuses the branch and pull request, skips what is done, and
finishes the rest.

### Route B — a dispatch of the workflow (operator only)

From **Actions → Fern goldens → Run workflow**, or equivalently:

```sh
gh workflow run fern-goldens.yml --ref main \
  -f fern-cli-version=<cli> -f fern-version=<generator> [-f items=<subset>]
```

Every input is optional; a blank version resolves the newest stable one, as the
schedule does.

- **Without `items`** the dispatch is a weekly run at the pair it names: it runs
  from `main`, checks every reference and publishes as above.
- **With `items`** — comma-separated `family` or `family:item`, such as
  `handwritten,corpus:anchore.io` — it is a diagnostic: it plans, generates and
  decides exactly that subset and reports the result in its summary and
  artifacts, from any branch. It never opens a pull request, adopts a pair or
  records one as checked, so the next run over the whole inventory still
  regenerates and decides everything for that pair.

**A dispatched agent cannot take Route B**: a dispatch selects a ref already on
the remote, and publication is the lifecycle's job, not the agent's. Route A is
the procedure from inside a working tree.

## Publication safety

Each item is generated into a same-filesystem staging directory and replaces its
committed reference only after the complete tree and its provenance are ready;
a failed item keeps the prior one. The weekly run publishes only what one
assembly accounted for, item by item, and only from a decision crozier's
comparison made over that exact tree. It pushes nothing but
`fern-goldens/update`, with `--force-with-lease` on the commit it read there,
so a change made to the branch since is never overwritten, and runs of the
workflow queue rather than race (`concurrency`, never cancelled).

## Local diagnostics

Route A above is the local generation procedure; the commands here are the wider
local surface around it. The weekly run is the only thing that opens a pull
request: every local command requires the same Fern, Docker, Rust, and Ruff
prerequisites as the workflow and writes nothing to a branch.

Generate selected fixtures and then run the aggregate comparison:

```sh
just fern-goldens --version 5.42.0 --fixture anchore.io
```

Repeat `--fixture` for an exact multi-fixture selection. Omit `--version` to use
the latest stable Fern tag; omit all `--fixture` arguments to select existing
corpus goldens.

Keep generation and comparison separate when diagnosing a phase:

```sh
just fern-goldens-generate --version 5.42.0 --fixture anchore.io
just fern-goldens-compare
```

The second command deliberately compares every available managed golden. For a
narrower human-readable diff after that aggregate pass, use
`just fixtures-diff anchore.io`, or add a literal path substring such as
`just fixtures-diff anchore.io client.py`.

Any fixture can carry fixture-owned non-default settings as a row in the shared
table [`fern-generator-config.txt`](../tests/fixtures/fern-generator-config.txt):
the audience list, Crozier strict-audience identity, Fern `client_class_name`,
Fern `pydantic_config.extra_fields`, and the Fern workspace `organization` (the
input that names the module, client and README the way crozier's
`--package-name` does). `tools/fern-goldens/generate-fern-fixture.sh` loads
them by fixture name on both routes, so a `CORPUS.md` row is generated with them
too — that is what lets a generator setting no OpenAPI document can express
(`eos.local-extra-fields-forbid`, row 82) be pinned by a second row over an
already-registered source. Explicit environment values remain a diagnostic
override. Provenance differs by path: the hand-authored path records the
settings alongside the versions in `.crozier-fern-golden.json`, while a corpus
row's state file is the manifest form (`fern-goldens`' own name/ref/URL record),
so `fern-generator-config.txt` is the authority for what a corpus row was
generated with.

One non-default setting is **not** in that table and applies corpus-wide:
`tools/fern-goldens/generate-fern-fixture.sh` writes `pydantic_config.enum_type:
python_enums` into `generators.yml` for every fixture it generates — on both
routes, since both drive the same script. Fern records it in each golden's
`.fern/metadata.json` (`generatorConfig`) and the e2e normalizes that block off
both sides, so it never shows up as a per-fixture setting; regenerating a golden
any other way silently reverts its enums to Fern's default open-`Literal` union.
