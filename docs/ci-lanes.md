# CI lanes

`.github/workflows/ci.yml` runs one `lint` job and one test job per platform. None waits for
another. `tools/ci/lanes.json` is the executable inventory: every test, build, coverage and
budget entrypoint, with the platforms that owe it. `lane-inventory:lint` fails a change that
loses one, and `.github/governance.json` declares the contexts branch protection requires:
the four job ids, and nothing else a pull request push starts (`ci:test` expands every
workflow, reusable call and matrix leg against it).

| Lane | Limit | Runs |
| --- | --- | --- |
| `lint` | 60 min | Release guard, pull request title, suppressions comment, `just ci-lint` (format, lint, typecheck, supply chain, doc), judged lint over the diff, visual docs |
| `test-linux` | 240 min | Crate dry run, install and smoke, packaging, offline projects, SDK environments, host budget, live and corpus proof |
| `test-windows` | 240 min | Offline projects, SDK environments, install and smoke |
| `test-macos` | 240 min | Offline projects, SDK environments, install and smoke |

**The limits above 30 let a broad change finish; none is meant to cut off work that would pass.** `lint`'s rose from 30 to 60 when a pair-moving change's judged diff needed 5 batches of ~2.5 minutes each after the job's ~23 minutes of setup. Run
[42345332459](https://github.com/nickderobertis/crozier/actions/runs/42345332459), a broad pull
request, spent this work across its old jobs: Linux 7371 s (Check 3053, SDK 160,
live/corpus/fallback 3814, packaging 168, install 176), Windows 4307 s (Check 3557, SDK 363,
install 387), macOS 3767 s (Check 2451, SDK 1153, install 163). That split includes lint work
that has since moved. The re-measure tightens these toward the 30-minute line. Linux has since
run in this shape: run [42433200026](https://github.com/nickderobertis/crozier/actions/runs/42433200026)'s
`test-linux` took 136 minutes (it failed one corpus-match test, since fixed). The Mac lane
has too: a whole-graph change's `ci-test` step alone took 84 minutes in run
[42402692714](https://github.com/nickderobertis/crozier/actions/runs/42402692714), and run
[42422342228](https://github.com/nickderobertis/crozier/actions/runs/42422342228) was cancelled at
90, so a cold one needs about 110. On 2026-11-08 broad pull requests took about 95 minutes on
Linux, 77 to more than 90 on Windows and more than 120 on macOS; the old 90-minute Windows limit
cancelled #790 and #792, and the old 120-minute macOS limit cancelled #792, with nothing failed.
The old 150-minute Linux limit cancelled #793 the same day: its main
tier ran about 60 minutes and its final census-fallback, corpus-match and live-e2e step more
than 78 before the cut-off. All three test lanes are now at 240. Windows rose from 150 by the user's ruling when run [45434125778](https://github.com/nickderobertis/crozier/actions/runs/45434125778)'s "Test the affected projects" step took 2h18m and the limit cancelled the job in "Install crozier" after every test step passed. The re-measure after the Windows repairs is in [The Windows lane, before and after its repairs](#the-windows-lane-before-and-after-its-repairs): the step still takes 7,499 s on a cold whole-graph change, so 240 stands. macOS rose from 150 when the Fern 5.200.0 pair move's first stage alone took 2h04m (run [43716165831](https://github.com/nickderobertis/crozier/actions/runs/43716165831)) and the limit cancelled its sdk-env stage. Mac's stands until that lane has a warm result
cache (main's cache writer serves lint, Linux and Windows only; whether Mac joins it is an open
decision) or the follow-up on the cold Mac leg is resolved.

**CI budgets.** The root `budgets.yaml` registers three `release-tail` budgets:
`crozier-ci-check-time` (the longest counted job, 1800 s), `crozier-ci-job-count` (jobs per
pull-request push, 4) and `crozier-pr-read-requests` (GitHub reads per pull request, 2). The
last step of release.yml's `major-tag` job measures them over the release's pull requests with
`scripts/actions-budget-figures.sh` (dero-skills' copy) from `onevcs host` answers. GitHub
Actions' run and job records for these lanes are what they read. Nothing reads that step's
result, so an over figure turns it red after everything has published. The 30-minute line is a
budget reading at each release, not a job timeout, while the lanes above need more. `just
budgets` excludes the `release-tail` and `onepipeline` labels, so the gate never reads GitHub.
`tools/ci-journeys/tests/release-tail.test.mjs` runs that step over recorded answers.

A budget over its threshold fails its project's `budgets` target, with one exception:
`surface-census:budgets` only warns about a budget labelled `host-variable`, such as
`full-reach-rebuild-minutes`, whose figure the measuring host's other work moves. A measurement
that errors still fails the target.

**Budget history.** Every budgets target a lane runs saves its check report to
`budget-reports/<project>.json`, whatever the verdict. `test-linux` closes with two steps that
run whatever came before them and cannot fail it. The first uploads those reports as
`budget-check-results-test-linux`. The second runs `onebudgetspec-github-action` in
collect-only mode, which reads that upload and keeps the budget report comment on the pull
request. Only Linux's reports are kept, so each budget's history comes from one system. A push
to main runs `budget-history.yml`'s one collect-only job, which saves the merged pull request's
figures as the baseline. `.github/budget-results.json` lists every budget with the target, step,
report and job that measure it, or the reason CI does not measure it, as for every budget of the root
`budgets.yaml`. `github-workflows:test` holds that list to the budgets files, targets and
workflows.

## Golden replays

The golden byte comparisons (`crozier-e2e:test-goldens`, the corpus recipes) and the suites that share
their build (`sdk-env`, `runtime`) run on the `e2e` cargo profile: crozier at opt-level 2 with
debug assertions and overflow checks on, so a replay panics wherever a dev build would. Most of
a large golden's time is crozier's own generation and comparison, which run about four times
faster there. The coverage floor and `just fixtures-coverage` stay on `dev`.
The golden-reach measurements (`BUILD_PROFILE` in `tools/surface-census/golden-reach.py`) build
instrumented on `e2e` too: at one commit, every golden test and measured fixture executed exactly
the regions the instrumented `dev` build executes. Each nextest run drives
a copy of the binary its first test pins, so a concurrent rebuild cannot reach it.

On Linux, `corpus-match:test-offline` runs the byte-match and its strict form through their
real recipes with sockets denied, so the live step runs each once (`carried` in
`tools/ci/lanes.json`). The offline proof's census, refusal-class and fallback recipes are
`corpus-offline-tools:test`, a project of its own: an installer, workflow, CI, judged-lint,
refusal or visual-docs edit selects no golden comparison, which
`tools/ci-journeys/tests/selection.test.mjs` checks over the real graph.

`crozier-e2e:test-goldens` keys the registered golden replays on the crate, the e2e sources,
`goldenReads` and ruff (#817). An e2e-tooling edit, such as `scripts/lib.sh` or a corpus fetch
script, reruns only `test-journeys`, and the lanes replay `test-goldens` from the result cache.
`crozier-e2e:test-sibling-comparisons` keys the sibling-file comparisons the same way, on the crate,
the e2e sources, ruff and `siblingComparisonReads` (their measurements, the departures ledger and its
inventory), so neither e2e tooling nor another golden's edit reruns them.
`crates/crozier-e2e/budgets.yaml` holds the slowest golden's generate-and-compare seconds
under one threshold, from the records those replays write as they run.

## Setup that can fail without a code change

- Each bootstrapping job runs `tools/ci/require-tools.mjs` after its install steps, so an
  installer that reported success without its executable is named before the gate starts.
- The judged lint retries a batch the judge left unanswered on the same tree. If it is still
  unanswered, the lane's last step cancels the run: the required `lint` context is then
  neither `success` nor `failure`. Re-run the workflow once the judge answers.
- The visual-docs capture fetches its pinned tools through `screenshots/fetch-tool.sh`, which
  retries a transient transfer failure.

## What selects a suite

A target's `inputs` are its cache key and its affected trigger. Three limits on that are easy
to miss:

- **Nx ignores a negated input when it decides what is affected.** `!{workspaceRoot}/x` only
  shapes the cache key, so a read set that must exclude something enumerates what it includes.
  That is why `censusScripts` in `nx.json` lists scripts.
- **The Python floor runs every member's suite.** `python-workspace:coverage` needs all their
  data, so on Linux and macOS a change to any member runs them all. Windows holds no floor.
  `corpus-licensing` is a task dependency rather than a project edge, because its suite reads
  all Markdown and an edge would send every documentation edit through the floor.
- **A generator, template, lock or toolchain edit is cold by design.** It reaches every journey.
  Selection and caching shrink other changes and repeat pushes, not this one.

A shared script under `scripts/` belongs to the `shared-scripts` project
([`scripts/AGENTS.md`](../scripts/AGENTS.md)), so editing one selects its ShellCheck `lint`
as well as whatever reads it. `tools/ci/tests/shared_scripts.rs` asks Nx for that selection.

`tools/ci-journeys/tests/selection.test.mjs` runs each of these through the real gate and Nx
over the real graph, observing what executes.

## What carries between runs

- **Results.** `tools/ci/result-cache.mjs` serves `.ci-results` to Nx over its self-hosted cache
  protocol on loopback. Restoring `.nx/cache` does not work: Nx finds entries through a database
  named after the machine id, so another runner sees none. The Actions key holds what Nx does
  not hash: the host and tool versions, locks, toolchain, generator pin and `ci.yml`.
- **Builds and packages.** `target`, the cargo registry and uv's wheel cache, keyed on their
  locks. Cargo still fingerprints every artifact and every environment is really built.
- **Never.** Targets whose external state is the proof (`cache: false`): SDK environments, live
  Prism, the offline corpus proof, the host budget.

**Main seeds them.** GitHub lets a pull request read caches from its own ref and its base
branch, so `ci-caches.yml` runs on each push to main and saves under the keys the lanes restore:
its job ids are the lanes', because the keys carry `github.job`, and `ci_workflow.rs` holds the
keys equal. Each job runs every offline project through the result cache, so a push pays for what
it changed. A red target there fails nothing: the step continues so the job's cache saves still
run, and only passing results are stored. It has no Mac job, because
`crozier-macos-runs-per-change` holds a change to two Mac-spending runs and a pull request and a
release build use both. So `test-macos` starts cold on a pull request's first push (up to the
measured 3767 s) and reuses results on its later ones.

## Where a lane's time goes

`just ci-profile run <run-id> [--baseline <run-id>] [--format markdown]` reports one `ci.yml`
run's lanes side by side: each step's seconds (the jobs API), each Nx target's (the gate's
`gate: task` lines in the job log, so any past run reads) and each test case's. The cases come
from the `test-timings-<job>` artifact every test lane uploads, whatever it concluded: the gate
logs, where nextest, pytest (the gate adds `--durations=0 --durations-min=0`), Node's runner and
the unittest suites print every case's time. With `--baseline` each row carries its delta
against the same lane's row in the other run. `--job-pair <baseline-job>:<change-job>`
(repeatable, instead of `--baseline`) compares two jobs of the one run — a controlled baseline
job beside the job running a change, on runners drawn at the same moment — and reports each
change job with its baseline job's seconds and delta on its own lane, steps, targets and cases;
a job the run lacks, or one of another run, is refused by name. `just ci-profile local` reads the newest local gate
log the same way. A case the reader cannot match to its runner's own count, or a run that kept
no artifact, is named in the lane's `missing`. Runner processors change between runs: one run a
side cannot resolve a change under about 20%. See
[`tools/ci-profile/AGENTS.md`](../tools/ci-profile/AGENTS.md).

## The Windows lane, before and after its repairs

Both figures come from the same footing: the Windows test step on a cold whole-graph change,
measured as `just lane-test --sweep --exclude=tag:tier:promoted` run uncached at Nx parallelism 3
with `PYTEST_ADDOPTS=--durations=0 --durations-min=0`, by a throwaway two-job (Windows and Linux)
workflow that restores the real `ci.yml` before the suites read it. Read both runs with
`just ci-profile run <run> --baseline 45840622476`. The target the user ruled for this step is
**about 4,600 s (about 77 minutes)**.

| | Run | Windows step | Linux step | Processors (Windows / Linux) |
| --- | --- | ---: | ---: | --- |
| Before | [45840622476](https://github.com/nickderobertis/crozier/actions/runs/45840622476) (spike) | 7,369 s (Nx span 7,346) | 4,053 s | Intel Xeon Platinum 8573C / the same |
| After | [46555207421](https://github.com/nickderobertis/crozier/actions/runs/46555207421) ([#1018](https://github.com/nickderobertis/crozier/pull/1018), on `c7efcaf3d1`) | 7,499 s (Nx span 7,481) | 3,121 s | AMD EPYC 7763 / AMD EPYC 9V45 |

**The after figure misses the target by about 2,900 s.** All 91 Windows targets and all 68
Linux targets ran uncached and succeeded. The 85 targets the spike measured on Windows all ran
again, plus six new ones. Each side is one run, on different processors, and one run a side
cannot resolve a change under about 20%. The schedule, though, explains the miss on its own (see
"Why the after figure misses"), whatever the runner.

**Per target**, in seconds. Windows and Linux before come from [45840622476](https://github.com/nickderobertis/crozier/actions/runs/45840622476), and after from
[46555207421](https://github.com/nickderobertis/crozier/actions/runs/46555207421). macOS comes from [46422612596](https://github.com/nickderobertis/crozier/actions/runs/46422612596) (`macos-26-arm64`; its log records no
processor). That is the most recent real `ci.yml` run whose macOS lane ran every project
uncached: 71 targets, all succeeding, lacking only `ci-profile` and `ci-profile-journeys`, which
landed after it. It predates both repairs. Run [45434125778](https://github.com/nickderobertis/crozier/actions/runs/45434125778)'s macOS lane replayed 31 tasks
from cache, so it is not a cold figure. † marks a target that failed in the spike's run only
because of the spike's own diff. Its figure is from run [45434125778](https://github.com/nickderobertis/crozier/actions/runs/45434125778) instead.

| Target | Windows before | Windows after | Linux before | Linux after | macOS |
| --- | ---: | ---: | ---: | ---: | ---: |
| `crozier-e2e:test` | 3,523 | 3,521 | 1,391 | 950 | 3,733 |
| `ci-journeys:test` | 1,471 | 2,141 | 390 | 396 | 885 |
| `surface-reach:test-handwritten-reach` | 1,695 | 1,730 | 885 | 640 | 1,393 |
| `surface-census:test-census` | 1,569 | 1,661 | 599 | 473 | 1,045 |
| `suite-cases:test` | 819 | 1,291 | 111 | 210 | 438 |
| `witness-search:test-population-screen` | 688 | 890 | 580 | 400 | 545 |
| `surface-census:test-census-verdicts` | 776 | 808 | 497 | 377 | 657 |
| `witness-search:test-github` | 506 | 520 | 465 | 349 | 570 |
| `witness-search:test-acquisition` | 510 | 514 | 487 | 484 | 535 |
| `fern-refusals:test` | 384 | 500 | 291 | 237 | 449 |
| `corpus-licensing:test` | 434 | 444 | 58 | 19 | 71 |
| `repin-cost:test` | 326 | 410 | 51 | 84 | 205 |
| `surface-reach:test-residual-attribution` | 1,100 | 379 | 532 | 105 | 412 |
| `witness-search-git:test` | 314 | 375 | 98 | 81 | 189 |
| `crozier:test` | 427 | 367 | 179 | 147 | 424 |
| `crozier-e2e:build-replay` | 241 | 274 | 154 | 129 | 341 |
| `golden-reach:test-reach` | 155 | 136 | 74 | 56 | 126 |
| `golden-reach:test-reach-portable` | 135 | 133 | 69 | 61 | 129 |
| `surface-reach:test-ports` | 121† | 128 | 54† | 50 | 73 |
| `surface-repin:test` | 124 | 123 | 71 | 61 | 100 |
| `fern-goldens:test` | 69 | 118 | 181 | 147 | 323 |
| `ci:test` | 49 | 89 | 51 | 31 | 75 |
| `fern-goldens-git:test-certified-pair` | 72† | 87 | 11† | 11 | 28 |
| `crozier:build` | 50 | 61 | 29 | 39 | 1 |
| `crozier-tool-journeys:test` | 15 | 46 | 17 | 26 | 78 |
| `witness-search:test-rate-limit-guard` | 72 | 40 | 60 | 26 | 102 |
| `crozier:lint-windows` | 40 | 39 | — | — | — |
| `corpus:test-licence-rescreening` | 20 | 36 | 5 | 4 | 8 |
| `corpus:test-remote-ref-pins` | 25 | 30 | 3 | 3 | 6 |
| `llmlint-tooling:test-diff` | 26 | 29 | 8 | 9 | 17 |
| `github-action:test` | 16 | 25 | 9 | 12 | 33 |
| `surface-census:test-reuse` | 24 | 25 | 13 | 11 | 19 |
| `corpus:test-sources` | 28 | 25 | 3 | 3 | 6 |
| `fern-goldens-git:test-generation-lock` | new | 24 | new | 65 | 147 |
| `witness-search:test-redo` | 23 | 24 | 11 | 12 | 17 |
| `github-workflows:test` | 20 | 21 | 9 | 7 | 19 |
| `ci-profile:test` | new | 18 | new | 40 | — |
| `screenshots:test` | 11 | 13 | 26 | 30 | 77 |
| `fern-goldens-git:test-lifecycle` | 3 | 6 | 121 | 100 | 245 |
| `corpus-fetch:test-sources` | 3 | 5 | 45 | 39 | 116 |
| `corpus-fetch:test-remote-ref-pins` | 3 | 5 | 46 | 44 | 113 |
| `llmlint-tooling:test-plugins` | 5 | 5 | 7 | 6 | 45 |
| `witness-search:test-screen` | 4 | 4 | 168 | 159 | 277 |
| `fern-goldens-weekly:test` | 2 | 2 | 1,220 | 878 | 2,191 |
| `fern-refusals-strict:test` | 1 | 2 | 7 | 5 | 47 |
| `surface-reach:test-fixtures-coverage` | 1 | 1 | 193 | 149 | 334 |
| `gate-timing:test` | 1 | 1 | 117 | 88 | 115 |
| `surface-reach:test-lock` | 1 | 1 | 25 | 24 | 78 |
| 43 other targets, each under 20 s everywhere | 71 | 120 | 19 | 36 | 60 |

### What the spike found, and how

The spike (`nick/crozier-windows-ci-profiling/spike-windows-lane-breakdown`) ran the sweep twice,
uncached: [45840622476](https://github.com/nickderobertis/crozier/actions/runs/45840622476) at Nx parallelism 3, with Windows and Linux on the same processor model,
and [45863948064](https://github.com/nickderobertis/crozier/actions/runs/45863948064) at 4. Its figures were grouped four ways:

- per Nx target and per test case, read from the gate logs by `ci-profile`;
- per crozier phase, with spawn counts, from temporary `CROZIER_PROFILE` timers;
- the cost of one process spawn on each platform, from a micro-benchmark;
- the step under other parallelism and orders, from a replay of the measured task durations
  through the real Nx task graph.

It named these causes:

- **One `ruff format` process per generated file.** `format` was 82.8% of crozier's `generate`
  process-seconds on Windows (7,114 of 8,591 s) against 60.8% on Linux. `crozier-e2e:test` alone
  spawned `ruff` 140,024 times, for 6,147 s on Windows against 1,294 s on Linux. A bare
  `ruff --version` cost a median 16.0 ms on Windows against 2.6 ms on Linux, on the same
  processor model.
- **A serial drain.** Four targets carry `parallelism: false`:
  `surface-reach:test-handwritten-reach`, `surface-reach:test-fixtures-coverage`,
  `surface-repin:test` and `witness-search:test-rate-limit-guard`. They share cargo's
  instrumented build and the host-wide measurement lock. Nx runs each with nothing beside it, so
  one task ran alone for 3,008 s (41%) of the step. The longest chain,
  `crozier-e2e:build-replay` → `crozier-e2e:test` (3,764 s), started its test only at 1,931 s.
- **Real back-off sleeps** in witness-search's rate-limit guard tests.
- **A fourth Nx slot made it worse**: 8,142 s at parallelism 4 against 7,346 s at 3, with
  task-seconds up 45% from contention.
- **Left unsplit**: `crozier-e2e:test`'s cases cost 3,275 s more on Windows than on Linux beyond
  `ruff`, and crozier's `write` phase took 405 s against 12 s.

The replay projected 5,873 s for batched `ruff` alone. Adding scheduling that holds the four
exclusive targets apart only from each other and starts the longest chain first projected
4,596 s, which is the target above.

### The repairs that landed

- [#1013](https://github.com/nickderobertis/crozier/pull/1013): `crozier generate` formats each generation with one `ruff format` process,
  byte-identical, following the caller's Ruff configuration as the per-file calls did.
- [#1011](https://github.com/nickderobertis/crozier/pull/1011): witness-search's rate-limit guard tests prove the back-off schedule against an
  injected clock instead of really sleeping (Windows 72 → 40 s). Gate-level scheduling, starting
  the e2e chain first and letting the exclusive targets overlap other work, was measured in run
  [46480266206](https://github.com/nickderobertis/crozier/actions/runs/46480266206) and **reverted**. Overlap multiplied instrumented-build contention
  (`surface-reach:test-handwritten-reach` 1,476 → 5,431 s on Windows), and the replay's
  fixed-duration assumption did not hold.

### Why the after figure misses

- **The schedule did not change.** `crozier-e2e:test` started at 2,066 s and ended at 5,587 s.
  The exclusive tail then ran alone for 1,894 s, and one task ran alone for 2,558 s of the step
  in all. Even at [#1013](https://github.com/nickderobertis/crozier/pull/1013)'s best Windows `crozier-e2e:test` (1,832 s in run [46527670871](https://github.com/nickderobertis/crozier/actions/runs/46527670871)),
  that shape gives about 2,066 + 1,832 + 1,894 ≈ 5,800 s.
- **This runner was slow.** `crozier-e2e:test`'s cases summed to 13,961 s here against 7,257 s
  for the same code in run [46527670871](https://github.com/nickderobertis/crozier/actions/runs/46527670871): about twice as long, case for case, including cases
  that spawn no `ruff`. The batching is active: Linux `crozier-e2e:test` fell 1,391 → 950 s, and
  Windows `surface-reach:test-residual-attribution` 1,100 → 379 s and `crozier:test` 427 → 367 s.
- **Some targets rose**: `ci-journeys:test` +670 s, `suite-cases:test` +472 s (it has more cases)
  and `witness-search:test-population-screen` +202 s. Six targets are new since the spike:
  `ci-profile`, `ci-profile-journeys`, `profile-runtime`, `fern-goldens-git:test-generation-lock`,
  and the empty aggregators `surface-reach:test` and `fern-goldens-git:test`. Windows
  task-seconds rose from 15,887 to 17,249.

### The comparison chain first (#1021)

The Windows offline step passes `--comparison-first=crozier-e2e` to the gate. The gate then
reads Nx's task graph and starts each task itself, in Nx's pool size (3, or `NX_PARALLEL`).
`crozier-e2e`'s tasks and what they wait on start as soon as they are ready. Every
`parallelism: false` suite starts only once nothing else runs or is ready, and runs alone.
The overlap the spike measured and reverted stays out. `--plan` prints the schedule, stepped
with unit-length tasks, and `tools/ci/tests/windows_schedule.rs` holds it to Nx's own task set
over the real Windows sweep graph. The other lanes leave scheduling to Nx.

## Platform-specific lint

Lint runs once on Linux. `tools/ci/lanes.json` (`platformLint`) names the only checks repeated
elsewhere, because they read different code there: clippy over crates with `cfg(unix)` or
`cfg(windows)` gates and `ty` over `sys.platform` branches on Windows, and clippy over the e2e
suite's `cfg(target_os = "linux")` case on macOS.

## Not on pull request pushes

`tools/ci/lanes.json` (`nonCheckWorkflows`) lists each workflow a push to main starts, and
`lane-inventory:lint` fails one that is unlisted or that a pull request also starts. None gates
anything: `ci-caches.yml` writes the caches above, `budget-history.yml` keeps the budget history, `visual-docs-gallery.yml` publishes the gh-pages
root gallery, `golden-reach-base.yml` publishes the measurement `just census-repin` steps from, and
`release-plz.yml` is CD. `release.yml` is CD too. `visual-docs.yml` deletes a closed pull request's
preview and prunes gh-pages monthly. The broader tier
(`--sweep`) runs by hand and on a manual `ci` dispatch.
