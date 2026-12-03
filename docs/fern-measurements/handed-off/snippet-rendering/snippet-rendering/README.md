# `snippet-rendering`

The handed-off root cause `snippet-rendering` from [`docs/openapi-surface/witness-search-fixture-only-bodies-paths/README.md`](../../../../openapi-surface/witness-search-fixture-only-bodies-paths/README.md), measured on a from-scratch document. Its triage row is in [`../../snippet-rendering.tsv`](../../snippet-rendering.tsv); the documents it blocked are compared in [`../README.md`](../README.md).

## The document

A port ledger's three operations share three required header parameters, so they become client headers: `X-Strict-Mode` (boolean, `default: true`), `X-Tenant-Code` (string), `X-Shift-Number` (integer) and `X-Tide-Metres` (number). `POST /manifests` takes a required bare `type: object` body whose schema `example` has a nested object, a list of objects and a number at its top level, the first two longer than the snippet width. `GET /berths` takes a required string `zone` and a required array query `codes[]`; `DELETE /berths` a required array query `ids[]` with an `example`.

## The certified pair's output

`fern-expected/` is the complete, comment-stripped tree the certified pair (Fern CLI 5.163.1, `fernapi/fern-python-sdk` 5.41.3, `assets/scaffolding/metadata.json`) generated for `openapi.yml` under `python_enums`, through `just fern-references measurements handed-off/snippet-rendering/snippet-rendering` (its `docs/fern-measurements/cases.tsv` row), under the shared Fern lock.

## The comparison

The record's three rules, measured: (1) the README and `reference.md` client constructions pass `tenant_code="<X-Tenant-Code>"` alone; the pair leaves the boolean, integer and number headers out. (2) Each top-level value of the free-form body's schema example is printed on one line in both Markdown files, whatever its width. (3) `reference.md`'s worked calls pass `codes_array=[` and `ids_array=[`, while the generated methods take `codes` and `ids`, and its parameter list spells `**codes_array:**`. crozier added the two non-string headers and wrapped the long values (rules 1 and 2), and already passed `codes=`/`ids=` (rule 3).

**Verdict: `fern-defect-departed` (`bracket-query-parameter-call-keyword`).** Rules 1 and 2 were parity gaps, repaired in `src/emit.rs` (`documentation_client_example_args` passes only string and date headers; `build_example_inner` flattens a free-form schema example's top-level values in the Markdown writers). Rule 3 is a standing-kind Fern defect, an example that does not match the signature: `runtime.txt`'s `bracket-query-parameter-call-keyword` sections record the certified SDK's `reference.md` calls failing to bind (`TypeError: got an unexpected keyword argument 'codes_array'`, and `'ids_array'`, sync and async) and crozier's binding and sending the values under the `[]` wire names. crozier keeps the method's own keyword as the catalogued departure ([evidence](../../../../departures/evidence/bracket-query-parameter-call-keyword.md)); the parameter list stays matched. A fourth difference sits beside the cause, in the client docstrings: the pair constructs the client with `strict_mode="YOUR_STRICT_MODE"`, `shift_number="YOUR_SHIFT_NUMBER"` and `tide_metres="YOUR_TIDE_METRES"` against `bool`, `int` and `float` annotations, a `YOUR_*` placeholder for a non-string type, the standing Fern-defect kind crozier had copied. On the manager's ruling it is catalogued here: crozier passes the generator's own placeholder for the declared type, `strict_mode=True`, `shift_number=1` and `tide_metres=1.1`, and keeps `tenant_code="YOUR_TENANT_CODE"`, as the `non-string-client-header-example` departure ([evidence](../../../../departures/evidence/non-string-client-header-example.md)), following the catalogued `date-header-constructor-example`. `runtime.txt` records the certified docstring values failing strict validation against the actual constructor's annotations and reaching the wire as `YOUR_*` header values, and crozier's validating and arriving as `true`, `1` and `1.1` at a local HTTP server (the boolean as JSON text, the `boolean-header-wire-text` departure).

With both departures applied, crozier's tree byte-matches `fern-expected/`.

## What holds it

`crates/crozier-e2e/tests/e2e/handed_off_snippet_rendering.rs` runs the real `crozier` binary over `openapi.yml` and compares its whole tree with `fern-expected/`, every catalogued departure held to its `tests/fixtures/departures-ledger.tsv` lines (`handed_off_snippet_rendering_measurements_match_fern`). `catalogued_snippet_defects_are_what_crozier_writes` reads the departed lines on both sides (the string header's placeholder kept); `snippet_departures_and_repairs_hold_only_their_lines` fails a different certified spelling beside each departure and the boolean header crozier wrote in the README before the repair; `sdk_env_snippet_defect_journeys_hold_for_crozier_and_fern` reruns both `runtime.txt` journeys over both SDKs; `src/emit.rs`'s `snippet_rendering_tests` hold the header, docstring-placeholder and flat-value repairs, and `src/departures.rs`'s `bracket_query_call_keywords_admit_only_the_declared_parameter_spelled_out` and `non_string_client_header_examples_admit_only_the_declared_type` the two rules.

**Regenerated at the certified pair.** The Fern goldens workflow (run
44880783817) regenerated every `fern-expected/` tree this record holds at Fern
CLI 5.216.0 / `fernapi/fern-python-sdk` 5.42.0, the certified pair, and
crozier's comparison holds the record to those trees. Statements above that name Fern CLI
5.163.1 / fern-python-sdk 5.41.3 describe the measurement as first taken, at
the pair certified then; a digest, log or exit code they cite is that run's.
