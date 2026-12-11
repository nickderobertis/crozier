# Repin cost

Run from the repository root with the orchestrator checkout available through
`ONEPIPELINE_ORCHESTRATOR_ROOT` and journals through `ONEPIPELINE_RUNS_DIR`:

```sh
python3 tools/repin-cost/repin_cost.py --window runs:<run>[,<run>] --runs-root "$ONEPIPELINE_RUNS_DIR" --until <ISO-cutoff> [--census-tier N] --out <dir>
python3 tools/repin-cost/repin_cost.py --window base-carries:<sha>[,<sha>] --runs-root "$ONEPIPELINE_RUNS_DIR" --until <ISO-cutoff> [--census-tier N] --out <dir>
python3 tools/repin-cost/repin_cost.py compare tools/repin-cost/baseline-tier-2 tools/repin-cost/after
```

The census tier is versioned (`CENSUS_TIERS`): version 1 is the spike's three
`surface-census` targets, version 2 adds `surface-reach:test-ports`, where port-pin
enforcement moved (crozier#788). A measurement records the version it counted
(`census_tier` in `totals.json`; one recording none counted version 1), and `compare`
refuses two different versions. `baseline/` is the spike's version-1 measurement, kept
as it was; `baseline-tier-2/` re-takes its window under version 2 from the same evidence.

A failed job whose log GitHub no longer keeps (`410`) leaves that run's census
classification unknown: it is counted as `census.unavailable`, never as a census
failure nor as no failure, and `compare` marks every figure resting on the
classification `unavailable` on that side, with the lower bound the read evidence sets.

A `base-carries:` window records each eligible change's exposure (`exposure` in
`totals.json`): exposed from its start when the first head the journals recorded already
sat on every landing commit, late when it adopted them later, and unavailable when git no
longer holds that first head. `compare` states the eligible and fully exposed counts and
labels the efficacy conclusion provisional until at least five changes were exposed from
their start (crozier#787).

The base is the merge base with main of the last head pushed before the cutoff;
a branch introducing a required commit itself does not qualify. The five output
files preserve the spike's classification and interval rules. `compare` writes
`<after>/comparison.md`; append transcript-reviewed recipe-versus-hand counts
after running it. Re-running `compare` replaces that file.

Every run, branch and node name appears in the outputs as a digest (`id-` and twelve hex
digits of its SHA-256; see [`public_id.py`](public_id.py)), and a `runs:` window's `spec` names
its runs the same way, because such a name can hold a private repository's and these
directories are committed to a public repository. The `pr` column says which change a row is;
to find a digest's run, hash the names under the runs root. `baseline/` predates this and
keeps its names.

Exit codes: 0 when the outputs were written; 1 when the measurement stopped on evidence it
could not read or trust; 2 for a wrong command line. `base-carries:` takes full commit shas
this checkout holds, and `--until` needs a UTC offset or `Z`. `compare` derives both reference
rates from the baseline directory it is given.

`baseline/` preserves the spike's committed measurement. `selection-journeys/`
preserves its historical evidence; portable replacements run with
`just nx run repin-cost:test` against scratch journals, repositories and a guarded
loopback server. No live service or host runs directory is needed for tests.
`ONEPIPELINE_RESULTS_COMMAND` accepts a JSON argv prefix for a portable results
provider; the default is the orchestrator checkout's `node_modules/.bin/onepipeline`.

All REST reads use [the shared guard](../witness-search/rate_limit_guard.py) and
its response cache through `gh.py`. A non-200 response, including a missing job
log, stops the measurement; the one exception is an expired job log (`410`), marked as above. Cache evidence is ignored under `github-evidence/`.

Each invocation fetches into a namespace of its own, `refs/repin-cost/<pid>-<random>/`,
and deletes only that namespace when it finishes or stops, so measurements may run at once
in one checkout and classify exactly as serial runs do (crozier#786).
