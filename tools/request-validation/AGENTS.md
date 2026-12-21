# request-validation

- `sweep.py` is the golden request-validation measurement; its docstring is the
  contract (invocation, outputs, outcomes, exit codes) and `CALL_FIELDS` the
  one declaration of a `calls.jsonl` record. `closeout` publishes from its
  output; the published invocation is in
  [`docs/byte-match-ledger-measurements/README.md`](../../docs/byte-match-ledger-measurements/README.md#rebuilding-the-request-validation-sweep).
- **A promoted tier** (`lane:live`, Linux): the journey boots real Prism, which
  comes from npm, so it runs with `live-e2e` and stays out of the affected tier
  and the Python coverage floor. Format, lint and typecheck run with the rest.
- **Reuse `tests/live_e2e/_driver.py`; don't fork it.** `_drive.py` overrides
  only where the live suite's behaviour would mis-measure a call; its docstring
  says where.
- **The offline judge is `tests/support/worked_calls_validate.py`, one copy**
  (in `crozier-test-support`, since nx.json forbids an e2e→e2e edge). Its
  `jsonschema`/`regress` pins must equal `full_schema.rs`'s; the journey fails
  if they drift.
- **Every process the sweep starts is its own process group** (`Owned`), stopped
  whole — on completion, startup failure and SIGINT/SIGTERM/SIGHUP — so a Prism
  that `npx` or a wrapper forks never outlives it. Start children through
  `run_owned`/`Owned.start`, never a bare `subprocess`.
- **Only an `Error` violation rejects** (`REJECTING_SEVERITIES`); a response
  carrying only warnings is `accepted-with-warnings`. A change to a record's
  shape or meaning bumps `CONTRACT_VERSION`.
- **The Prism pin is `tests/live_e2e/conftest.py`'s `PRISM_PKG`**; the sweep
  refuses any other version on PATH.
- The journey runs a copy of the tool in a scratch checkout, because the sweep
  reads its registry (the fixture directories holding `expected/`, with
  `tests/fixtures/fern-generator-config.txt`'s flags), sources and pin from the checkout it sits in. A file the sweep starts to read
  is copied there and added to the `test` target's inputs.
- **`type:e2e`, not `type:tier`**: the workspace aggregate reads everything under
  `tools/` and may not depend on a tier, while this project must depend on one
  (`live-e2e`, for its driver and Prism pin).
