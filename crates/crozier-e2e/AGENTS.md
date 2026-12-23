# crozier-e2e

- **Run it through its target** (`just test-e2e`). It runs on the `e2e` profile
  (`Cargo.toml`: crozier at opt-level 2, every check on), and the binary is the one
  `crozier-e2e:build-replay` leaves in that profile's directory beside this suite's
  `deps/` (Cargo sets `CARGO_BIN_EXE_crozier` only inside the owning package, so
  `crozier_bin()` looks there). Under nextest the run's first test copies it to
  `crozier-e2e-pinned/<NEXTEST_RUN_ID>/`, and every test of the run drives that copy,
  so a rebuild mid-run cannot reach it. A bare `cargo nextest run -p crozier-e2e`
  (dev profile) drives the dev binary and builds nothing: it refuses one older
  than a file cargo built it from (its `crozier.d`), naming the `cargo build`
  to run first. `departures-ledger.sh` runs that build itself. `sdk-env`, `runtime` and
  the corpus recipes use the same profile, so the job compiles the suite once.
- **Paths are repository-relative**: read the tree through `repo_root()`;
  `include_str!` paths are relative to this crate (`../../../docs/...`).
- **The harness runs other projects' tooling** — `corpus_sources.py` for every
  golden, the census and hand-written gates. Each is an
  input of this project's `test` (`e2eReads` in `nx.json`): a script the suite
  starts running must be added there, or a change to it never reruns the
  suite; one it stops running comes out, or a change to it reruns the suite
  for nothing.
- **`test` is three cache targets** (#817). `test-goldens` runs the registered
  golden replays (`*_matches_fern_output`, the overlay gate) behind
  `goldenReads` alone, and records each golden's generate-and-compare seconds
  for `budgets.yaml`. `test-sibling-comparisons` runs `sibling_comparisons::`
  behind `siblingComparisonReads` alone. `test-journeys` runs everything else
  behind `e2eReads`. A replay that starts reading a file outside its target's
  reads adds it there.
- `#[ignore]` is not a tiering mechanism here; the `sdk_env_*` journeys (PyPI)
  are the one exception, run by the `sdk-env` and `runtime` projects.
- **Every un-ignored journey is named in its file's `sdk_env_full_schema!`**
  (`tests/e2e/full_schema.rs`), last in the file: as a twin, which reruns it in
  the `sdk-env` tier with every SDK it generates validated request by request
  (named on the command line, through a config file, or by `crozier compare`,
  whose removed tree is generated again; only a registered golden's source
  under `tests/fixtures/` is left as a replay), or under the reason it
  validates none. A twin fails for a rejection it does not pin
  (`journey ["POST /path": "validator message"]`) and for a pin nothing meets;
  an operation whose schema admits no value is named by
  `full_schema::unsatisfiable` instead. That name holds for every later
  generation whose document declares the operation, so a control making it
  satisfiable runs before the call. An `unsupported-pattern` or
  `validation-unavailable` result (the validator's `RESULT_KINDS`) is pinned
  as a rejection is.
- Tooling surfaces with no golden behind them belong in `crates/crozier-tool-journeys`, so an
  edit to them does not pay for this suite.
