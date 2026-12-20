# tools/ci-profile

Where CI time goes, per lane: steps, Nx targets and test cases (`just ci-profile`). Nothing
in the product depends on it; the repair work on slow lanes and its before/after proof do.

- The JSON (`schema_version: 1`) is an agreed contract: lanes by `job` and `os`, baseline
  figures on each lane's own rows, matched by job, target and case. Change its shape only
  deliberately, with the version. `--job-pair` only adds fields (`job_pairs`, each lane's
  `baseline_job`, and baseline figures on the lane and its steps); without it the report is
  exactly the default lanes' schema-1 report.
- Parse what runners print on CI, not on a terminal: Nx opens each task as a `::group::`
  with its status icon and leaves a failed task's group open, so a task's *first* header
  opens its section. Node 22 (CI) prints TAP into a pipe and Node 23+ prints spec; both
  are read, and a case is a leaf test either way (a suite or a test with subtests groups).
- Every parsed case is reconciled against its runner's own count (nextest's summary,
  pytest's result line, Node's totals, unittest's `Ran N`): a shortfall is named in
  `missing`, never dropped. unittest has no duration for a decorator-skipped test, so its
  count is a range.
- Every live unittest suite, a stage script's nested ones included, runs with
  `--verbose --durations 0`, so each case's seconds are printed;
  `tools/ci/tests/live_suites.rs` holds each live target's command to it (#1022).
- Per-case data exists only where the gate finished: it writes its log when Nx exits, so
  a lane cut off by its time limit keeps targets (job log) but no cases.
- Nx replays a cached task's output, durations included, from the run that produced it.
- Only the GitHub HTTP boundary is doubled in tests (a `gh` on PATH), so those cases skip
  on Windows; the parsing cases run everywhere. Journeys that run real producers (the unittest
  suites, `cargo nextest`) live in `tools/ci-profile-journeys`, keeping host tools out of
  this suite. GitHub reads go through
  `tools/ci/gate-timing/core.mjs` (`command`, `readText`, its validators) — extend it there
  rather than copying it.
