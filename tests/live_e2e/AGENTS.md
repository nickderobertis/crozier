# Live e2e (mock-server) tests

A **pytest** suite that proves a **generated** SDK round-trips over **real HTTP**
against a **spec-shaped mock server**: for every endpoint the SDK documents, it
makes a live request and asserts a value of the method's *declared return type*
comes back. It is the runtime complement to the two static checks — the byte-diff
e2e proves the generated *source*, and the wire tests (`tests/runtime/`) prove the
client's request/response *shaping* matches Fern — this proves the compiled client
actually talks to a server.

It reaches npm (Prism) and PyPI (the venv), so it is promoted out of the
offline step and runs in the `test-linux` lane when affected.

## How it works

- **Spec-driven, not hand-authored.** The endpoint list and the example arguments
  come from the SDK's own generated `reference.md` — one `client.<sub>.<method>(...)`
  usage snippet per typed method, already carrying valid example
  values. `_driver.py` executes each snippet, pointing the client at the mock
  (swapping the placeholder `base_url`, or injecting one when the spec's own
  `servers` made the snippet omit it). Each snippet is parsed as Python and its
  first call on `client` names the endpoint, keyed by the whole attribute path
  (`harbour.berths.list` through nested sub-clients; any identifier Python
  accepts, non-ASCII included), since a real API reuses a method name (`add`,
  `all_`) across sub-clients; a root-client call (`client.<method>(...)`) is
  keyed by its bare method name and driven the same way. A snippet no call can be
  read from (Fern's `client.⚠️_not_supported_yet.…` is no Python) is recorded as
  an undiscovered `<snippet N>` with the reason, never skipped —
  `test_call_discovery.py` drives all three.
  Coverage tracks the spec, and the suite extends to another corpus by adding one
  line to `conftest.FIXTURES` — no per-endpoint code.
- **The mock is Prism** (`@stoplight/prism-cli`, pinned in `conftest.PRISM_PKG`),
  booted per fixture on an ephemeral port in **dynamic, seeded** mode (`-d --seed`):
  it generates each response *from the schema* rather than echoing the spec's
  committed `example`, because real specs carry examples that violate their own
  declared types (a `format: date` field whose example is a full datetime), which
  the SDK correctly rejects. The fixed seed keeps it reproducible.
- **`_relax.py` neutralizes only the request side.** Prism also validates the
  *request* and serves a 4xx (never reaching the success response) when a body is
  absent, a scalar fails a `format`, a required field is missing, or auth is unmet —
  and the generated example snippets trip all of these. Request construction, auth
  included, is covered exactly by the wire tests, so the mock is fed a copy with
  `security` dropped, `requestBody.required` cleared, and each request-body schema
  replaced by `{}` (match-anything). Replacing the schema — rather than editing it —
  is deliberate: a request body is usually a `$ref` into `components.schemas`, which
  is **shared with responses**, so mutating it in place would weaken the response
  validation the test relies on. **Nothing under `responses` is touched.** Do not
  relax responses to make a test pass; fix the generator instead.
- **The assertion is typed, not just "no error".** `_driver._observe` validates the
  returned value against the method's resolved return type
  (`typing.get_type_hints` + `pydantic.TypeAdapter`). A raised `ApiError` or a
  type-mismatched result records a failure; `test_live_e2e.py` asserts every
  endpoint recorded a clean round-trip, that the sweep covered *exactly* the
  reference's endpoints (no silent drop/rename) for every `strict_coverage`
  fixture, and that real pydantic models come back (no trivial all-primitive
  pass).
- **Mock-side failures are skipped, not failed.** A large real spec outruns Prism's
  dynamic response generator: some endpoints 5xx (json-schema-faker crashes) and some
  return a body that omits a field its *own* response schema marks `required`. Both
  are the mock failing to honor the spec, provably independent of which SDK calls it
  (Fern's own client hits them identically), so `_driver._mock_side_reason`
  classifies exactly these two cases — an `ApiError` with `status_code >= 500`, and a
  direct `pydantic.ValidationError` whose every error is `missing` (or Fern 5.20's
  exact generated `ParsingError` wrapping that same cause) — as a **skip** carrying
  the reason. Everything else (a 4xx, a wrong-type field, a failed constraint) still
  fails the gate. This can't mask a crozier bug: the byte-diff e2e independently
  proves each model's required/optional shape against Fern. Do **not** widen this to
  silence a real failure — fix the generator instead.
- **A placeholder snippet is resolved, never skipped.** Fern writes a worked
  example only where it can synthesize the arguments; otherwise `reference.md` gets
  an abbreviated `client.<sub>.<method>(...)` with no constructed client (a raw
  `application/octet-stream` body has no example bytes to invent — Qakka's
  `queues.send_message_binary`). crozier reproduces that
  placeholder byte-for-byte, so the driver *resolves* it: it lifts the client
  construction from a worked example in the same reference
  (`_driver.client_preamble`), fills the required parameters from the method's own
  resolved type hints (`_synthesized_arguments`, values from `_EXAMPLE_VALUES`),
  and makes the call for real. The observation is tagged `synthesized` so
  `test_placeholder_snippet_endpoint_is_driven_for_real` can assert the path ran
  rather than that the endpoint was merely catalogued. An annotation
  `_EXAMPLE_VALUES` cannot fill **raises** — extend the table; do not let an
  endpoint go undriven, and do not classify it out of either catalog.
- **One SDK per subprocess.** Every fixture's package is named `fern`, so two
  cannot coexist in one interpreter; `_driver.py` runs as a subprocess per fixture
  (as `tests/runtime/_recorder.py` does), printing its recording as JSON.

## Committed publisher sources

Every live fixture is a publisher source registered in `tests/fixtures/CORPUS.md`,
never an authored seed, so the sweep proves crozier on real documents; the harness
reads the committed source and Fern golden at run time, and `conftest.FIXTURES` is
the roster. `strict_coverage=False` is for a fixture whose sub-client grouping
crozier does not yet match: it is swept in aggregate, and its structural parity is
left to the byte-diff gate.

How big a fixture is isn't written down here. `conftest.reference_methods()` reads
the endpoint and sub-client catalog out of that fixture's committed
`expected/reference.md` at collection time, so the golden is the count.

## Adding a fixture

Add a `Fixture(...)` to `conftest.FIXTURES` — the generation flags are the runtime
analog of the byte-diff `Corpus` in `crates/crozier-e2e/tests/e2e.rs`; the package must generate as
`fern` so the reference snippets import. For a registered publisher source, set
`registered_source=True` and commit the Fern golden `expected/` (the
`reference.md` drives collection). Everything else — endpoint discovery, fetch, the
mock, the assertions — is automatic. Pick corpora whose *Fern* output generates
cleanly (a spec Fern itself rejects is not a valid target) and whose crozier output
is runnable end to end.

## Skip vs fail

Missing tooling — the `crozier` binary, Node/Prism, or the Python deps — is a
**skip** locally and a hard **failure** under `CI` (`conftest._require`), matching
the wire suite's posture so the mock e2e can never silently no-op in the gate.
`tests/live_e2e/run.sh` additionally gates each tool with an actionable error when
invoked directly.

- Python: `format`, `lint` and `typecheck` only. `test` keeps its own runner and
  these files stay out of the combined coverage floor, because its suite needs
  Prism and a PyPI venv.
