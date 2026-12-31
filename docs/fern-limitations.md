# Fern 5.20.0 — measured limitations

What `fernapi/fern-python-sdk:5.20.0` **does not do** with an OpenAPI document, as
measured, not as read off a specification. crozier's contract is byte-match with
Fern ([`matching.md`](matching.md)), so a shape Fern discards is a shape no golden
can pin: this file is the record of which shapes those are, so the next person
choosing a fixture does not spend a screen re-deriving it.

The measurements come from four **screens** run on one host on 2026-08-20 — one
each for *serialization*, *auth-and-responses*, *structure-and-media* and
*naming-and-types* — plus the **Round 3** pass that decided what to register from
them. Each screen carried documents from a pinned URL through `fern check` and
then a real local `fern generate`, and cross-checked real documents against
minimal locally authored probes. The screen reports themselves lived in host
scratch outside every repository and are gone; the evidence below is quoted from
them rather than linked, so this file is readable with nothing but this checkout.

**Versions in force for every measurement below:** Fern CLI `5.67.1`
(`fern.config.json`) and generator `fernapi/fern-python-sdk:5.20.0`
(`generators.yml`) — the pin the corpus goldens recorded at the time. crozier is
now certified against Fern CLI `5.216.0` with `fernapi/fern-python-sdk` `5.42.0`
(declared in `assets/scaffolding/metadata.json`): a record below that cites a
committed Fern measurement or a golden regenerated at a later pair, and was
checked against it, names that pair (a committed `probe-expected/` measurement
is regenerated at each pair move, so those name the current pair; others name
Fern CLI 5.200.0 / fern-python-sdk 5.41.25 or 5.163.1 / 5.41.3, pairs certified
before this one, and are history at that pair); every other record stands as
measured at the old pair and has not been re-measured. Runs set
`CI=true`/`GITHUB_ACTIONS=true` to match `tools/fern-goldens/generate-fern-fixture.sh`, which
is why quoted logs carry doubled `::warning::` annotation lines.

## How to read a verdict

Findings are not all the same kind of fact, and the difference decides whether a
future probe is worth running:

| verdict | meaning |
|---|---|
| **implements** | Fern reads the shape and emits output derived from it; registration is warranted only where that behaviour is not already pinned by an existing fixture |
| **discards** | Fern accepts the shape, emits nothing derived from it, and reports nothing |
| **ignores** | Fern emits the node but the modifier under test (a `style`, an `explode`) changes no byte |
| **refuses** | `fern check` exits non-zero on the shape |
| **crashes** | `fern check` passes and `fern generate` fails |
| **coincidence** | Fern's output happens to equal the standard's wire form, produced by an unconditional default rather than by handling the shape |
| **unmeasured** | **an open question**, not a proven absence: no screen probed what Fern emits here, and a probe could still answer it |

A verdict is joined with a qualifier where supply also bore on the outcome:
**supply** (too few verified candidates), **licence** (verified candidates fail the
census licence bar), **pipeline** (crozier's fixture pipeline cannot register the
shape). Those bear on registrability, not on what Fern does.

A **probe** is a minimal, locally authored OpenAPI document isolating one shape.
Probes are evidence about Fern; none is a corpus fixture and none is proposed as
one — the corpus takes real-world specifications only
([`../tests/fixtures/AGENTS.md`](../tests/fixtures/AGENTS.md)).

## What these measurements do *not* establish

The screens measured **Fern**. None of them built or ran crozier, and none
compared a byte of crozier's output against Fern's. Where this file says what
crozier does beside Fern, it is reading crozier's source and says so — the thing
that settles it is the ordinary end-to-end byte comparison the corpus already
does, not this document.

Two pieces of evidence could not be recovered from the screens and are recorded
as absent rather than reconstructed:

- The serialization screen's probe runner created its Fern workspace with
  `mktemp -d /tmp/fernscreen.XXXXXX` and removed it on exit. For probes whose
  `fern check` failed, the generate stage — the only stage that prints the
  workspace path — never ran, so **the literal inner command path for the
  `header-array` probe is unrecoverable**. Its exit code and full diagnostics were
  captured to files and are quoted below; the path is not invented.
- Every generated SDK tree was deleted at the end of its own run. What survives of
  Fern's output is the extracts quoted here.

## Parameter serialization

The largest finding of the round, and the one that changes what a serialization
fixture is worth.

### Fern branches on the declared `style` in exactly one place

An **array** query parameter declared `style: form` with `explode: false` is
comma-joined. Nothing else in the emitted Python reads `style` at all. Measured on
single-parameter control probes, and reproduced by one operation carrying six
query parameters differing only in style:

| probe | declared | Fern emits |
|---|---|---|
| `form-array-explode-false-CONTROL` | `form`, `explode: false`, array | `"probeParam": ",".join(map(str, probe_param))` |
| `form-array-explode-true-CONTROL` | `form`, `explode: true`, array | `"probeParam": probe_param` (httpx repeated key) |
| `pipeDelimited-array-explode-false` | `pipeDelimited`, `explode: false` | `"probeParam": probe_param` — **not** pipe-joined |
| `pipeDelimited-array-explode-absent` | `pipeDelimited`, explode absent | `"probeParam": probe_param` — **not** pipe-joined |
| `spaceDelimited-array` | `spaceDelimited`, `explode: false` | `"probeParam": probe_param` — **not** space-joined |
| `deepObject-real-object` | `deepObject`, object | `convert_and_respect_annotation_metadata(...)` |
| `pipeDelimited-object` / `spaceDelimited-object` | object-valued | `convert_and_respect_annotation_metadata(...)` — the same call, byte-identical |
| `matrix-array` / `label-array` (path) | `matrix` / `label` | `f"probe/{encode_path_param(probe_param)}"` — no `;` or `.` prefix |
| `matrix-object` / `label-object` (path) | object-valued | `encode_path_param(convert_and_respect_annotation_metadata(...))` |
| `cookie-primitive` / `cookie-array` / `cookie-object` | `in: cookie` | **parameter absent from the generated client** |

Every row above ran `fern check` 0 and `fern generate` 0 unless stated otherwise.

- **`pipeDelimited` and `spaceDelimited` arrays are not joined** — verdict
  *discards*. The declared style leaves no trace in the output.
- **Object-valued query parameters are not style-conditioned at all** — verdict
  *coincidence*. `deepObject`, `form` with `explode` true and false,
  `pipeDelimited` and `spaceDelimited` objects all emit byte-identical code, and
  the runtime `query_encoder.py`'s `traverse_query_dict` then flattens *every*
  dict-valued query parameter to `key[subkey]=value` unconditionally. That wire
  form is what `deepObject` prescribes, so **Fern's `deepObject` output coincides
  with the standard rather than Fern implementing `deepObject` as a style**: it
  produces the same encoding for objects that declare `form`.
- **Path parameters ignore `style` entirely.** `matrix` and `label` emit a plain
  `f"probe/{encode_path_param(probe_param)}"`, `fern check` 0, `fern generate` 0.
  Worse than style-blind: `encode_path_param` is `str(jsonable_encoder(obj))`, so a
  `Sequence[str]` path parameter renders Python's `str(['a','b'])` — a literally
  malformed path segment.

*Beside crozier's source:* crozier's whole style-and-explode rule is the
`comma_separated` predicate in `src/ir.rs` — explode explicitly false, style absent
or `form`, resolved schema an array — which selects the same parameters Fern
comma-joins and falls through where Fern falls through. That reading is inference
from source; only a golden proves it.

### Cookie parameters are dropped from the generated client entirely

Fern emits `Skipping cookie parameter, <name>, in <METHOD> <path>` as a
**warning** — `fern check` still prints `All checks passed` and exits 0 — and the
parameter is then absent from the client. Probe `cookie-primitive`, one operation
with one parameter:

```
$ fern check      → exit 0
[api]: Skipping cookie parameter, probeParam, in GET /probe
All checks passed
$ fern generate --group python-sdk --local --preview --output <tmp> --force   → exit 0
```

Emitted call site: **parameter absent from the generated client.**

Measured **188 times across 32 of the 94 documents** the serialization screen
carried. On `MateEke/picture-frame` the check exits 0 with two such warnings and
the emitted SDK contains zero occurrences of the string `cookie`. A cookie fixture
would pin *"both crozier and Fern emit nothing"*, which is why Round 3 registers
none. crozier drops cookie parameters too (`src/ir.rs`, the
`has_unsupported_params` comment), so the two already agree by construction.

### A `content:`-typed parameter collapses to a bare `str`

Probe `param-content-path` emits `def op(self, probe_param: str, ...)`, losing the
declared JSON object. Verdict *discards*.

### Header parameters: a promoted optional array refuses, inline object crashes

The probe's **array-typed header fails `fern check`**. Fern synthesizes an
endpoint example for the header using the parameter *name* as a string, then
rejects its own synthesized example against the array schema. Probe `header-array`,
inner `fern check` exit **1** (the wrapper process exits 0 regardless, so the inner
code was captured to a file):

```
[sdk] 1 error
    [error]
        path: probe.yml -> service -> endpoints -> op -> examples[0] -> headers
        issue: Expected example to be a list. Example is: "probeParam"

Found 1 error and 0 warnings in 0.000 seconds.
```

`fern generate` never ran — the runner guards it behind a zero check exit. This is
the same failure [`../tests/fixtures/CORPUS.md`](../tests/fixtures/CORPUS.md)
records for `jaewook-epcis`, reproduced from first principles on a three-line
specification. The failure does not cover every array header: Komga's registered
golden generates an `Accept` header whose array items reference an object schema.

**What decides it is promotion, not the items** (re-measured for issue #353 on
thirteen documents). The probe's one operation carries the header, so Fern lifts
it to a client-level field, and it is optional with no `default`: that field's
example is the header's name. Every refused document is such a header — with
string or integer items, with a schema or parameter `example`, with a list
`default`, or optional on both of two operations — and each prints `Expected
example to be a list` ([the logs](fern-refusals/example-type-mismatch/evaluation.md#an-optional-promoted-array-header)).
Fern generates from the same inline string items wherever that does not hold:
an optional or required header on one of two operations (a method argument
typed `typing.Sequence[str]`), a required header on every operation (a
`typing.List[str]` client field), and an optional promoted header with a string
`default`, which Fern types `str` and sends the default for — the
[`list-default-not-array` header control](fern-refusals/list-default-not-array/header-array-control.yml)
is that last shape, and the only difference from the probe that matters is its
`default: all`. Each generated tree is committed as an authored probe,
`openapi-surface/authored-probes/353-*`, and crozier byte-matches it; crozier
refuses the refused shape under the registry's `example-type-mismatch` class.

An **inline object-typed header parameter with properties crashes the generator**.
Short.io's registered golden accepts bare `schema: "object"` headers, so this
refusal applies only to the measured subtype. Probe `header-object`:
`fern check` exit **0** (`All checks passed`), `fern generate` exit **1**, tail of
the container traceback:

```
File "/src/fern_python/generators/sdk/declaration_referencers/type_declaration_referencer.py", line 25, in get_filepath
  declaration_fern_filepath = self._types[name.type_id].name.fern_filepath
KeyError: 'type_:ProbeOpRequestProbeParam'
```

### Where the supply ran out, and where it was only test stubs

Six serialization gaps ended **empty**, and the supply is exhausted rather than
unsearched. `matrix-object`, `param-content-path` and `param-content-cookie` each
had one or two candidates carry end to end — short of a primary plus two backups;
`explode-true-simple-header`, `header-array` and `header-object` had none at all.
The screen went past the census's ranked top eight and screened **every remaining
eligible permissively licensed document in the whole 7,137-document census** — six
more, all of which failed `fern check`: `erraggy/oastools` on
`Unsupported OpenAPI version: 3.3.0`, and four `OpenUdon/oas` copies plus
`pb33f/libopenapi` on multipart `is exploded and must be a list` errors.

Four further gaps closed **only on tooling test fixtures** and are therefore not
registrable: `matrix-array`, `label-array-or-object`, `spaceDelimited-object` and
`pipeDelimited-object` each verified, but every candidate is a parser or
code-generator test stub rather than a specification anyone runs an API from — the
"document nobody writes" the real-world constraint exists to exclude — and Fern
discards `matrix` and `label` anyway. The stubs, named so the supply reads as
searched rather than missed:

- `thephpleague/openapi-psr7-validator:tests/stubs/pathParams.yaml`
- `eve0415/oasts:fixtures/{msw-empty-path-3.1,strict-flags-3.1,msw-showcase-3.1}/openapi.yaml`
- `Cornutum/tcases:.../openapi/{styles,normalize-form}.json`
- `micronaut-projects/micronaut-openapi:.../3_0/params-with-style.yml`
- `hey-api/hey-api:specs/3.1.x/rpc-query-styles.yaml`
- `stoicflame/enunciate-openapi:.../arguments/openapi.yml`
- `enorganic/oapi:tests/input-data/parameter-styles.json`

The one non-stub among them,
`on-org/nuxt-openapi-docs-module:playground/docs/openapi/dynamic-query-params.yaml`,
is a real document whose every backup is a stub, so `pipeDelimited-object` cannot
reach a primary plus two backups without them.

## Auth and responses

### The importer drops four security schemes outright

`apiKey` in **query**, `apiKey` in **cookie**, **`mutualTLS`** and HTTP
**`digest`** never reach the generated client. Measured on isolated probes:

| declared security | `fern check` | what Fern generates |
|---|:--:|---|
| `apiKey` in header (control) | 0 | required `api_key: str` → `headers["X-API-Key"]` |
| `apiKey` in **query**, sole scheme, ops secured | **1** | — `Service requires auth, but no auth is defined.` |
| `apiKey` in **cookie**, sole scheme, ops secured | **1** | same refusal |
| `mutualTLS`, sole scheme, ops secured | **1** | same refusal |
| http `digest`, sole scheme, ops secured | **1** | same refusal |
| any of those four declared but **no** operation requires auth | 0 | a **credential-free** client — no `token`, no `api_key`, no `Authorization` |
| unsupported scheme **then** a supported one | 0 | the supported one only; the unsupported scheme leaves no trace |
| `openIdConnect`, sole scheme, all ops secured | 0 | **required** `token: Union[str, Callable[[], str]]` → `Authorization: Bearer` |
| `openIdConnect` with one public operation | 0 | **optional** `token: Optional[...] = None` |
| `oauth2` implicit / password | 0 | `token` → `Authorization: Bearer` (required when every op is secured) |
| operation-level security **alternatives** | 0 | collapses to one credential — the first supported scheme |
| ranged `1XX`/`3XX`/`4XX`/`5XX` response | 0 | **no `errors/` package entry at all**; the operation falls through to `ApiError` — at the certified pair this holds for `1XX`/`3XX` only (see [below](#ranged-1xx-and-3xx-responses-yield-no-error-class)) |

So for those four schemes **there is no such thing as a specification that
isolates the feature**: declare one alone and Fern refuses the document; declare
one unenforced and Fern emits a credential-free client; pair one with a supported
scheme and Fern generates from the supported one. Every proposed primary in the
screen therefore pairs the unsupported scheme with a supported one.

**`openIdConnect` is the exception in that list** — Fern imports it as a bearer
`token`, required when every operation is secured and optional when one operation
is public. Two independent documents show it:
`gh:questsin/UBC-Rogers-CAMARA-Hackathon:API/sim-swap.yaml` (sole scheme, all ops
secured) and `gh:tractionguest/guest-api:openapi.yml` (MIT, 43 ops, all secured),
both exit 0 at both stages and both emit a **required** token.

*Beside crozier's source:* `auth_model` in `src/ir.rs` selects the first header
`apiKey`, http `bearer`/`basic`, or `oauth2` scheme and falls through to
`_ => Auth::Bearer { required: false }`; it returns `Auth::None` only when the
scheme map is *empty*. Read against the two rows above, an openIdConnect-only fully
secured document and an unenforced-unsupported-scheme document both look like
divergences. Inference from source — no screen ran crozier.

### The four `http-digest` witnesses, and why none can be registered

`http-digest` is the one dropped scheme whose whole verified supply fails the
licence bar rather than failing Fern, so the four documents are named here with
their measurements — the supply is exhausted, and re-searching it would repeat
this. Every one carried from its pinned URL through both stages at exit 0, with
`digest` declared and absent from the client:

| witness | `check` | `generate` | declared | credential Fern emitted | licence bar |
|---|:--:|:--:|---|---|---|
| [`mongodb/openapi:openapi/v2/private/openapi-private-preview-sql-interface.yaml`](https://raw.githubusercontent.com/mongodb/openapi/44ea8293091ddf05272f6ef9bf73637a3833cbbe/openapi/v2/private/openapi-private-preview-sql-interface.yaml) | 0 | 0 | `DigestAuth: http/digest` + `ServiceAccounts: oauth2/clientCredentials` | required `token` → `Authorization` (47 files, 9 types, 7 error classes) | specification declares CC BY-NC-SA 3.0 US |
| [`mongodb/openapi:openapi/v2/openapi-preview.yaml`](https://raw.githubusercontent.com/mongodb/openapi/44ea8293091ddf05272f6ef9bf73637a3833cbbe/openapi/v2/openapi-preview.yaml) | 0 | 0 | same pair | required `token` → `Authorization` (46 files, 9 types, 6 error classes) | specification declares CC BY-NC-SA 3.0 US |
| [`mongodb/openapi:openapi/v2/private/openapi-private-preview-invoicereporting.yaml`](https://raw.githubusercontent.com/mongodb/openapi/44ea8293091ddf05272f6ef9bf73637a3833cbbe/openapi/v2/private/openapi-private-preview-invoicereporting.yaml) | 0 | 0 | same pair | required `token` → `Authorization: f"Bearer {self._get_token()}"` (46 files, 9 types, 6 error classes) | specification declares CC BY-NC-SA 3.0 US |
| [`Valiantsin2021/Cypress-Jenkins:automation-excersize-spec.json`](https://raw.githubusercontent.com/Valiantsin2021/Cypress-Jenkins/7ff789585a1615ee88c4deec07dd0a6d2e427ed2/automation-excersize-spec.json) | 0 | 0 | `basicAuth: http/basic` + `digestAuth: http/digest` | optional `username`/`password` → `Authorization` (28 files, 0 types, 0 error classes) | licence tier Q |

Each is Fern generating from the *other* scheme in the document — the
`clientCredentials` OAuth2 flow in the three MongoDB documents, HTTP basic in the
Cypress one — with the digest scheme leaving no trace. The three MongoDB documents
sit in an Apache-2.0 repository while the specification itself declares CC
BY-NC-SA 3.0 US — the same "the repository's licence does not cover the
specification it holds" problem that tier Q names.

### Ranged `1XX` and `3XX` responses yield no error class

A `1XX`/`3XX` response key produces **no `errors/` package entry** and
no `raise` branch; the operation falls through to `ApiError`. `fern check` 0,
`fern generate` 0. Verdict *discards*. At Fern CLI 5.67.1 / fern-python-sdk
5.20.0 a `4XX`/`5XX` key did the same; at the pair then certified (CLI 5.163.1,
fern-python-sdk 5.41.3) it is imported as its own error — `ClientRequestError` for
`4XX`, `ServerError` for `5XX`, each taking an optional `status_code` and raised
for the whole range — as the committed
[`range-4XX`](openapi-surface/probe-expected/range-4XX/) and
[`range-5XX`](openapi-surface/probe-expected/range-5XX/) measurements show.

### All 21 unpinned status exception names are correct — and 428 is `PreconditionError`

**Read this twice before "fixing" anything.** Issue #148 reasoned from RFC 6585
(which calls 428 *"Precondition Required"*) that crozier's `PreconditionError`
was likely wrong. It is not. Fern 5.20.0 (measured at CLI 5.67.1; no committed
reference re-measures it at the certified pair) names the 428 exception
**`PreconditionError`**, and names 412 `PreconditionFailedError`, so the two are
distinct classes and nothing collides. Measured three ways: an isolated 428 probe,
a 21-status probe, and two real documents.

Verbatim from the 21-status probe's `raw_client.py`:

```python
            if _response.status_code == 428:
                raise PreconditionError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,  # type: ignore
                            object_=_response.json(),
                        ),
                    ),
                )
```

and from `errors/precondition_error.py`:

```python
class PreconditionError(ApiError):
    def __init__(self, body: Problem, headers: typing.Optional[typing.Dict[str, str]] = None):
        super().__init__(status_code=428, headers=headers, body=body)
```

A probe declaring all 21 statuses on 21 operations passed `fern check` (exit 0)
and generated (exit 0), emitting exactly 21 error classes. Every class was read
three ways — the `class X(ApiError)` line, the `errors/<module>.py` filename, and
the `super().__init__(status_code=…)` argument — and cross-checked against the
branch the generated `raw_client.py` raises. **Every one of the 21 hand-written
names in crozier's `error_class_name` (`src/ir.rs`) matches, class name,
module filename and status code alike: 0 mismatches out of 21.**

| status | Fern class | `errors/` module | verified real specs emitting it |
|---:|---|---|---:|
| 407 | `ProxyAuthenticationRequiredError` | `proxy_authentication_required_error.py` | 0 (probe only) |
| 408 | `RequestTimeoutError` | `request_timeout_error.py` | 6 |
| 412 | `PreconditionFailedError` | `precondition_failed_error.py` | 5 |
| 414 | `UriTooLongError` | `uri_too_long_error.py` | 1 |
| 417 | `ExpectationFailedError` | `expectation_failed_error.py` | 2 |
| 418 | `ImATeapotError` | `im_a_teapot_error.py` | 4 |
| 421 | `MisdirectedRequestError` | `misdirected_request_error.py` | 0 (probe only) |
| 423 | `LockedError` | `locked_error.py` | 7 |
| 424 | `FailedDependencyError` | `failed_dependency_error.py` | 6 |
| 425 | `TooEarlyError` | `too_early_error.py` | 1 |
| 426 | `UpgradeRequiredError` | `upgrade_required_error.py` | 6 |
| 428 | `PreconditionError` | `precondition_error.py` | 2 |
| 431 | `RequestHeaderFieldsTooLargeError` | `request_header_fields_too_large_error.py` | 1 |
| 451 | `UnavailableForLegalReasonsError` | `unavailable_for_legal_reasons_error.py` | 5 |
| 502 | `BadGatewayError` | `bad_gateway_error.py` | 16 |
| 505 | `HttpVersionNotSupportedError` | `http_version_not_supported_error.py` | 5 |
| 506 | `VariantAlsoNegotiatesError` | `variant_also_negotiates_error.py` | 5 |
| 507 | `InsufficientStorageError` | `insufficient_storage_error.py` | 7 |
| 508 | `LoopDetectedError` | `loop_detected_error.py` | 5 |
| 510 | `NotExtendedError` | `not_extended_error.py` | 6 |
| 511 | `NetworkAuthenticationRequiredError` | `network_authentication_required_error.py` | 5 |

The names being right is not the same as their being *pinned*: eight of the 21
have no registrable witness set, listed under
[What Round 3 did not register](#what-round-3-did-not-register-and-why).

### 407 and 421 — a corpus limit, not a Fern one

**Zero** documents in the eligible pool of 4,864 declare either status anywhere, so
no real specification can pin them. Probed directly, Fern handles both:

| | 407 | 421 |
|---|---|---|
| `fern check` | exit **0**, `All checks passed` | exit **0**, `All checks passed` |
| `fern generate` | exit **0**, packaged SDK | exit **0**, packaged SDK |
| class emitted | `ProxyAuthenticationRequiredError` | `MisdirectedRequestError` |
| module | `errors/proxy_authentication_required_error.py` | `errors/misdirected_request_error.py` |
| `status_code` | 407 | 421 |

The only ways to pin these two are a probe-style specification (which the corpus
rules exclude) or a wider pool.

## Fern exiting zero while doing nothing

Exit codes are the weakest evidence in this whole file. Every failure mode in this
section ends with two zeros.

### `fern check` can exit 0 while the document did not parse

The log carries `Failed to parse openapi document <title>` and a
`CliError: Failed to resolve …`, and then still prints `All checks passed` and
exits 0 — after which Fern generates an empty SDK. Ten of 105 check-passes in the
structure-and-media screen and eight documents in the auth-and-responses screen
are exactly this shape.
[`../tests/fixtures/CORPUS.md`](../tests/fixtures/CORPUS.md) already records it for
`conjur.local` and `digitalocean.com` (*"Fern falsely returned success"*).

The instructive case is `gh:speakeasy-sdks/moov-go`: 73 operations, 235 KB, both
stages exit 0, and the result is a **26-file skeleton with no client, no types and
no errors**, because `"429": {"$ref": "#/components/schemas/RateLimited"}` points
a response at a *schema* and Fern cannot resolve it.

> **The practical rule for any future fixture work:** exit codes are not enough.
> Grep the check log for `Failed to resolve` and `Failed to parse`, and assert the
> generated tree contains `raw_client.py`.

### Duplicate `operationId` silently collapses operations into one method

`networknt/light-rest-4j`'s `openapi-meta/src/test/resources/config/openapi.yaml`
reuses `operationId: showPetById` across **18 operations** and Fern emits one. On
the sibling `openapi-validator/.../config/openapi.yaml`: **22 operations in, 5
client methods out**. Both exit 0 at both stages, so only reading the output finds
it. Across those three documents only 1 of the 15 operations carrying the shapes
they were ranked for (14 for the third) reaches the generated client — and that
document was the census's **#1-ranked candidate** for `matrix-array`,
`matrix-object`, `label-array-or-object` and `cookie-array`. A byte-match fixture on it would have
proved almost nothing about the shapes it was selected for.

### 28 candidates generated a complete, valid, *empty* SDK

Exit 0, packaged, zero endpoints. Seven had no `paths` at all and could never have
been fixtures. The other **21 declared operations that never arrived**, almost all
behind a Path Item `$ref` (`AppcentMobile/medusa` declares 158,
`trajectoryjp/cudi-oss` 98, `1024XEngineer/XE3-ESL` 85, `stellar/stellar-docs`
46) — and **11 of those printed no failure marker at all**. An empty SDK witnesses
no feature, so a screen reading exit codes alone would have proposed several of
them as primaries.

### `fern check` passing does not mean the generator will

Nine of 115 in the auth-and-responses screen, from two distinct causes:

- **AWS-shaped specifications** die with
  `KeyError: 'type_:<Operation>RequestXAmzTarget'` inside the generator —
  `amazonaws.com:cloudtrail@2013-11-01`, `codedeploy@2014-10-06`,
  `codecommit@2015-04-13`, and non-AWS `gh:kciceblue/sshserver` with
  `KeyError: 'type_:GetHealthRequestJatProtocolVersion'`. Not all AWS
  specifications: `cloudfront@2016-11-25` and `redshift@2012-12-01` generate
  cleanly. The cause was not diagnosed; only that it reproduces.
- **Emitted Python that does not parse.** Five documents fail the generator's own
  `ruff check --fix --no-cache --ignore E741 /fern/output` step. The clearest is
  `gh:koxudaxi/fastapi-code-generator:tests/data/openapi/coverage/python_literal_escaping.yaml`,
  a code-injection test fixture whose path template makes Fern emit
  `"items/'+(__import__("os").system("path") or "")+'/detail"` into
  `raw_client.py` — a `SyntaxError`. It was the census's top 418 candidate.

### A Fern overrides fragment is not a specification

`aabiro/xcelsior:fern/openapi-overrides.yml` was counted by the census at 290
operations and 211 `x-fern-ignore` occurrences. It passes both stages and emits 26
`.py` files with **zero** `types/` modules — the runtime scaffold and nothing else;
a one-operation probe emits 30. An `openapi-overrides.yml` fragment cannot serve as
a fixture.

## Structure and media

### Fern silently discards every Path Item `$ref` that is not a remote URL

A two-path probe with one inline operation and one
`$ref: "#/components/pathItems/ViaRef"`, everything resolvable inside the single
file: `fern check` exit 0 `All checks passed`, `fern generate` exit 0, and the
emitted client has `def get_inline` and **no** `def get_via_ref`. Nothing is
reported. This is worse than the "unresolved reference" failure it looks like: it
also happens when the reference is internal and perfectly resolvable.

Reproduced on every real candidate carrying the shape:

| document | declared | emitted |
|---|---|---|
| `SecondBox` | 48 inline + 5 by internal ref | 48 |
| `0rkx/codex-openai-bridge` | 5 + 10 | 5 |
| `apache/apisix` | 6 + 1 | 6 |
| `Sakayori-Iroha-168/Software_Teamwork` | 2 + 22 | 2 |
| `ga4gh/tool-registry-service-schemas` | 10 + 1 **remote-URL** ref | **11** |

A **remote-URL** Path Item `$ref` is the one form that survives.

### Fern emits no client method for `options` or `trace`

An eight-method probe — one path, all eight OpenAPI methods, each with its own
`operationId` — generates a six-endpoint SDK: `get`, `post`, `put`, `patch`,
`delete`, `head`. `options_thing` and `trace_thing` are absent, `fern check` exits
0 with `All checks passed`, and nothing is reported. A fixture named for either
method would pin *Fern emitting nothing* — still a real regression guard, but the
fixture note would have to say so. No row this round registers carries either
method. crozier's `PathItem` (`src/openapi.rs`) deserializes exactly the six
methods Fern emits, so the two already agree by construction.

### A multi-document specification cannot be registered today

The blocker is the **Fern workspace**, not the fetcher. Three facts about this
repository, unchanged by the screen:

1. `tools/fern-goldens/fern-goldens` validates each `CORPUS.md` URL and refuses a path that
   does not end in `.json`/`.yaml`/`.yml`; its `fetch_spec` then requires exactly
   one spec path pointing at an existing non-empty file.
2. `tools/corpus/corpus-lib.sh` does have a repository-clone shape
   (`corpus_fetch_repo`, a `git clone --filter=blob:none` at the pinned ref), but
   the suffix check in (1) makes it unreachable from the golden path — and every
   numbered `CORPUS.md` row is a direct spec URL anyway.
3. `tools/fern-goldens/generate-fern-fixture.sh` copies the one spec file into the workspace,
   leaving its siblings behind.

Given the tree, **Fern resolves relative-file `$ref`s perfectly well**: the
`Foxcapades/softask-api-doc` entry document emits **0** endpoints when fetched
alone, and **31**, across six sub-clients, with its `v1/` tree present in the
workspace.

Three registration shapes would answer this. Each is a decision for the
maintainer, not a lookup:

- **(a) Register a pre-bundled single document.** Some repositories commit one
  (`trajectoryjp/cudi-oss` has `docs/openapi/cudi/gen/bundled.yaml` beside its
  split source). Needs no crozier change and fits the existing `github-raw` method
  exactly — the bundled document gave byte-for-byte the same `fern check` verdict
  as the tree probe (exit 1, the same single `CreateSaleScoped`/`sales_channel_id`
  error, the same 8 warnings). What it does **not** do is exercise multi-document
  resolution: crozier would be handed a flat document, exactly as Fern is.
- **(b) Register the entry document and accept the loss.** This is what happens
  today if such a URL is registered: Fern generates cleanly and the golden omits
  every operation behind a reference. Legitimate only if the row records that the
  golden pins Fern's silent drop.
- **(c) Teach the workspace about a tree** — a manifest cell naming the spec
  directory plus its entry document, `validate_url` accepting it, and
  `generate-fern-fixture.sh` copying the tree. A small, real crozier change; the
  `softask` probe above establishes it would work.

### A `$ref` key is not always a reference

Three of the census's ranked candidates did not carry the shape they were ranked
for, because the census's feature keys are textual matches on a `$ref` key:

- `factset/enterprise-sdk` — 3 counted relative-file and 9 remote-URL refs are
  SCIM data fields literally named `$ref` **inside request-body examples**;
- `Relequestual/openapi-diff-testing` and `fern-api/swift-sdk-comparison` — the
  single counted relative-file ref is Redoc's
  `x-topics[0].content.$ref -> ./docs/getting-started.md`, a pointer to markdown;
- `gematik/api-erp` — all 17 counted remote-URL refs sit inside a media-type
  `example`.

Screen gap membership from the parsed document, not from a census key.

## Naming and types

### Non-ASCII identifiers split three ways, and the middle case is the dangerous one

Each probe is a minimal OpenAPI 3.0.0 document differing from the others in one
identifier, run `fern check` → `fern generate` → `python3 -m py_compile` over every
emitted module:

| probe | identifier under test | `fern check` | `fern generate` | verdict |
|---|---|:--:|:--:|---|
| `schema-name` | schema `気温` | **1** | 1 | **refuses** — `issue: Type name must begin with a letter` |
| `schema-name-mixed` | schema `気温Data` | **1** | 1 | **refuses** |
| `enum-value` | enum members `暑い`, `寒い` | **1** | 1 | **refuses** |
| `property-name` | property `気温` | 0 | **1** | **emits invalid Python** |
| `property-name-cyrillic` | property `температура` | 0 | **1** | **emits invalid Python** |
| `property-name-greek` | property `θερμοκρασία` | 0 | **1** | **emits invalid Python** |
| `param-name` | query parameter `気温` | 0 | **1** | **emits invalid Python** |
| `operationid` | operationId `天気取得` | 0 | **1** | **emits invalid Python** |
| `schema-name-ascii-lead` | schema `Data気温` | 0 | 0 | normalizes → `class Data` |
| `schema-name-latin1` | schema `Medicação` | 0 | 0 | normalizes → `class Medicacao` |
| `property-name-mixed` | properties `a気温b`, `温度C` | 0 | 0 | normalizes → `a_b`, `c` |
| `property-name-latin1` | property `preço` | 0 | 0 | normalizes → `pre_o` |
| `info-title` | `info.title: 推奨データセット` | 0 | 0 | accepted; never reaches an identifier |
| `path-segment` | path `/天気/current` | 0 | 0 | accepted; emitted verbatim as a URL string |

For the three refusing probes the recorded `fern generate` exit is 1 as well; the
`fern check` refusal is the finding, and the screen's verdict for them is a
rejection.

The middle block is the dangerous one: `fern check` passes and the **generator
fails on its own output**. Every probe that generated also passed
`python3 -m py_compile` on every emitted module (exit 0), so "emits invalid Python"
is Fern failing on what it wrote, not an artefact of how it was checked.

### Float, list and object enum members are accepted and the enum is discarded

| probe | enum declared | `fern check` | `fern generate` | emitted |
|---|---|:--:|:--:|---|
| `enum-member-float` | `[1.5, 2.25]` | 0 | 0 | `Kind = float` — no members |
| `enum-member-list` | `[[a,b],[c,d]]` | 0 | 0 | `Kind = typing.List[str]` |
| `enum-member-object` | `[{a:1},{b:2}]` | 0 | 0 | `Kind = typing.Dict[str, typing.Any]` |

No `Literal`, no members, nothing reported. A golden here pins the *absence* of the
enum.

### Seven naming and type gaps have no complete proposable set

| gap | reason |
|---|---|
| `nonascii-schema-name` | **Fern refuses the shape** — all nine licence-defensible candidates fail `fern check` |
| `nonascii-param-name` | **Fern emits invalid Python** — all three candidates fail |
| `nonascii-path-segment` | **zero documents in the pool carry it**, and Fern handles it anyway: a path segment is emitted verbatim as a URL string |
| `nonascii-operationId` | pool exhausted at 1 eligible (`naming.nonascii.operationId`: 10 documents, A=1 B=4, 5 untiered) |
| `enum-member-float` | pool exhausted at 2 eligible (`types.enum.member.float`: 353 documents, B=2, 351 untiered) |
| `enum-member-object` | pool exhausted at 1 eligible (`types.enum.member.object`: 6 documents, A=1 B=1, 4 untiered) |
| `enum-member-list` | both clean generates are licence **tier Q**, quarantined — a do-not-propose rule, not a gap in verification |

Every tier A/B document in the three exhausted pools was examined. Widening any of
them means extending the census's licence tiering to documents it never tiered,
which is census work rather than screening work — for `types.enum.member.float`
alone that is 351 documents.


### A same-property nested union keeps Fern's wrapped wire — a suspected defect, not yet shown failing

Measured at Fern CLI 5.163.1 with `fernapi/fern-python-sdk` 5.41.3 on corpus row
3001, `formbricks`. crozier byte-matches the golden, so it carries the same
behaviour. Nothing yet demonstrates a failure at runtime, so this is no
[departure](departures/README.md). It is recorded here until one is shown.

`conditionGroup`'s `rightOperand` is an `anyOf` of a `static` object and a second
`anyOf` of three objects: `element`, `variable` and `hiddenField`. All of them
are tagged by the same `type` property and own a `value` field. Fern infers a
discriminated union on `type` and names the second member after its last tag. The
golden's
[`condition_group_conditions_item_zero_right_operand.py`](../tests/fixtures/formbricks/expected/src/fern/types/condition_group_conditions_item_zero_right_operand.py)
holds `_Static` and `_HiddenField`, where `_HiddenField.value` is the inner
three-way union, under `pydantic.Field(discriminator="type")`. The schema's wire
form is flat, for example `{"type": "element", "value": "x", "meta": {}}`.

- **Send.** `_HiddenField(value=…Element(type="element", value="x"))` serializes
  as `{"type": "hiddenField", "value": {"type": "element", "value": "x"}}`. Its
  outer `value` is an object where every member of the inner `anyOf` requires a
  string, so the payload fails the document's own schema.
- **Read.** Pydantic dispatches on the outer `type` before any member validator
  runs. A flat `element` or `variable` payload names a tag the outer union does
  not list, so it is rejected. A flat `hiddenField` payload selects `_HiddenField`,
  whose `value` must then be the inner model, not the string the schema sends.

The [`nested-discriminator-flat-wire`](departures/README.md#nested-discriminator-flat-wire)
repair does not transfer. That repair keys flat detection on the outer tag and
writes the outer tag over the inner fields. Here the inner variants carry the
same `type` property, with tags the outer union lacks, and their own `value`, so
reusing it would overwrite `element` with `hiddenField` on send. It also could not
tell a flat payload from a wrapped one on read. A correct repair needs a change to
the public outer alias or a second, same-property adapter. Both are follow-up
work, and its first step is a runtime demonstration against a schema-validating
stub.

## Measurement caveats that outlive this round

### Witness count and witness *independence* are different measures

The screens reported how many documents witnessed a shape; they did not report how
many **independent** documents did, and the two come apart. Round 3 hit it twice:

- Statuses 505, 506, 508 and 511 each have five eligible, licence-clean,
  screen-verified witnesses emitting the same exception class — and those five are
  revisions of just two APIs, `amazonaws.com:cloudfront` (four revisions) and
  `amazonaws.com:redshift`.
- `Ekveer-Sahoo/kepel-xenia` and `jaccen/AIRoute` are forks of one document —
  188,400 against 188,477 bytes — and would otherwise have served as two
  independent backups for status 426.

A count of three witnesses is not a claim that three independent things agree.
Whether that matters depends on **what the fixture pins**. For an exception class
*name*, measured identical across every witness, a fork-family witness pins it just
as correctly as an unrelated one — so the count is the right measure and all four
statuses above were registered. For a fixture pinning a *shape*, it would not be.
Round 3 therefore applied independence one level down: to choosing among equally
eligible backups, where preferring two different documents over two forks costs
nothing — and not to deciding whether a gap is closable at all.

### The four screens applied different licence bars

The most reusable finding of the round, and no screen could see it from inside
itself. Joining the census's own licence pass (`licence-evidence.jsonl`, 1,066
records, 243 of them tier Q) to what each screen proposed shows the four disagreed
about what "verified" meant:

| screen | joined the licence pass? | candidates clean |
|---|---|---|
| naming-and-types | yes, and said so | 46 of 48 |
| serialization | yes — quarantined 11 of its 70 ranked candidates | 51 of 96 |
| structure-and-media | only partly | 31 of 54 |
| auth-and-responses | no | 18 of 39 |

Two exclusion reasons behind those numbers are **not** the same thing, and a reader
comparing screens will otherwise conflate them:

- **Licence tier Q** — the census *verified* that the document describes a
  third-party API whose licence is not the host repository's. This is the same
  distinction [`../tests/fixtures/CORPUS.md`](../tests/fixtures/CORPUS.md) already
  draws in rejecting `assemblyai-autosdk`.
- **Licence untiered** — the census never measured a licence for the document at
  all. Not a failed check but an absent one; Round 3 treats an unmeasured licence
  as ineligible rather than settling it mid-dispatch.

What the join cost, concretely: an MIT tutorial repository holding AbstractAPI's
specification; a CC0 catalogue holding HERE's under a "HERE Documentation
License"; three `mongodb/openapi` documents whose specification declares **CC
BY-NC-SA 3.0 US**; a permissive repository holding Google's under CC BY 3.0.

Two consequences worth recording so the supply is not re-searched:

- **`http-digest` has no redistribution-compatible witness at all** — a distinct
  empty reason from any the screens recorded, since all four of its verified
  witnesses fail the licence bar rather than failing Fern. They are named with
  their measurements under
  [The four `http-digest` witnesses](#the-four-http-digest-witnesses-and-why-none-can-be-registered):
  three MongoDB documents whose specification declares CC BY-NC-SA 3.0 US, and one
  tier-Q document.
- **`oauth2-implicit` is the near miss beside it**: its one licence-clean
  candidate, `xataio/xata`, declares zero operations, and an empty SDK is not a
  witness.

### Two exclusions a name-based filter does not catch

Both were missed by exclusion-by-repository-name and caught only by reading each
candidate's own `info.title` against the recorded do-not-retry names. The next
screen will need the same second pass.

- `atacan/AssemblyAI` (both `openapi.yaml` and `original_openapi.yaml`) and the
  `gr2m/ai-provider-monitor` cache copy are the **AssemblyAI** specification
  re-hosted in third-party repositories.
  [`../tests/fixtures/CORPUS.md`](../tests/fixtures/CORPUS.md) records
  `assemblyai-autosdk` as REJECTED because its *source* licence is
  revenue-limited, and a host repository's MIT or ISC licence does not change the
  licence of the specification it re-hosts.
- `open-feature/protocol:service/event-streams.yaml` is the same ref recorded
  DROPPED as `openfeature-protocol`, independently reproduced at `fern check`
  exit 1.

## Round 4 — resolving the eighteen unmeasured rows

Round 3 left eighteen rows reading **unmeasured**: open questions, not proven
absences. Round 4 closes them one family at a time, and each subsection below
records the evidence for its own rows. Every Round 4 measurement was taken on
2026-08-22 under the pins this file already declares — Fern CLI `5.67.1`,
generator `fernapi/fern-python-sdk:5.20.0`, `CI=true`/`GITHUB_ACTIONS=true` —
against a workspace scaffolded exactly as `tools/fern-goldens/generate-fern-fixture.sh`
builds one.

**Fourteen of the eighteen are documented limitations. Two are registrable, and
both were registered.** The remaining two are shapes Fern *does* implement and a
committed, byte-matching golden already pins, so they warrant no new fixture. No
row is left unmeasured, and none of the eighteen resolved as a supply or licence
limit dressed up as a Fern result: every verdict is a measurement of what the
generator emitted. Three rows — `components-links`, `link-requestBody` and
`link-server` — carry a `+ supply` qualifier, but in all three the discard is
established by probe independently of the candidate pool, and the shortfall bears
only on registrability. That is the round's finding, and it lands the same way
round 3's did. Round 3 recorded four gaps of fifty-nine clearing both bars, with
eighteen of the remainder standing as open questions rather than proven absences;
closing all eighteen makes the standing tally **six of fifty-nine**, not four.
The eighteen were not a hidden reservoir of gaps — issue #148 assumed this
surface was full of them, and measured end to end it is mostly shapes Fern
flattens, discards or refuses. But it is not empty either, which is the half of
round 3's result that needed testing rather than repeating: two of the eighteen
were real, and are corpus rows today.

Two evidence routes are in play, and they are not equally cheap. **Route 1**
reads a committed golden: `tests/fixtures/<name>/expected/` is Fern's real
output on a real specification, already byte-matched by the gate, so where a
corpus row's *own source document* declares the shape under test its golden
already shows what Fern did with it. The route is only sound when the shape is
shown **present in the source, quantified**, before its absence from the golden
means anything. **Route 2** is a probe — a minimal locally authored document
isolating one shape, carried through `fern check` and a real `fern generate` —
and is what a row gets when no committed golden's source declares its shape at
all.

### Round 4 — servers and XML

Five rows, all **discards**. Nothing in this family is registrable: Fern emitted
nothing derived from any of the five shapes, so a fixture would pin an
unconditional default and prove nothing.

#### One environment member, always — checked across the whole corpus

Every claim in the two `servers` rows below rests on Fern's environment enum, so
the enum's shape was checked exhaustively first rather than sampled. Of 105
committed `expected/` trees, 71 contain an `environment.py`, and **every one of
them declares exactly one member**:

```console
$ ls -d tests/fixtures/*/expected | wc -l
105
$ ls tests/fixtures/*/expected/src/fern/environment.py | wc -l
71
$ for f in tests/fixtures/*/expected/src/fern/environment.py; do
>   grep -cE '^    [A-Z0-9_]+ = ' "$f"
> done | sort | uniq -c
     71 1
$ grep -hE '^    [A-Z0-9_]+ = ' tests/fixtures/*/expected/src/fern/environment.py \
>   | sed 's/ =.*//' | sort | uniq -c
     66     DEFAULT
      5     PRODUCTION
```

Two member names exist in the entire corpus and no document produces two
members. The 34 trees with no `environment.py` are the ones with nothing to
emit — across all 34 sources exactly one mentions `servers` at all, and it
declares an empty array:

```console
$ for d in tests/fixtures/*/expected; do
>   n=$(basename "$(dirname "$d")")
>   [ -f "$d/src/fern/environment.py" ] || echo "$n"
> done > /tmp/noenv; wc -l < /tmp/noenv
34
$ while read -r n; do
>   f=$(ls tests/fixtures/$n/openapi.* .local/corpus/$n/openapi.* 2>/dev/null | head -1)
>   printf '%s %s %s\n' "$n" "$(grep -cE '^ *"?servers"? *:' "$f")" \
>     "$(grep -hE '^ *"?servers"? *:.*' "$f" | head -1)"
> done < /tmp/noenv | awk '$2!=0'
prometheus-x-edge-computing 1 servers: [ ]
```

#### `server-description-multiword` — discards

**Route 1. `traccar.org`, `CORPUS.md` row 60**
(`https://api.apis.guru/v2/specs/traccar.org/5.6/openapi.json`). Its source
declares **six** root servers, every one of them carrying a **multi-word**
description, and **zero** `servers` blocks below the root:

```console
$ jq -r '[.servers[].description] | length, .[]' .local/corpus/traccar.org/openapi.json
6
Demo Server 1
Demo Server 2
Demo Server 3
Demo Server 4
Subscription Server
Other Server
$ jq '[.paths[] | select(.servers)] | length' .local/corpus/traccar.org/openapi.json
0
$ jq '[.paths[][] | objects | select(.servers)] | length' .local/corpus/traccar.org/openapi.json
0
```

`tests/fixtures/traccar.org/expected/src/fern/environment.py` is, in full (the
corpus is comment-stripped, so its two leading blank lines are where Fern's
`# This file was auto-generated…` banner was):

```python
import enum


class FernApiEnvironment(enum.Enum):
    DEFAULT = "https://demo.traccar.org/api"
```

Six descriptions in, one unconditional `DEFAULT` out. Censused across all 91
fetched sources, the goldens split cleanly on word count — every multi-word
description with a golden to read yields `DEFAULT`, every single-word one
yields `PRODUCTION`, with no exception either way:

```console
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import glob, os, re, yaml
> tally = {}
> for f in sorted(glob.glob('.local/corpus/*/openapi.*')):
>     n = os.path.basename(os.path.dirname(f))
>     d = (yaml.safe_load(open(f)).get('servers') or [{}])[0].get('description')
>     if not d:
>         continue
>     env = f'tests/fixtures/{n}/expected/src/fern/environment.py'
>     m = re.findall(r'^    ([A-Z0-9_]+) = ', open(env).read(), re.M) \
>         if os.path.exists(env) else []
>     k = ('multi-word' if len(d.split()) > 1 else 'single-word',
>          m[0] if m else 'no-golden')
>     tally[k] = tally.get(k, 0) + 1
> for k in sorted(tally):
>     print(tally[k], *k)
> PY
18 multi-word DEFAULT
4 multi-word no-golden
4 single-word PRODUCTION
```

`yaml.safe_load` rather than `jq` because the 91 sources are not all JSON — a
JSON-only census silently drops six multi-word witnesses:

```console
$ ls .local/corpus/*/openapi.* | sed 's/.*\.//' | sort | uniq -c
     74 json
     15 yaml
      2 yml
```

| first root server description | words | golden's environment member |
|---|---:|---|
| `apideck.com-vault` — `Production server` | 2 | `DEFAULT = "https://unify.apideck.com"` |
| `apideck.com-proxy` — `Production server` | 2 | `DEFAULT = "https://unify.apideck.com"` |
| `apideck.com-crm` — `Production` | 1 | `PRODUCTION = "https://unify.apideck.com"` |
| `apideck.com-lead` — `Production` | 1 | `PRODUCTION = "https://unify.apideck.com"` |

The first two rows are the control the row needed: same publisher, same base
URL, same single root server, and the *only* difference is the word `server`
appended to the description — which costs the name. The four multi-word
documents with no golden to read are counted separately above and excluded
rather than assumed.

`dnd5eapi.co` (row 42) is worth naming separately because it carries both shapes
in one document — `Production` first, `Local Development` second — and its
golden emits `PRODUCTION = "https://www.dnd5eapi.co"` and nothing else. The
multi-word description contributes no member even when a single-word one beside
it does.

The mechanism is narrower still than "multi-word is dropped": the
`servers-three-levels` probe below gives its root server the **single-word**
description `Root` and gets `DEFAULT` back. So Fern does not derive an
environment name from a description in general: `Production` is recognised, and
other descriptions — multi-word ones and the single word `Root` alike — fall
through to `DEFAULT`. What else the recognised set contains was not measured and
is not claimed here; what the row asked, whether a multi-word description
reaches a name, is answered no.

#### `servers-multiple-path-or-operation` — discards

**Route 1. `apideck.com-file-storage`, `CORPUS.md` row 14**
(`https://api.apis.guru/v2/specs/apideck.com/file-storage/9.3.0/openapi.json`).
This is the one committed golden whose source declares servers below the root at
a **different host** from the root's, which is what makes its silence mean
something:

```console
$ jq -c '.servers' .local/corpus/apideck.com-file-storage/openapi.json
[{"url":"https://unify.apideck.com"}]
$ jq -r '[.paths | to_entries[] as $p | $p.value | to_entries[]
>   | select(.value|type=="object") | select(.value.servers)
>   | "\($p.key) \(.key) -> \(.value.servers[].url)"] | length, .[]' \
>   .local/corpus/apideck.com-file-storage/openapi.json
5
/file-storage/files post -> https://upload.apideck.com
/file-storage/upload-sessions post -> https://upload.apideck.com
/file-storage/upload-sessions/{id} get -> https://upload.apideck.com
/file-storage/upload-sessions/{id} put -> https://upload.apideck.com
/file-storage/upload-sessions/{id}/finish post -> https://upload.apideck.com
```

The golden emits `DEFAULT = "https://unify.apideck.com"` — the root — and the
generated call site for the first of those five operations,
`expected/src/fern/upload_sessions/raw_client.py`, carries a bare relative path
and no base URL of its own:

```python
        _response = self._client_wrapper.httpx_client.request(
            "file-storage/upload-sessions",
            method="POST",
            params={
                "raw": raw,
            },
```

`upload.apideck.com` does appear in the golden, and only where it cannot be a
routing decision — three files hold it, and every occurrence is inside docstring
prose copied verbatim from the specification's own `description`:

```console
$ grep -rl 'upload\.apideck\.com' tests/fixtures/apideck.com-file-storage/expected/ | sort
tests/fixtures/apideck.com-file-storage/expected/reference.md
tests/fixtures/apideck.com-file-storage/expected/src/fern/upload_sessions/client.py
tests/fixtures/apideck.com-file-storage/expected/src/fern/upload_sessions/raw_client.py
```

— e.g. *"Note that the base URL is upload.apideck.com instead of
unify.apideck.com."* The SDK documents the override in English and then ignores
it, which is the sharpest possible form of the finding.

No golden anywhere assigns a base URL per operation. Every `base_url=` in every
golden's `src/` is one of four forms:

```console
$ grep -rhoE 'base_url=[A-Za-z_.]+|base_url="[^"]*"' tests/fixtures/*/expected/src/ \
>   | sort | uniq -c | sort -rn
    844 base_url=base_url
    360 base_url="https://yourhost.com/path/to/api"
    210 base_url=self.get_base_url
    140 base_url=_get_base_url
```

`base_url=base_url` and `_get_base_url(...)` thread the constructor argument,
falling back to `environment.value`; `self.get_base_url` reads it back inside
the request layer; the literal is Fern's placeholder in generated docstring
`Examples` blocks. None of the four names a host from a `servers` block below
the root.

`twilio.com-twilio_voice_v1` (row 61) is recorded here as the *weaker* witness
it is. It declares 17 Path Item `servers` blocks — but every one of them repeats
the root URL, so its single `DEFAULT` member cannot distinguish discarding from
honouring:

```console
$ jq -c '.servers' .local/corpus/twilio.com-twilio_voice_v1/openapi.json
[{"url":"https://voice.twilio.com"}]
$ jq '[.paths[] | select(.servers)] | length' .local/corpus/twilio.com-twilio_voice_v1/openapi.json
17
$ jq -r '[.paths[] | select(.servers) | .servers[].url] | unique | .[]' \
>   .local/corpus/twilio.com-twilio_voice_v1/openapi.json
https://voice.twilio.com
```

The verdict rests on `apideck.com-file-storage`, not on this row.

#### `servers-three-levels` — discards

**Route 2 — a probe.** No committed golden's source declares a `servers` block
at all three levels: `apideck.com-file-storage` has root plus Operation,
`twilio.com-twilio_voice_v1` root plus Path Item, and nothing in the corpus has
both below the root. So this row cannot be answered from a golden and was
probed.

The probe declares one server at each level, each on its own host, and one
operation inheriting from each level. In full:

```yaml
openapi: 3.0.3
info:
  title: servers three levels probe
  version: 1.0.0
servers:
  - url: https://root.example.com
    description: Root
paths:
  /root-only:
    get:
      operationId: rootOnly
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Thing"
  /overridden:
    servers:
      - url: https://path-level.example.com
        description: PathLevel
    get:
      operationId: pathOverride
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Thing"
    post:
      operationId: operationOverride
      servers:
        - url: https://operation-level.example.com
          description: OperationLevel
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Thing"
components:
  schemas:
    Thing:
      type: object
      properties:
        id:
          type: string
      required:
        - id
```

`fern check` **exit 0**, `fern generate` **exit 0**; neither reported anything
about the overrides. The generated `src/fern/environment.py` is, in full, as
Fern emitted it (banner included — a probe is not comment-stripped):

```python
# This file was auto-generated by Fern from our API Definition.

import enum


class FernApiEnvironment(enum.Enum):
    DEFAULT = "https://root.example.com"
```

and that line is the **only** occurrence of any of the three hosts anywhere in
the generated tree (run from the probe workspace, not the repository):

```console
$ grep -rn 'root.example.com\|path-level.example.com\|operation-level.example.com' \
>   preview/fern-python-sdk/
preview/fern-python-sdk/src/fern/environment.py:7:    DEFAULT = "https://root.example.com"
```

Both overrides are discarded silently, and `Root` — a *single*-word description
— still yields `DEFAULT`, which is the observation the
`server-description-multiword` row above leans on.

#### `xml-request` and `xml-response` — discards

**`application/xml` is not settled by any committed golden. Decided
explicitly.** The two AWS Query-protocol rows are the corpus's XML documents,
and they declare `text/xml`, never `application/xml`:

```console
$ tools/corpus/fetch-corpus.sh          # all 91 link-ok rows, into .local/corpus/
$ ls -d .local/corpus/*/ | wc -l
91
$ grep -rl 'application/xml' .local/corpus | wc -l
0
$ ls tests/fixtures/*/openapi.* | wc -l
31
$ grep -l 'application/xml' tests/fixtures/*/openapi.* | wc -l
0
$ grep -rhoE '[a-z]+/[a-z0-9.+-]*xml[a-z0-9.+-]*' .local/corpus \
>   | sort | uniq -c | sort -rn
    644 text/xml
     15 image/svg+xml
      7 application/atom+xml
      5 application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
      1 gadgets/activitystream-gadget.xml
      1 application/gpx+xml
```

All 91 `link-ok` sources were fetched from their pinned `CORPUS.md` URLs with
the repository's own `tools/corpus/fetch-corpus.sh` and searched, together with all
31 vendored fixture specs: **zero** declare `application/xml`. The XML-ish media
types that *are* present are `text/xml` (`amazonaws.com-cloudformation`,
`amazonaws.com-cloudfront`), `image/svg+xml` (`atlassian.com-jira`,
`color.pizza`), `application/gpx+xml` and the XLSX type (`traccar.org`), and
`application/atom+xml` (`github.com`, which has no golden — `CORPUS.md` records
it DROPPED at `fern check`). The `gadgets/…` line is the deliberately loose
pattern catching a URL path inside a description, not a media type. So Route 1
cannot finish these two rows and **both rest on a probe**, not on the CloudFront
reading.

**Route 2 — a probe.** One document, three operations against one `Widget`
schema that also carries an OpenAPI `xml` Object (`name`, `wrapped`,
`attribute`, a renamed property): a JSON control, a `POST` with a **required**
`application/xml` request body, and a `GET` with an `application/xml` response.
In full:

```yaml
openapi: 3.0.3
info:
  title: xml media probe
  version: 1.0.0
servers:
  - url: https://api.example.com
paths:
  /json-control:
    post:
      operationId: jsonControl
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Widget"
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Widget"
  /xml-request:
    post:
      operationId: xmlRequest
      requestBody:
        required: true
        content:
          application/xml:
            schema:
              $ref: "#/components/schemas/Widget"
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Widget"
  /xml-response:
    get:
      operationId: xmlResponse
      responses:
        "200":
          description: ok
          content:
            application/xml:
              schema:
                $ref: "#/components/schemas/Widget"
components:
  schemas:
    Widget:
      type: object
      xml:
        name: widget
        wrapped: true
      properties:
        id:
          type: string
          xml:
            attribute: true
        name:
          type: string
          xml:
            name: widgetName
      required:
        - id
```

`fern check` **exit 0**, `fern generate` **exit 0**; neither reported anything
about the media type. The emitted `src/fern/raw_client.py` — control first, so
the difference is legible:

```python
    def json_control(
        self, *, id: str, name: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Widget]:
        """
        Parameters
        ----------
        id : str

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Widget]
            ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "json-control",
            method="POST",
            json={
                "id": id,
                "name": name,
            },
            request_options=request_options,
            omit=OMIT,
        )
```

```python
    def xml_request(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Widget]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Widget]
            ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "xml-request",
            method="POST",
            request_options=request_options,
        )
```

```python
    def xml_response(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "xml-response",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
```

`xml_request` takes **no body argument at all** and sends no `json=`, `data=` or
`content=`: the required request body is not merely unserialised, it is gone,
and the generated method cannot send one. `xml_response` returns
`HttpResponse[None]` and hands back `data=None` without touching the body; the
declared `Widget` response schema reaches nothing. `reference.md` documents both
as `client.xml_request()` and `client.xml_response()`, no arguments.

The `xml` Object is discarded with the media type. Every occurrence of the
string `xml` in the generated tree is the operationId-derived method name or the
URL path that produced it; `widgetName`, `wrapped` and `attribute` appear
nowhere. `Widget` itself is still emitted — but only because the JSON control
operation references it; the XML operations contribute nothing to it.

This matches, and now explains, what `amazonaws.com-cloudfront` (row 89) shows
for `text/xml` — a source dense with XML, and a golden that reads every response
as JSON and nothing else:

```console
$ grep -o 'text/xml' .local/corpus/amazonaws.com-cloudfront/openapi.json | wc -l
256
$ jq '[.. | objects | select(has("xml"))] | length' \
>   .local/corpus/amazonaws.com-cloudfront/openapi.json
33
$ grep -rhoE '_response\.(json|text|content|iter_[a-z]+)\(\)' \
>   tests/fixtures/amazonaws.com-cloudfront/expected/src/ | sort | uniq -c
    192 _response.json()
```

The CloudFront golden is corroboration for the shape of the behaviour; it is not
the evidence for these rows, because its source declares a different media type.

#### Nothing registrable, and what that means for the rows behind this one

No row in this family is **REGISTRABLE**. In each of the five, what Fern emitted
is an unconditional default or an outright absence, and no byte of the output is
derived from the shape under test — so a fixture would pin the default, not the
feature, which is the `deepObject` failure mode this whole exercise exists to
avoid. No deletion-control generation was run: this records what the measured
output contains, not a byte comparison against a shape-stripped document.

The evidence generalises along one axis, and the axis is narrower than "document
metadata". What was measured is that **Fern's importer keeps one server URL for
the whole client and one wire format for every body**, and that everything the
document says beyond those two facts — a second server, a server below the root,
a description, a non-JSON media type — is dropped without a diagnostic. That is
a statement about the *inputs Fern's IR has a slot for*, not about metadata as a
category.

- **For `m2-links-encoding`:** the same reading predicts null. A Link object
  describes a relationship between two operations and an Encoding object
  describes a per-part wire format; neither has a slot in an IR that keeps one
  base URL and assumes JSON, and the `xml-request` result is the direct
  precedent — Fern discarded a *required* request body rather than represent a
  body it had no wire format for. Descoping `m2` on this basis is defensible. It
  is not proven: no Link or Encoding object was measured here, and the six `m2`
  rows are still `unmeasured` until one is. They were not descoped — every one was
  measured, and the prediction held: see
  [links and encoding](#round-4--links-and-encoding).
- **For `m3-schema-shapes`:** this result predicts nothing. Every discard above
  is a *routing or wire-format* input, and the one place the probe touched the
  type system it behaved correctly — `Widget` was emitted with the right fields
  the moment a JSON operation referenced it. The `m3` rows (`const`, multi-type
  arrays, cycles, nesting depth, normalization collisions) feed the type
  machinery Fern demonstrably does implement, and nothing measured here is
  evidence about them either way. This family is **not** grounds to drop `m3`.

### Round 4 — links and encoding

Six rows. The four link rows are **discards** and behave alike. The two encoding
rows do not, and both carry a split cell: `encoding-object` **implements**
`contentType` and **discards** per-part `headers`, and
`encoding-explode-or-allowReserved` is **refused** at check time in one
configuration and **ignored** at generate time in the other six.

`contentType` is the only thing Round 4 measured Fern to
[**implement**](#how-to-read-a-verdict), and it is the first such result in this
file — Round 3 produced no row that reached one. It still proposes no fixture, and
no `REGISTRABLE` candidate set: `CORPUS.md` rows 73 and 76 already pin that
behaviour, with goldens crozier byte-matches.

#### No corpus document declares these fields — so five of the six rows are probes

Route 1 needs the shape present in a golden's own source, quantified, before its
absence from the golden means anything. Censused across all 91 fetched `link-ok`
sources and all 31 vendored fixture specs, **two** documents declare a Link object
and **two** declare an Encoding object, and between them they declare *none* of the
five fields these six rows are about:

```console
$ tools/corpus/fetch-corpus.sh          # all 91 link-ok rows, into .local/corpus/
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import glob, os, yaml
> def links(n):
>     "every Link object: response-level, in components.responses, and components.links"
>     out = []
>     def take(m, where):
>         for k, v in (m or {}).items():
>             out.append((where, k, v if isinstance(v, dict) else {}))
>     def walk(x):
>         if isinstance(x, dict):
>             if isinstance(x.get('links'), dict): take(x['links'], 'response')
>             for v in x.values(): walk(v)
>         elif isinstance(x, list):
>             for v in x: walk(v)
>     walk(n.get('paths') or {})
>     walk((n.get('components') or {}).get('responses') or {})
>     take((n.get('components') or {}).get('links'), 'components.links')
>     return out
> tot = {}
> for f in sorted(glob.glob('.local/corpus/*/openapi.*')) + sorted(glob.glob('tests/fixtures/*/openapi.*')):
>     name = os.path.basename(os.path.dirname(f))
>     ls = links(yaml.safe_load(open(f)))
>     if not ls: continue
>     c = {'total': len(ls)}
>     for w, k, v in ls:
>         c[w] = c.get(w, 0) + 1
>         for field in ('description', 'requestBody', 'server', '$ref'):
>             if field in v: c[field] = c.get(field, 0) + 1
>     print(name, c)
>     for k, v in c.items(): tot[k] = tot.get(k, 0) + v
> print('TOTAL', tot)
> PY
apideck.com-crm {'total': 24, 'response': 24}
gambitcomm.local-mimic {'total': 16, 'response': 16}
TOTAL {'total': 40, 'response': 40}
```

Forty Link objects in the whole corpus, all response-level, and the counters for
`description`, `requestBody`, `server` and `$ref` never fire — so no key for them
appears at all. `components.links` is likewise absent from both documents:

```console
$ jq '.components | has("links")' .local/corpus/gambitcomm.local-mimic/openapi.json
false
$ jq '.components | has("links")' .local/corpus/apideck.com-crm/openapi.json
false
```

The Encoding census is the mirror image — the two fields the
`encoding-explode-or-allowReserved` row is about are declared **zero** times, while
`contentType`, `headers` and `style` are dense:

```console
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import glob, os, yaml
> FIELDS = ('contentType', 'headers', 'style', 'explode', 'allowReserved')
> tot = {}
> for f in sorted(glob.glob('.local/corpus/*/openapi.*')) + sorted(glob.glob('tests/fixtures/*/openapi.*')):
>     name, c = os.path.basename(os.path.dirname(f)), {}
>     def walk(x):
>         if isinstance(x, dict):
>             for k, v in x.items():
>                 if k == 'content' and isinstance(v, dict):
>                     for mto in v.values():
>                         for e in ((mto or {}).get('encoding') or {}).values() if isinstance(mto, dict) else []:
>                             c['encoding'] = c.get('encoding', 0) + 1
>                             for fld in FIELDS:
>                                 if fld in (e or {}): c[fld] = c.get(fld, 0) + 1
>                 walk(v)
>         elif isinstance(x, list):
>             for v in x: walk(v)
>     walk(yaml.safe_load(open(f)))
>     if not c: continue
>     print(name, {k: c.get(k, 0) for k in ('encoding',) + FIELDS})
>     for k, v in c.items(): tot[k] = tot.get(k, 0) + v
> print('TOTAL', {k: tot.get(k, 0) for k in ('encoding',) + FIELDS})
> PY
free5gc-namf-communication {'encoding': 23, 'contentType': 23, 'headers': 14, 'style': 23, 'explode': 0, 'allowReserved': 0}
free5gc-pdu-session {'encoding': 99, 'contentType': 99, 'headers': 58, 'style': 99, 'explode': 0, 'allowReserved': 0}
TOTAL {'encoding': 122, 'contentType': 122, 'headers': 72, 'style': 122, 'explode': 0, 'allowReserved': 0}
```

A raw `grep` for `explode` in `free5gc-pdu-session` **does** hit, 58 times, and every
hit is a trap: it is the `explode` of a *Header* Object nested inside
`encoding.<part>.headers.<name>`, not the Encoding Object's own field. The census
above reads structure rather than text for exactly that reason.

So the route split is: `encoding-object` is Route 1, settled by a committed golden.
The other five are Route 2 — the corpus cannot answer them, and every one of them
was probed.

#### The container result, and what it does *not* finish

Both Link-declaring goldens discard the Link container whole, which is worth
recording because it is what makes the probe's silence unsurprising rather than
suspicious.

**`gambitcomm.local-mimic`, `CORPUS.md` row 47**
(`https://api.apis.guru/v2/specs/gambitcomm.local/mimic/21.00/openapi.json`) declares
16 response-level Link objects, of the `operationRef` + `parameters` form:

```console
$ jq '[.paths[][]? | objects | .responses? // {} | .[]? | objects
>   | select(.links) | .links[]] | length' .local/corpus/gambitcomm.local-mimic/openapi.json
16
$ jq -c '[.paths[][]? | objects | select(.responses) | .responses | to_entries[]
>   | select(.value.links) | {code:.key, links:.value.links}] | .[0]' \
>   .local/corpus/gambitcomm.local-mimic/openapi.json
{"code":"200","links":{"address":{"operationRef":"#/mimic/agent/{agentNum}/get/start","parameters":{"agentNum":"$request.body#/agentNum"}}}}
```

In its committed golden the string `link` occurs five times, in three files, and
every occurrence is the same word inside a docstring copied from the specification:

```console
$ grep -rl 'link' tests/fixtures/gambitcomm.local-mimic/expected/ | sort
tests/fixtures/gambitcomm.local-mimic/expected/reference.md
tests/fixtures/gambitcomm.local-mimic/expected/src/fern/valuespace/client.py
tests/fixtures/gambitcomm.local-mimic/expected/src/fern/valuespace/raw_client.py
$ grep -rho '[A-Za-z]*link[A-Za-z]*' tests/fixtures/gambitcomm.local-mimic/expected/ | sort | uniq -c
      5 linkUp
```

— from *"the commands below will send ifIndex.2 with a value of 5 in the linkUp trap
PDU."* Nothing in the golden derives from any of the 16 Link objects.

**`apideck.com-crm`, `CORPUS.md` row 10**
(`https://api.apis.guru/v2/specs/apideck.com/crm/9.3.0/openapi.json`) is the larger
witness — 24 Link objects, of the `operationId` + `parameters` form, carried on six
`components.responses` entries — and it is also a trap, because its golden emits
`src/fern/types/links.py` and `src/fern/types/social_link.py`. Those two files come
from schemas *named* `Links` and `SocialLink`, not from Link objects:

```console
$ jq -r '.components.schemas | keys[] | select(test("(?i)link"))' .local/corpus/apideck.com-crm/openapi.json
Links
SocialLink
$ jq -r '.components.schemas.Links.description' .local/corpus/apideck.com-crm/openapi.json
Links to navigate to previous or next pages through the API
```

`tests/fixtures/apideck.com-crm/expected/src/fern/types/links.py` opens on that
schema's own description, not on anything a Link object could supply:

```python
class Links(UniversalBaseModel):
    """
    Links to navigate to previous or next pages through the API
    """

    current: typing.Optional[str] = pydantic.Field(default=None)
```

The three link *names* that cannot come from anywhere else in that document settle
it — each is declared exactly once, as a key of a `links` map, and each reaches zero
bytes of the golden:

```console
$ for s in parentById pipelineById primarycontact; do
>   printf '%-16s source=%s golden=%s\n' "$s" \
>     "$(grep -o -F "$s" .local/corpus/apideck.com-crm/openapi.json | wc -l)" \
>     "$(grep -r -o -F "$s" tests/fixtures/apideck.com-crm/expected/ | wc -l)"
> done
parentById       source=1 golden=0
pipelineById     source=1 golden=0
primarycontact   source=1 golden=0
```

**This finishes none of the four link rows.** It establishes that Fern discards the
Link *container*, and a field cannot survive a container that is discarded — but
neither document declares `description`, `requestBody` or `server` on a Link, and
neither declares `components.links` at all, so on its own this reading is silence
about a shape that was never present. All four rows are therefore probed below, and
this container reading is corroboration, not their evidence.

#### `link-description`, `link-requestBody`, `link-server`, `components-links` — discards

**Route 2 — one probe carrying all four shapes.** Two response-level links on a
`201`: one inline, carrying `description`, `requestBody` and a `server` of its own,
and one that is a `$ref` to a `components.links` entry carrying the same three
fields under different, greppable values. In full:

```yaml
openapi: 3.0.3
info:
  title: link fields probe
  version: 1.0.0
servers:
  - url: https://api.example.com
paths:
  /things:
    post:
      operationId: createThing
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Thing"
      responses:
        "201":
          description: created
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Thing"
          links:
            GetThingByIdInline:
              operationId: getThing
              description: Look the created Thing up by its identifier.
              parameters:
                thingId: $response.body#/id
              requestBody: $response.body#/id
              server:
                url: https://inline-link.example.com
                description: InlineLinkServer
            GetThingByIdRef:
              $ref: "#/components/links/GetThingById"
  /things/{thingId}:
    get:
      operationId: getThing
      parameters:
        - name: thingId
          in: path
          required: true
          schema:
            type: string
      responses:
        "200":
          description: ok
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Thing"
components:
  links:
    GetThingById:
      operationId: getThing
      description: Component level link description.
      parameters:
        thingId: $response.body#/id
      requestBody: $response.body#/id
      server:
        url: https://component-link.example.com
        description: ComponentLinkServer
  schemas:
    Thing:
      type: object
      properties:
        id:
          type: string
      required:
        - id
```

`fern check` **exit 0**, `fern generate` **exit 0**; neither said anything about a
Link. The generated tree contains no occurrence of the string `link` in any case,
anywhere — not one of the two link names, not either server URL or description, not
either link description:

```console
$ grep -ril 'link' preview/fern-python-sdk/ | wc -l
0
$ for s in inline-link.example.com component-link.example.com InlineLinkServer \
>          ComponentLinkServer GetThingByIdInline GetThingByIdRef GetThingById \
>          'Look the created Thing up' 'Component level link description'; do
>   printf '%-34s %s\n' "$s" "$(grep -r -o -F "$s" preview/fern-python-sdk/ | wc -l)"
> done
inline-link.example.com            0
component-link.example.com         0
InlineLinkServer                   0
ComponentLinkServer                0
GetThingByIdInline                 0
GetThingByIdRef                    0
GetThingById                       0
Look the created Thing up          0
Component level link description   0
```

The emitted `src/fern/raw_client.py` is the two operations the paths declare and
nothing else — `create_thing` returns the `201` body with no trace of either link:

```python
    def create_thing(self, *, id: str, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[Thing]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Thing]
            created
        """
        _response = self._client_wrapper.httpx_client.request(
            "things",
            method="POST",
            json={
                "id": id,
            },
            request_options=request_options,
            omit=OMIT,
        )
```

`environment.py` keeps the root server alone, so neither Link `server` reached the
environment enum either — the same one-member shape the
[servers and XML](#round-4--servers-and-xml) family measured:

```python
class FernApiEnvironment(enum.Enum):
    DEFAULT = "https://api.example.com"
```

and `reference.md` documents exactly `client.create_thing(...)` and
`client.get_thing(...)`, with no follow-up relationship of any kind.

That is one probe settling four rows, and each of the four is settled by its own
marker rather than by the shared silence: `link-description` by
`Look the created Thing up` and `Component level link description`,
`link-requestBody` by both links carrying `requestBody: $response.body#/id` while
the emitted `get_thing` takes only `thing_id`, `link-server` by
`inline-link.example.com` / `component-link.example.com` reaching neither
`environment.py` nor any call site, and `components-links` by the `$ref` form
resolving to a component that emits nothing — `GetThingById` occurs zero times.

`link-server` carries a **+ supply** qualifier and `link-requestBody` and
`components-links` carry one too, and in all three cases the shortfall is about
*candidate documents*, not about Fern: the screens' own counts leave 1 eligible of
3, 2 of 3 and 2 of 4 respectively, each short of the primary-plus-two-backups bar.
The discard is measured; the shortfall is separate and would not save the row even
if it were made up.

#### `encoding-object` — implements `contentType`, discards `headers`

**Route 1. `free5gc-pdu-session`, `CORPUS.md` row 73**
(`https://raw.githubusercontent.com/free5gc/openapi/8d0ee35bc671dd9995240c0ff73d4c75075a204a/Nsmf_PDUSession/api/openapi.yaml`).
Its source declares 99 Encoding objects, 99 of them with a `contentType` and 58 with
per-part `headers` (census above). Five operations carry one on a request body, and
exactly one of the five declares `multipart/related` as its *only* request media
type:

```console
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import yaml
> d = yaml.safe_load(open('.local/corpus/free5gc-pdu-session/openapi.yaml'))
> for p, item in d['paths'].items():
>     for m, op in item.items():
>         c = ((op or {}).get('requestBody') or {}).get('content') or {}
>         if any(isinstance(v, dict) and v.get('encoding') for v in c.values()):
>             print(f'{op["operationId"]:18} {list(c)}')
> PY
PostSmContexts     ['multipart/related']
UpdateSmContext    ['application/json', 'multipart/related']
ReleaseSmContext   ['application/json', 'multipart/related']
PostPduSessions    ['application/json', 'multipart/related']
UpdatePduSession   ['application/json', 'multipart/related']
```

For the other four Fern picks `application/json` and the multipart branch — encoding
and all — never runs; each of their emitted call sites carries a plain `json={…}`
and no `files=` at all. `PostSmContexts` is the one that exercises the Encoding
objects, and its source block is:

```yaml
          multipart/related:
            encoding:
              jsonData:
                contentType: application/json
                style: form
              binaryDataN1SmMessage:
                contentType: application/vnd.3gpp.5gnas
                headers:
                  Content-Id:
                    explode: false
                    schema:
                      type: string
                    style: simple
                style: form
```

`tests/fixtures/free5gc-pdu-session/expected/src/fern/sm_contexts_collection/raw_client.py`
emits both `contentType` values, verbatim, into the request:

```python
        _response = self._client_wrapper.httpx_client.request(
            "sm-contexts",
            method="POST",
            data={},
            files={
                **(
                    {"jsonData": (None, json.dumps(jsonable_encoder(json_data)), "application/json")}
                    if json_data is not OMIT
                    else {}
                ),
                **(
                    {
                        "binaryDataN1SmMessage": core.with_content_type(
                            file=binary_data_n1sm_message, default_content_type="application/vnd.3gpp.5gnas"
                        )
                    }
                    if binary_data_n1sm_message is not None
                    else {}
                ),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
```

`application/vnd.3gpp.5gnas` is what makes this unambiguous: it is a media type no
default could produce, and in the source it occurs 49 times and *only* under
`encoding.<part>.contentType`:

```console
$ grep -c 'vnd.3gpp.5gnas' .local/corpus/free5gc-pdu-session/openapi.yaml
49
$ grep -B4 'vnd.3gpp.5gnas' .local/corpus/free5gc-pdu-session/openapi.yaml \
>   | grep -c 'contentType: application/vnd.3gpp.5gnas'
49
```

`free5gc-namf-communication` (row 76) is the independent second witness — a
different repository, a different 3GPP service, 23 Encoding objects — and its golden
emits the same construct for all three binary parts of its one multipart-only
operation:

```console
$ grep -rn 'default_content_type=' tests/fixtures/free5gc-namf-communication/expected/src/ \
>   | sed 's/.*default_content_type=//' | sort | uniq -c
      2 "application/vnd.3gpp.5gnas"
      4 "application/vnd.3gpp.ngap"
```

**The `encoding` mentions elsewhere in these two goldens are Fern's static runtime,
not derived output.** Only two files in either tree mention the string, and both are
byte-identical across the entire corpus — including fixtures whose source declares
no Encoding object at all:

```console
$ grep -rl 'encoding' tests/fixtures/free5gc-pdu-session/expected/ | sort
tests/fixtures/free5gc-pdu-session/expected/src/fern/core/force_multipart.py
tests/fixtures/free5gc-pdu-session/expected/src/fern/core/http_client.py
$ md5sum tests/fixtures/*/expected/src/fern/core/force_multipart.py | awk '{print $1}' | sort | uniq -c
    104 b961c5766288e1da18883699e5227918
$ md5sum tests/fixtures/*/expected/src/fern/core/http_client.py | awk '{print $1}' | sort | uniq -c
    104 9f664ce11351b3f5597849f62b929542
$ diff tests/fixtures/free5gc-pdu-session/expected/src/fern/core/force_multipart.py \
>      tests/fixtures/apideck.com-crm/expected/src/fern/core/force_multipart.py && echo identical
identical
$ diff tests/fixtures/free5gc-pdu-session/expected/src/fern/core/http_client.py \
>      tests/fixtures/apideck.com-crm/expected/src/fern/core/http_client.py && echo identical
identical
```

`apideck.com-crm` declares no Encoding object anywhere (it does not appear in the
census above), so those two files carry the string for every golden regardless of
its source. One hash each across 104 trees: they are Fern's runtime, shipped
unconditionally.

**What Fern does *not* take from the Encoding object is `headers`.** The 58
`Content-Id` per-part headers in the source reach nothing:

```console
$ grep -c 'Content-Id' .local/corpus/free5gc-pdu-session/openapi.yaml
58
$ grep -ric 'content-id' tests/fixtures/free5gc-pdu-session/expected/ | awk -F: '{s+=$2} END{print s+0}'
0
```

**A probe confirms `contentType` independently, and on both part shapes.** The
golden alone leaves one ambiguity: `jsonData`'s declared `application/json` is also
what a JSON part would default to, so only the binary part's exotic media type
carries the finding. A probe operation using media types no default could invent
closes it — and reproduces the `headers` discard on a document that declares one
header and nothing else:

```yaml
  /multipart-encoding:
    post:
      operationId: multipartEncoding
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                meta:
                  $ref: "#/components/schemas/Thing"
                attachment:
                  type: string
                  format: binary
              required:
                - attachment
            encoding:
              meta:
                contentType: application/vnd.probe+json
                explode: true
                allowReserved: true
              attachment:
                contentType: application/vnd.probe-binary
                headers:
                  X-Probe-Header:
                    schema:
                      type: string
```

`fern generate` **exit 0**; `fern check` **exit 1**, caused by the `explode: true`
this same part carries — that field is the `encoding-explode-or-allowReserved` row
below and is isolated there, and it changes nothing about what was emitted. Both
declared media types land verbatim, the JSON part's as the third element of the
httpx file tuple and the binary part's as `with_content_type`'s default:

```python
        _response = self._client_wrapper.httpx_client.request(
            "multipart-encoding",
            method="POST",
            data={},
            files={
                **(
                    {"meta": (None, json.dumps(jsonable_encoder(meta)), "application/vnd.probe+json")}
                    if meta is not OMIT
                    else {}
                ),
                "attachment": core.with_content_type(
                    file=attachment, default_content_type="application/vnd.probe-binary"
                ),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
```

```console
$ for s in 'application/vnd.probe+json' 'application/vnd.probe-binary' 'X-Probe-Header'; do
>   printf '%-28s %s\n' "$s" "$(grep -r -o -F "$s" preview/fern-python-sdk/ | wc -l)"
> done
application/vnd.probe+json   2
application/vnd.probe-binary 2
X-Probe-Header               0
```

Two each — the sync and async client — for both `contentType` values, and zero for
the per-part header, on a document where nothing else could have supplied any of the
three.

**No `REGISTRABLE` entry is raised for this row, and the reason is not the semantic
bar — it is that the shape is already registered.** `CORPUS.md` rows 73 and 76 are
exactly this shape (row 73's `shapes` column reads *"multipart `encoding` properties
combining `contentType` and per-part `headers`"*), both are registered in
`crates/crozier-e2e/tests/e2e.rs`, and both byte-match. A third fixture for a shape two goldens already
pin would add coverage of nothing.

#### `encoding-explode-or-allowReserved` — refuses one configuration, ignores six

**Route 2 — three probes.** Zero documents in the corpus declare either field, so
there is nothing to read; the row is answered by measuring seven configurations of
the two fields against controls that differ only in the field under test.

*Probe 1 — `application/x-www-form-urlencoded`, control vs. modified.* Two
operations over the same referenced schema; the second adds an `encoding` block and
changes nothing else:

```yaml
  /form-control:
    post:
      operationId: formControl
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              $ref: "#/components/schemas/FormBody"
      responses:
        "200": { description: ok, content: { application/json: { schema: { $ref: "#/components/schemas/Thing" } } } }
  /form-modified:
    post:
      operationId: formModified
      requestBody:
        required: true
        content:
          application/x-www-form-urlencoded:
            schema:
              $ref: "#/components/schemas/FormBody"
            encoding:
              tags:
                style: form
                explode: false
              filter:
                style: deepObject
                explode: true
              redirectUri:
                allowReserved: true
      responses:
        "200": { description: ok, content: { application/json: { schema: { $ref: "#/components/schemas/Thing" } } } }
```

(`FormBody` is `{tags: array<string> (required), filter: map<string,string>,
redirectUri: string}`.) The two emitted methods are byte-identical apart from the
URL path — `form_modified` is:

```python
        _response = self._client_wrapper.httpx_client.request(
            "form-modified",
            method="POST",
            data={
                "tags": tags,
                "filter": filter,
                "redirectUri": redirect_uri,
            },
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
        )
```

`explode: false` on `tags` still sends the array under one `data` key; `explode:
true` + `style: deepObject` on `filter` still sends the map under one; and
`allowReserved: true` on `redirectUri` changes nothing. Neither field's name occurs
anywhere in the generated tree. This document also carries the `/multipart-encoding`
operation quoted above, so its `fern check` **exits 1** — on that operation alone,
for its `explode` — and `fern generate` **exits 0**; neither said anything about
`formControl` or `formModified`.

*Probe 2 — `multipart/form-data` on a list part, one control and three variants.*
Four operations over one `MpBody` (`metaList: array<Thing>`, `attachment: binary`
required), differing only in the `encoding.metaList` block: absent, `explode: true`,
`explode: false`, `allowReserved: true`. `fern check` **exit 0**, `fern generate`
**exit 0**, and all four emit the same method body:

```console
$ uv run --no-project --quiet python3 - <<'PY'
> import re
> src = open('preview/fern-python-sdk/src/fern/raw_client.py').read()
> def body(n):
>     m = re.search(r'\n    def %s\(.*?(?=\n    def |\nclass )' % n, src, re.S)
>     return m.group(0).replace(n, 'OP').replace(n.replace('_', '-'), 'OP-PATH').strip('\n')
> base = body('mp_control')
> for n in ('mp_explode_true', 'mp_explode_false', 'mp_allow_reserved'):
>     print(f'{n:20} {"IDENTICAL" if body(n) == base else "DIFFERS"}')
> PY
mp_explode_true      IDENTICAL
mp_explode_false     IDENTICAL
mp_allow_reserved    IDENTICAL
```

```python
        _response = self._client_wrapper.httpx_client.request(
            "mp-control",
            method="POST",
            data={
                "metaList": json.dumps(jsonable_encoder(meta_list)) if meta_list is not OMIT else OMIT,
            },
            files={
                "attachment": attachment,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
```

*Probe 3 — the one place either field changes an outcome.* Two operations over an
`MpBody` whose `meta` part is an **object** rather than a list, differing only in
`encoding.meta.explode: true`. `fern check` **exit 1**:

```console
$ fern check
Warnings for generators.yml:
	Using "api.path" is deprecated. Please use "api.specs[].openapi" or "api.specs[].asyncapi" instead.
[sdk] 1 error
    [error]
        path: __package__.yml -> service -> endpoints -> mpObjectExplode
        issue: meta is exploded and must be a list. Did you mean list<optional<Thing>>?

Found 1 error and 0 warnings in 0.001 seconds.
```

The control operation is not named; the error is caused by that one field. But it
is a validation-only consumption, and it does not stop generation:
`fern generate` prints the same `[error]` and still **exits 0**, and the code it
writes for `mp_object_explode` is byte-identical to `mp_object_control` — `meta` is
still `typing.Optional[Thing]`, not a list, and nothing is repeated:

```python
        _response = self._client_wrapper.httpx_client.request(
            "mp-object-explode",
            method="POST",
            data={
                "meta": json.dumps(jsonable_encoder(meta)) if meta is not OMIT else OMIT,
            },
            files={
                "attachment": attachment,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
```

**The two fields do not behave alike, so the row records both.** `explode: true` on
a non-list *multipart* part is **refused**: `fern check` exits 1 and names that one
operation, and a reader deciding whether a document is usable needs that — Fern
rejects it outright rather than quietly dropping a modifier. The other six
configurations are **ignored** at generate time: `explode` true or false on a list
part, `allowReserved` on either, and — note the asymmetry —
`explode: true` on a form-urlencoded *map* part, which is an object and is *not*
refused. Only the multipart form of the check reaches it.

So `explode` is read far enough to be *validated* and never far enough to be
*emitted*, and `allowReserved` is not even validated. Neither half is worth a
fixture, for different reasons: a document `fern check` rejects cannot become a
corpus row at all, and the ignored six would pin an unconditional default. The exit-1/exit-0 split is
also a fresh instance of the
[`fern check` / `fern generate` disagreement](#fern-check-passing-does-not-mean-the-generator-will),
in the direction the existing note does not cover: check fails, generate succeeds.

#### Nothing registrable, and what that leaves

No row in this family produces a `REGISTRABLE` entry. The four link rows are
discards; `encoding-explode-or-allowReserved` refuses in one configuration and
ignores in six, neither of which a fixture can pin; and the one shape Fern does
implement — `encoding.<part>.contentType` — is already pinned by two committed,
byte-matching goldens, so proposing a third would be work with no coverage behind
it.

The family also narrows the [servers and XML](#round-4--servers-and-xml) reading
rather than merely repeating it. That family concluded Fern's importer *"keeps one
server URL for the whole client and one wire format for every body."* The Encoding
result shows the second half of that is not a blanket rule: Fern does carry a
declared per-part media type into the request when the body is multipart-only. What
it drops is everything that is not a media type or a part's own shape — the Link
graph entirely, the per-part `headers`, and the `explode`/`allowReserved` modifiers,
one of which it rejects at check time rather than dropping quietly. The dividing
line is whether the document is describing *a body Fern will send* or *a
relationship between operations*; only the former has a slot.

### Round 4 — schema shapes

Seven rows, and they do not behave alike. Every verdict below is read off an
artifact Fern actually emitted on this host or off a committed golden; no verdict
rests on a minimal probe alone. **Three are
[implements](#how-to-read-a-verdict)** — Fern reads the shape and emits output
derived from it — which is the first time in this file that more than one row in a
family has reached that verdict. Two of the three are **`REGISTRABLE`** and carry
candidate sets below; the third is already pinned by a committed, byte-matching
golden. Two rows are **discards**, one is **coincidence** in the form the corpus
actually declares, and the seventh discards in a way that takes the whole
enclosing object with it.

Round 3's expectation that this family was the likeliest place for a real gap was
right. The eleven document-metadata rows measured before it produced exactly one
**implements** between them — `encoding.<part>.contentType`, already pinned by two
goldens — while this one family produced three, two of them registrable.

#### Which rows the corpus can answer — censused first

Route 1 needs the shape present in a golden's own source, quantified, before its
absence from the golden means anything. Censused across all 91 fetched `link-ok`
sources and all 31 vendored fixture specs, the corpus declares string `const`s
densely, nullable-via-`type`-array densely, **and neither of the two `const` types
these rows are about, nor a single multi-type array with two non-null members**:

```console
$ tools/corpus/fetch-corpus.sh          # all 91 link-ok rows, into .local/corpus/
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import glob, os, yaml, collections
> def walk(n):
>     yield n
>     if isinstance(n, dict):
>         for v in n.values(): yield from walk(v)
>     elif isinstance(n, list):
>         for v in n: yield from walk(v)
> tot, docs = collections.Counter(), collections.Counter()
> files = sorted(glob.glob('.local/corpus/*/openapi.*')) + sorted(glob.glob('tests/fixtures/*/openapi.*'))
> for f in files:
>     seen = set()
>     for n in walk(yaml.safe_load(open(f))):
>         if not isinstance(n, dict): continue
>         c = n.get('const')
>         k = ('const-boolean' if isinstance(c, bool) else
>              'const-integer' if isinstance(c, int) else
>              'const-string' if isinstance(c, str) else None)
>         if k: tot[k] += 1; seen.add(k)
>         t = n.get('type')
>         if isinstance(t, list):
>             k = ('type-array-multi-nonnull' if len([x for x in t if x != 'null']) >= 2
>                  else 'type-array-nullable')
>             tot[k] += 1; seen.add(k)
>     for k in seen: docs[k] += 1
> print('documents censused:', len(files))
> for k in ('const-string', 'const-boolean', 'const-integer',
>           'type-array-nullable', 'type-array-multi-nonnull'):
>     print(f'  {k}: {tot[k]} occurrences in {docs[k]} documents')
> PY
documents censused: 122
  const-string: 147 occurrences in 3 documents
  const-boolean: 0 occurrences in 0 documents
  const-integer: 0 occurrences in 0 documents
  type-array-nullable: 498 occurrences in 3 documents
  type-array-multi-nonnull: 0 occurrences in 0 documents
```

That walk visits *every* dict node in the document, including examples and vendor
extensions, so each zero is a strict upper bound rather than a sample. It also
settles the `frankfurter` question directly: `CORPUS.md` row 66 is registered for
"15 nullable-via-`type`-array schemas", and — before this round registered
`openepcis-dpp-ready` as row 93 — every one of the corpus's 498 `type`
arrays had exactly one non-null member.

The same census, run over the four schema-position boolean subschemas JSON Schema
allows, finds only one of them declared anywhere:

```console
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import glob, os, yaml, collections
> SUB = ('items', 'additionalProperties', 'not', 'contains',
>        'unevaluatedProperties', 'propertyNames', 'if', 'then', 'else')
> LIST = ('allOf', 'anyOf', 'oneOf', 'prefixItems')
> tot, docs = collections.Counter(), collections.Counter()
> def schema(n, seen):
>     if not isinstance(n, dict) or id(n) in seen: return
>     seen.add(id(n))
>     props = n.get('properties')
>     for k, v in (props.items() if isinstance(props, dict) else ()):
>         if v is True: tot['property schema: true'] += 1
>         else: schema(v, seen)
>     for k in SUB:
>         if n.get(k) is True: tot[f'{k}: true'] += 1
>         else: schema(n.get(k), seen)
>     for k in LIST:
>         for v in (n.get(k) or []) if isinstance(n.get(k), list) else (): schema(v, seen)
> def roots(doc):
>     yield from ((doc.get('components') or {}).get('schemas') or {}).values()
>     def rec(x):
>         if isinstance(x, dict):
>             if isinstance(x.get('schema'), dict): yield x['schema']
>             for v in x.values(): yield from rec(v)
>         elif isinstance(x, list):
>             for v in x: yield from rec(v)
>     for k in ('paths', 'webhooks', 'components'): yield from rec(doc.get(k) or {})
> files = sorted(glob.glob('.local/corpus/*/openapi.*')) + sorted(glob.glob('tests/fixtures/*/openapi.*'))
> for f in files:
>     before, seen = dict(tot), set()
>     for r in roots(yaml.safe_load(open(f))): schema(r, seen)
>     for k in tot:
>         if tot[k] != before.get(k, 0): docs[k] += 1
> print('documents censused:', len(files))
> for k in sorted(tot): print(f'  {k}: {tot[k]} occurrences in {docs[k]} documents')
> PY
documents censused: 122
  additionalProperties: true: 217 occurrences in 30 documents
```

That walk follows only schema-valued keywords, which matters: a path-based walk
reports five `property schema: true` hits in `atlassian.com-jira` and `letta`, and
every one is a trap — the `True` sits at `…/properties/<name>/readOnly` or
`…/properties/<name>/nullable`, a *keyword* of a property's schema, not a property
whose schema **is** `true`. `additionalProperties: true` is the only boolean
subschema any of the 122 documents declares.

So the route split for this family is: `boolean-schema-true` (in the one form the
corpus declares), `nesting-depth-ge-15` and `normalization-collision` are Route 1,
settled by committed goldens. `const-boolean`, `const-integer`,
`type-array-multi-nonnull` and `cycle-via-additionalProperties` are Route 2 — but a
probe alone is a hypothesis about a two-property document, so **each of those four
was additionally carried on real candidate specifications**, fetched at a pinned
commit, licence-verified at source and generated on this host, with the verdict read
off the real document's emitted artifact. Where a probe and a real candidate could
disagree, the real candidate is the measurement; none of the four disagreed. `boolean-schema-true` needs both routes: the corpus declares only
`additionalProperties: true`, so `items: true` and the property position were
probed — and the property position was then re-measured on one of the row's own
real-world candidates, because the probe result was large enough to deserve a real
document behind it.

Every probe below was run through the workspace scaffold
`tools/fern-goldens/generate-fern-fixture.sh` built at the time — Fern CLI `5.67.1`, generator
`fernapi/fern-python-sdk:5.20.0` under `pydantic_config.enum_type: python_enums`,
`CI=true`/`GITHUB_ACTIONS=true`, `fern check` then
`fern generate --group python-sdk --local --preview --output <ws>/preview --force`.
The only diagnostic any of them produced is the scaffold's own doubled
`::warning:: Using "api.path" is deprecated` line, which every corpus generation
also emits; where a probe is described as saying nothing about its shape, that
warning is what it said instead.

#### `const-boolean` and `const-integer` — discards

**The baseline, Route 1. `tamoss`, `CORPUS.md` row 69**
(`https://raw.githubusercontent.com/livewyer-ops/tamoss/ccbef170204082f3ae3842c2ffee476f5008e1fb/src/openapi-contract.yaml`).
Its source declares **eight** `const` schemas and every one of the eight is
string-valued, each on a `type: string` property:

```console
$ grep -c '^ *const:' .local/corpus/tamoss/openapi.yaml
8
$ grep -B1 '^ *const:' .local/corpus/tamoss/openapi.yaml | grep -c 'type: string'
8
$ grep '^ *const:' .local/corpus/tamoss/openapi.yaml
                  const: flows/created
                  const: flows/updated
                  const: flows/deleted
                  const: flows/segments_added
                  const: flows/segments_deleted
                  const: sources/created
                  const: sources/updated
                  const: sources/deleted
```

A string `const` **does** reach Fern's output, as a single-member `StrEnum`.
`tests/fixtures/tamoss/expected/src/fern/types/post_flows_created_payload_event_type.py`
is, in full:

```python
import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PostFlowsCreatedPayloadEventType(enum.StrEnum):
    FLOWS_CREATED = "flows/created"

    def visit(self, flows_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostFlowsCreatedPayloadEventType.FLOWS_CREATED:
            return flows_created()
```

That is what makes these two rows sharp rather than routine: a boolean or an
integer cannot be a `StrEnum` member, so Fern has to be doing something else.

**Two probes first, each carrying a string `const` as its own control**, so the
comparison against the `tamoss` baseline is inside one generation rather than across
two. They isolate the shape; the three real specifications below are what the
verdict rests on. The boolean probe, in full:

```yaml
openapi: 3.1.0
info:
  title: Const Boolean Probe
  version: 1.0.0
paths:
  /event:
    get:
      operationId: getEvent
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: object
                required: [event_type, is_final]
                properties:
                  event_type:
                    type: string
                    const: flows/created
                  is_final:
                    type: boolean
                    const: true
```

`fern check` **exit 0**, `fern generate` **exit 0**; neither said anything about a
`const`. `preview/fern-python-sdk/src/fern/types/get_event_response.py`:

```python
class GetEventResponse(UniversalBaseModel):
    event_type: GetEventResponseEventType
    is_final: bool
```

and `get_event_response_event_type.py` reproduces the `tamoss` shape exactly:

```python
class GetEventResponseEventType(enum.StrEnum):
    FLOWS_CREATED = "flows/created"

    def visit(self, flows_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetEventResponseEventType.FLOWS_CREATED:
            return flows_created()
```

The string `const` becomes a type; **`const: true` becomes a plain `bool`** — no
`typing.Literal[True]`, no default, no validator, no separate module. The integer
probe is that document again but for its `info.title`, with `is_final` replaced by
`schema_version: {type: integer, const: 3}`; `fern check` **exit 0**,
`fern generate` **exit 0**, same silence, and the same collapse:

```python
class GetEventResponse(UniversalBaseModel):
    event_type: GetEventResponseEventType
    schema_version: int
```

**The probes are the isolating control, not the finding.** Neither row's verdict is
left resting on a two-property document: three of the round-3 candidate
specifications were fetched at a pinned commit, licence-verified at source, and
carried through the same scaffold on this host. All three pass `fern check` **exit
0** and `fern generate` **exit 0**, and all three emit the bare type.

`omersiar/ript` (MIT,
`https://raw.githubusercontent.com/omersiar/ript/2766ac2460130b3c5cc365254760e807e65bf82a/openapi.yaml`,
8 paths / 8 operations) settles both rows in a single class, and carries its own
control. `ListTopicsUnavailableResponse.allOf[1]` declares five properties — three
integer `const`s, one boolean `const`, and one integer with a *different* constraint:

```json
"count":    {"type": "integer", "const": 0},
"total":    {"type": "integer", "const": 0},
"page":     {"type": "integer", "const": 1},
"limit":    {"type": "integer", "minimum": 1},
"has_more": {"type": "boolean", "const": false}
```

`list_topics_unavailable_response.py` emits all five identically — the three
`const`s, the `minimum`, and the boolean `const` are indistinguishable from a bare
`type`:

```python
class ListTopicsUnavailableResponse(ErrorResponse):
    topics: typing.List[typing.Any]
    count: int
    total: int
    page: int
    limit: int
    has_more: bool
```

`wink-wink-wink555/MarkiNote` (MIT,
`https://raw.githubusercontent.com/wink-wink-wink555/MarkiNote/71c239b7436dd2d071c98eeaada1b0b9b53cabb6/packages/api-client/openapi.json`,
24 paths / 29 operations) declares 13 boolean `const`s and one integer `const`, and
shows the loss is wider than the `const` keyword alone. `CreatedFileResponse.success`
is `{"const": true, "default": true, "type": "boolean"}` — a flag the document says
is always present and always `true`:

```python
class CreatedFileResponse(UniversalBaseModel):
    file_name: str
    path: str
    size: int
    success: typing.Optional[bool] = None
    version: str
```

Both the `const` **and** the `default` beside it reach zero bytes, and the field
comes out `typing.Optional[bool] = None`: the generated client will construct
`CreatedFileResponse(success=False)` without complaint. Its `ApiRootResponse.contract`,
`{"const": 1, "type": "integer"}`, likewise emits `contract: int`.

`tltv-org/protocol` (MIT,
`https://raw.githubusercontent.com/tltv-org/protocol/21fa80202825801b0ce152d367825987f1400f94/schemas/openapi.yaml`,
6 paths / 6 operations) is the third witness: `ChannelMetadata.v`,
`{type: integer, const: 1}`, emits `v: int`.

Both rows are **discards**, and the verdict rests on the three real specifications
rather than on the probes; the probes contribute only the string-`const` control
inside a single generation. Neither row is registrable: a fixture would pin `bool`
and `int`, the same bytes a schema with no `const` at all produces — and, in
`MarkiNote`'s case, it would pin an *optional* field the document declares required
and constant.

#### `type-array-multi-nonnull` — implements

**Route 2.** The census above shows no corpus document declares the shape, and the
`typing.Union[...]` occurrences already in the goldens do not settle it either:
those arise from `oneOf`/`anyOf`, which is a different keyword taking a different
code path. The probe therefore carries an `anyOf` control in the same document, plus
two further type arrays whose members differ, so that "the union is derived from the
declared list" is measured rather than assumed:

```yaml
openapi: 3.1.0
info:
  title: Multi-type Array Probe
  version: 1.0.0
paths:
  /value:
    get:
      operationId: getValue
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: object
                required: [multi_type, via_any_of, multi_type_bool_num, multi_type_three]
                properties:
                  multi_type:
                    type: [string, integer]
                  via_any_of:
                    anyOf:
                      - type: string
                      - type: integer
                  multi_type_bool_num:
                    type: [boolean, number]
                  multi_type_three:
                    type: [string, integer, boolean]
```

`fern check` **exit 0**, `fern generate` **exit 0**. Four named modules come out,
one per property, and the three type arrays each produce a union whose members are
exactly their declared non-null types, in the declared order:

```python
# get_value_response_multi_type.py
GetValueResponseMultiType = typing.Union[str, int]

# get_value_response_via_any_of.py          <- the anyOf control
GetValueResponseViaAnyOf = typing.Union[str, int]

# get_value_response_multi_type_bool_num.py
GetValueResponseMultiTypeBoolNum = typing.Union[bool, float]

# get_value_response_multi_type_three.py
GetValueResponseMultiTypeThree = typing.Union[str, int, bool]
```

`[boolean, number]` → `Union[bool, float]` and `[string, integer, boolean]` →
`Union[str, int, bool]` are what rule out a coincidence: no unconditional default
tracks the member list.

**Confirmed on the real candidates, at their use sites.** All three specifications
in the candidate set below were carried through the same scaffold on this host
(`fern check` **exit 0**, `fern generate` **exit 0**), and in each the union is a
*used* type, not an orphan alias. `openepcis/openepcis-dpp-ready` declares
`SingleValuedDataElement.value` as `type: [string, number, boolean]`:

```python
# single_valued_data_element.py
    value: typing.Optional[SingleValuedDataElementValue] = pydantic.Field(default=None)
# single_valued_data_element_value.py
SingleValuedDataElementValue = typing.Union[str, float, bool]
```

`nicholas-ruest/wildfire-robotics` is the sharpest of the three, because its array
has five members including `"null"` — `ReadModel.summary` is a map whose values are
`type: [string, number, integer, boolean, null]` — and every one of the five is
represented, the four non-null ones in the union and `"null"` as the `Optional`
wrapper around it:

```python
# read_model.py
    summary: typing.Dict[str, typing.Optional[ReadModelSummaryValue]]
# read_model_summary_value.py
ReadModelSummaryValue = typing.Union[str, float, int, bool]
```

`agentic-commerce-protocol` is the third: `IntentTrace.metadata`'s
`type: [string, number, boolean]` emits
`IntentTraceMetadataValue = typing.Union[str, float, bool]`.

The row is **implements**, and **`REGISTRABLE`** — see the candidate set below.

#### `cycle-via-additionalProperties` — implements

**Route 2.** No committed golden could answer this one, and the reason is precise:
335 golden files call `update_forward_refs`, so recursion *through `properties` and
`items`* is densely pinned — but **not one golden file in the corpus emitted a
forward-referenced map**, which is the artifact a cycle through
`additionalProperties` produces. Measured on the 105 `expected/` trees that stood
before this round registered one:

```console
$ ls -d tests/fixtures/*/expected | wc -l
105
$ grep -rl 'update_forward_refs' tests/fixtures/*/expected/ | wc -l
335
$ grep -rl 'typing\.Dict\[str, "' tests/fixtures/*/expected/ | wc -l
0
```

That last zero is the gap, and registering `eozilla` is what closed it — re-taken
over the finished tree it now reads **2**, both files under
`tests/fixtures/eozilla/`, and nowhere else
([audit](#round-4--audit-of-the-eighteen)).

The probe is a map of self, the shape a `Field` whose child fields are keyed by
name:

```yaml
openapi: 3.1.0
info:
  title: Map-of-self Cycle Probe
  version: 1.0.0
paths:
  /field:
    get:
      operationId: getField
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Field'
components:
  schemas:
    Field:
      type: object
      required: [name]
      properties:
        name:
          type: string
        fields:
          type: object
          additionalProperties:
            $ref: '#/components/schemas/Field'
```

`fern check` **exit 0**, `fern generate` **exit 0**.
`preview/fern-python-sdk/src/fern/types/field.py` is, in full:

```python
from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Field(UniversalBaseModel):
    name: str
    fields: typing.Optional[typing.Dict[str, "Field"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Field)
```

Three separate bytes derive from the cycle and from nothing else: the
`from __future__ import annotations` header, the quoted `"Field"` inside the map,
and the trailing `update_forward_refs(Field)`.

**Confirmed on the real candidates.** All three specifications in the candidate set
below were carried through the same scaffold on this host (`fern check` **exit 0**,
`fern generate` **exit 0**), and each emits the same three artifacts on its own
cycle. `eo-tools/eozilla`'s `Schema.properties` is a map of `Schema`:

```console
$ grep -n 'from __future__\|properties:\|update_forward_refs' \
>   preview/fern-python-sdk/src/fern/types/schema.py
3:from __future__ import annotations
9:from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
69:    properties: typing.Optional[typing.Dict[str, "Schema"]] = None
112:update_forward_refs(
```

`sam0delkin/intellij-psa` emits
`options: typing.Optional[typing.Dict[str, "PsiElementModelChild"]] = None` for its
two-hop cycle, and `gonecentrix/gcx-access-control-management` emits
`properties: typing.Optional[typing.Dict[str, "Schema"]] = None`.

The row is **implements**, and **`REGISTRABLE`**.

#### `boolean-schema-true` — coincidence, except in the property position

**Route 1 for the one form the corpus declares.** `additionalProperties: true` on a
schema with no `properties` of its own emits a free-form map — and so does a bare
`type: object` that says nothing about additional properties at all. Two committed
goldens make the comparison directly.

`etsi.local-mec010-2_apppkgmgmt`, `CORPUS.md` row 46, declares
`KeyValuePairs` as `{additionalProperties: true, description: …, type: object}`, and
`tests/fixtures/etsi.local-mec010-2_apppkgmgmt/expected/src/fern/types/key_value_pairs.py`
is, in full:

```python
import typing

KeyValuePairs = typing.Dict[str, typing.Any]
"""
'This data type represents a list of key-value pairs. The order of the pairs in the list is not significant. In JSON, a set of key-value pairs is represented as an object. It shall comply with the provisions defined in clause 4 of IETF RFC 8259'
"""
```

`anchore.io`, `CORPUS.md` row 3, declares `Annotations` as
`{description: …, type: object}` — **no `additionalProperties` key at all** — and
`tests/fixtures/anchore.io/expected/src/fern/types/annotations.py` is, in full:

```python
import typing

Annotations = typing.Dict[str, typing.Any]
"""
Simple key/value pairs where the value may be optional
"""
```

Same type, from a source that never declared the keyword. The with-`properties`
form is the same story: `tamoss`'s `ErrorPayload` carries
`additionalProperties: true` beside five properties and emits no map field at all,
only `extra="allow"` — and `tamoss`'s own `HttpRequest`, which declares no
`additionalProperties`, emits the identical `extra="allow"` block, because that is
the generator's `pydantic_config.extra_fields` default and every model in every
golden carries it.

**Route 2 for `items: true`**, which none of the 122 documents declares. One probe
carries it and `additionalProperties: true` each beside a bare-container control:

```yaml
                properties:
                  name:
                    type: string
                  list_of_anything:
                    type: array
                    items: true
                  control_list:
                    type: array
                  free_map:
                    type: object
                    additionalProperties: true
                  control_map:
                    type: object
```

`fern check` **exit 0**, `fern generate` **exit 0**, and the boolean subschema and
its control are indistinguishable in the output:

```python
class GetThingResponse(UniversalBaseModel):
    name: str
    list_of_anything: typing.List[typing.Any]
    control_list: typing.List[typing.Any]
    free_map: typing.Dict[str, typing.Any]
    control_map: typing.Dict[str, typing.Any]
```

That is a [coincidence](#how-to-read-a-verdict) in the exact sense this file
defines: Fern's output equals the standard's meaning, produced by an unconditional
default rather than by reading the keyword. A fixture would pin the default.

**The property position is different, and it is not a coincidence.** The module is
still written, but there is no model inside it: Fern emits the enclosing object as a
bare `typing.Any` alias carrying only its description, and every property it
declared — the boolean-schema one and its ordinary siblings alike — is gone with the
class that would have held them. That was measured on a real specification rather
than inferred from the probe, because this row's own candidates declare the form.

`rocketmq-sre-phase02.openapi.json`
(`https://raw.githubusercontent.com/mxsm/rocketmq-rust/91dceb7e7be6e1321aa954fdf44739143377f297/rocketmq-sre/openapi/rocketmq-sre-phase02.openapi.json`)
was carried through the same scaffold on this host: `fern check` **exit 0**,
`fern generate` **exit 0**, `Found 0 errors and 2 warnings`, both warnings the
`api.path` deprecation. It emits **286** type modules from **253** component
schemas, and exactly **four** of those modules hold a `typing.Any` alias instead of
a class:

```console
$ ls preview/fern-python-sdk/src/fern/types/*.py | wc -l
286
$ grep -h '= typing.Any$' preview/fern-python-sdk/src/fern/types/*.py
ActionItem = typing.Any
PostmortemRevision = typing.Any
IncidentOperationResultTimelineEvent = typing.Any
WhatIfSimulation = typing.Any
```

The correlation is exact, not approximate. Of the 253 component schemas, exactly
**four** declare a property whose schema is literally `true` **directly on the
schema**, five such properties between them — `WhatIfSimulation.input`,
`WhatIfSimulation.projected_utilization`, `PostmortemRevision.timeline`,
`ActionItem.execution_journal` and
`IncidentOperationResult__TimelineEvent.details` — and those four schemas are the
four aliases above, name for name. No other schema in the document collapses, and
none of these four survives.

`WhatIfSimulation` declares sixteen properties, two of them `true`.
`what_if_simulation.py` is, in full:

```python
import typing

WhatIfSimulation = typing.Any
"""
Read-only what-if result. It never carries an executable action.
"""
```

Fourteen ordinary property schemas — `algorithm_version`, `cluster_id`, `status`,
`created_at` and ten more — reach zero bytes because of two siblings, and nothing in
either exit code or in the logs says so. What survives is only what was declared
*elsewhere*: the six `WhatIfSimulation__*` components
(`ClusterId`, `EvidenceId`, `SimulationId`, `SimulationKind`, `SimulationStatus`,
`TenantId`) still emit their own modules, because they are components in their own right, not inline
subschemas of the collapsed object — nothing references them from `WhatIfSimulation`
any more.

The loss reaches the client surface, and the same method shows the contrast. The
request body of `run_what_if_simulation` declares no boolean-schema property and is
emitted as fully typed keyword arguments; its response is the collapsed schema:

```python
# raw_client.py:3136
        current_utilization: typing.Optional[float] = OMIT,
        evidence_ids: typing.Optional[typing.Sequence[WhatIfSimulationRequestEvidenceId]] = OMIT,
        instance_delta: typing.Optional[int] = OMIT,
        queue_delta: typing.Optional[int] = OMIT,
        target_version: typing.Optional[str] = OMIT,
        traffic_increase_percent: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WhatIfSimulation]:
```

`HttpResponse[WhatIfSimulation]` is `HttpResponse[typing.Any]`.

**A probe isolates the rule**, because the real document cannot separate position
from `required`. Two operations, one document:

```yaml
paths:
  /top-optional:
    get:
      operationId: getTopOptional
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: object
                required: [name]
                properties:
                  name:
                    type: string
                  anything: true
  /nested-required:
    get:
      operationId: getNestedRequired
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: object
                required: [nested]
                properties:
                  nested:
                    type: object
                    required: [inner_name, inner_anything]
                    properties:
                      inner_name:
                        type: string
                      inner_anything: true
```

`fern check` **exit 0**, `fern generate` **exit 0**. The generated tree holds one
type module, not two, and `name` — a sibling that declared nothing unusual — is gone
with the model that would have held it:

```console
$ ls preview/fern-python-sdk/src/fern/types/
__init__.py
get_nested_required_response.py
$ grep -n 'def get' preview/fern-python-sdk/src/fern/raw_client.py
20:    def get_top_optional(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[typing.Any]:
58:    def get_nested_required(
101:    async def get_top_optional(
141:    async def get_nested_required(
```

```python
# get_nested_required_response.py — the only type module emitted
class GetNestedRequiredResponse(UniversalBaseModel):
    nested: typing.Any
```

The rule is position, not `required`: `anything` was **optional** and still took the
whole top-level response model with it, while the nested object — whose boolean
property *was* required — collapsed to `typing.Any` and left its parent standing. An
earlier single-operation probe in which the boolean property sat on the top-level
response schema produced no `types/` package at all and a bare
`HttpResponse[typing.Any]`, which is the same rule with nothing above it to survive.

Probe and real candidate agree here, which is worth stating because they need not
have: the probe's collapse could have been an artefact of a two-property document.
`rocketmq-sre-phase02` is a 253-schema specification and it collapses in exactly the
same way, on schemas of sixteen properties. Where a probe and a real candidate
disagree, the real candidate is the measurement and the probe is the hypothesis.

One position escapes it. `rocketmq-sre-phase02`'s sixth and last declaration sits
in a discriminated `oneOf` branch (`EvidenceSnapshot__EvidenceContent.oneOf[0]
.properties.value`), and there the branch model survives with the property typed
`typing.Any` rather than the model collapsing:

```python
class EvidenceSnapshotEvidenceContent_Inline(UniversalBaseModel):
    value: typing.Any
    storage: typing.Literal["inline"] = "inline"
```

The row's verdict is therefore split, and it is not registrable either way: the
`additionalProperties`/`items` forms would pin an unconditional default, and the
property form makes the golden emit strictly less than the document declares —
`WhatIfSimulation` is what a fixture from this row's own candidate pool would pin.
Its four verified candidates are also **not four independent witnesses**: three are
files from the single repository `mxsm/rocketmq-rust` at one pinned commit
(`91dceb7e7be6e1321aa954fdf44739143377f297`), leaving `secunet-AG/hwaas` as the only
other. Both repositories declare Apache-2.0 at source, which is worth stating because
the round-3 screen rendered `mxsm/rocketmq-rust` as `APACHE-2.0` under one gap and
`None` under another:

```console
$ gh api repos/mxsm/rocketmq-rust --jq '.license.spdx_id'
Apache-2.0
$ gh api repos/secunet-AG/hwaas --jq '.license.spdx_id'
Apache-2.0
```

Across the four candidate files the three forms are declared 44, 32 and 2 times —
and the property form, the destructive one, is the one crozier's whole 122-document
corpus never declares:

```console
$ R=https://raw.githubusercontent.com/mxsm/rocketmq-rust/91dceb7e7be6e1321aa954fdf44739143377f297/rocketmq-sre/openapi
$ for n in 02 03 05; do curl -sSO "$R/rocketmq-sre-phase$n.openapi.json"; done
$ curl -sSo hwaas-contextapi.json \
>   https://raw.githubusercontent.com/secunet-AG/hwaas/dcf11f0ee1836559c511d5e18e8c9b4d6aa38984/expected-oas/contextapi.openapi.json
$ uv run --no-project --quiet python3 - <<'PY'
> import glob, json, collections
> SUB, LIST = ('items', 'additionalProperties'), ('allOf', 'anyOf', 'oneOf')
> for f in sorted(glob.glob('*.json')):
>     tot, seen = collections.Counter(), set()
>     def schema(n):
>         if not isinstance(n, dict) or id(n) in seen: return
>         seen.add(id(n))
>         for v in (n.get('properties') or {}).values():
>             if v is True: tot['property'] += 1
>             else: schema(v)
>         for k in SUB:
>             if n.get(k) is True: tot[k] += 1
>             else: schema(n.get(k))
>         for k in LIST:
>             for v in n.get(k) or []: schema(v)
>     for v in (json.load(open(f)).get('components') or {}).get('schemas', {}).values(): schema(v)
>     print(f, dict(tot))
> PY
hwaas-contextapi.json {'additionalProperties': 31, 'property': 6, 'items': 2}
rocketmq-sre-phase02.openapi.json {'additionalProperties': 3, 'property': 6}
rocketmq-sre-phase03.openapi.json {'additionalProperties': 3, 'property': 10}
rocketmq-sre-phase05.openapi.json {'additionalProperties': 7, 'property': 10}
```

#### `nesting-depth-ge-15` — implements

**Route 1. `openbanking.org.uk-account-info-openapi`, `CORPUS.md` row 58**
(`https://api.apis.guru/v2/specs/openbanking.org.uk/account-info-openapi/3.1.7/openapi.json`),
registered in `crates/crozier-e2e/tests/e2e.rs` with `unmatched: &[]`. Its source reaches inline depth
**19**, with **91** inline schema nodes at depth ≥ 15:

```console
$ uv run --no-project --quiet --with pyyaml python3 - <<'PY'
> import json
> d = json.load(open('.local/corpus/openbanking.org.uk-account-info-openapi/openapi.json'))
> best, deep = (0, []), 0
> def rec(n, depth, path):
>     global best, deep
>     if depth >= 15: deep += 1
>     if depth > best[0]: best = (depth, path)
>     if not isinstance(n, dict): return
>     for pn, pv in (n.get('properties') or {}).items():
>         if isinstance(pv, dict): rec(pv, depth + 1, path + [f'properties/{pn}'])
>     for k in ('items', 'additionalProperties'):
>         if isinstance(n.get(k), dict): rec(n[k], depth + 1, path + [k])
>     for k in ('allOf', 'anyOf', 'oneOf'):
>         for i, v in enumerate(n.get(k) or []):
>             if isinstance(v, dict): rec(v, depth + 1, path + [f'{k}/{i}'])
> for s, v in d['components']['schemas'].items():
>     if isinstance(v, dict): rec(v, 1, [s])
> print('max inline depth:', best[0])
> print('inline schema nodes at depth >= 15:', deep)
> print(' -> '.join(best[1]))
> PY
max inline depth: 19
inline schema nodes at depth >= 15: 91
OBReadProduct2 -> properties/Data -> properties/Product -> items -> properties/OtherProductType -> properties/Overdraft -> properties/OverdraftTierBandSet -> items -> properties/OverdraftTierBand -> items -> properties/OverdraftFeesCharges -> items -> properties/OverdraftFeeChargeDetail -> items -> properties/OverdraftFeeChargeCap -> items -> properties/OtherFeeType -> items -> properties/Code
```

Fern names the deepest of them by concatenating every segment of that chain. The
golden's longest module is 230 characters of filename, and it is a fully populated
model, not a fallback:

```console
$ ls tests/fixtures/openbanking.org.uk-account-info-openapi/expected/src/fern/types \
>   | awk '{print length($0), $0}' | sort -rn | head -1
230 ob_read_product2data_product_item_other_product_type_overdraft_overdraft_tier_band_set_item_overdraft_tier_band_item_overdraft_fees_charges_item_overdraft_fee_charge_detail_item_overdraft_fee_charge_cap_item_other_fee_type_item.py
```

```python
class ObReadProduct2DataProductItemOtherProductTypeOverdraftOverdraftTierBandSetItemOverdraftTierBandItemOverdraftFeesChargesItemOverdraftFeeChargeDetailItemOverdraftFeeChargeCapItemOtherFeeTypeItem(
    UniversalBaseModel
):
    """
    Other fee type code which is not available in the standard code set
    """

    code: typing_extensions.Annotated[
        typing.Optional[ObCodeMnemonic], FieldMetadata(alias="Code"), pydantic.Field(alias="Code")
    ] = None
    description: typing_extensions.Annotated[
        Description3, FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ]
    name: typing_extensions.Annotated[Name4, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
```

No truncation, no `typing.Any`, no depth limit: the row is **implements**. It
proposes no fixture and no `REGISTRABLE` entry, because the behaviour is already
pinned — `CORPUS.md` row 58 is registered and byte-matching, and crozier reproduces
that 230-character module name byte-for-byte today.

#### `normalization-collision` — discards

**Route 1, same document.** `openbanking.org.uk-account-info-openapi` declares two
pairs of component schemas whose names differ only in an underscore, and each pair
normalizes to one Python name. The two members of a pair are not the same type:

```console
$ jq -r '.components.schemas | to_entries[]
>   | select(.key|test("^OB_?Rate1_[01]$"))
>   | "\(.key)\t\(.value.type)\t\(.value.description)"' \
>   .local/corpus/openbanking.org.uk-account-info-openapi/openapi.json
OBRate1_0	number	Rate charged for Statement Fee (where it is charged in terms of a rate rather than an amount)
OBRate1_1	number	field representing a percentage (e.g. 0.05 represents 5% and 0.9525 represents 95.25%). Note the number of decimal places may vary.
OB_Rate1_0	string	Rate charged for overdraft fee/charge (where it is charged in terms of a rate rather than an amount)
OB_Rate1_1	string	Rate charged for Fee/Charge (where it is charged in terms of a rate rather than an amount)
```

Four schemas in; **two** modules out, and the survivor of each pair is the `string`
one:

```console
$ ls tests/fixtures/openbanking.org.uk-account-info-openapi/expected/src/fern/types \
>   | grep -i 'rate1'
ob_rate10.py
ob_rate11.py
```

```python
# ob_rate10.py, in full
ObRate10 = str
"""
Rate charged for overdraft fee/charge (where it is charged in terms of a rate rather than an amount)
"""
```

The loss is not confined to the discarded declaration. `OBStatement2` `$ref`s
`OBRate1_0`, the `number`, at `properties/StatementFee/items/properties/Rate` — and
the golden types that field with the `str` that replaced it:

```python
# ob_statement2statement_fee_item.py
    rate: typing_extensions.Annotated[
        typing.Optional[ObRate10], FieldMetadata(alias="Rate"), pydantic.Field(alias="Rate")
    ] = None
```

A second, independent witness shows the collapse is not specific to that document.
`amazonaws.com-cloudformation`, `CORPUS.md` row 51, also registered with
`unmatched: &[]`, declares `RoleArn` and `RoleARN` — different constraints, both
referenced, one of them eleven times:

```console
$ jq -r '.components.schemas | to_entries[]
>   | select(.key|test("^RoleAr?n$";"i"))
>   | "\(.key)\ttype=\(.value.type)\tminLength=\(.value.minLength)"' \
>   .local/corpus/amazonaws.com-cloudformation/openapi.json
RoleArn	type=string	minLength=1
RoleARN	type=string	minLength=20
$ ls tests/fixtures/amazonaws.com-cloudformation/expected/src/fern/types | grep '^role'
role_arn.py
```

```python
# role_arn.py, in full
RoleArn = str
```

`fern check` and `fern generate` both pass on these documents — the corpus goldens
exist — and neither says anything about a collision. Fern accepts the second
declaration, emits nothing derived from it, and silently retypes every reference to
it: **discards**. It is not registrable for the ordinary reason plus a sharper one —
a fixture would pin the *loss*, and both documents that exhibit it are already
registered and byte-matching, so crozier already reproduces the loss exactly.

#### `REGISTRABLE` — two candidate sets

Neither is registered here; `justfile`, `crates/crozier-e2e/tests/e2e.rs` and `tests/fixtures/CORPUS.md`
belong to the registering node. Every candidate below was carried end to end on this
host under the pins above: `fern check` **exit 0**, `fern generate` **exit 0**, and
the shape's artifact present in the generated tree. That is a stronger bar than the
round-3 screens applied, and it is the bar that matters, because
[`tests/fixtures/AGENTS.md`](../tests/fixtures/AGENTS.md) records that Fern's own
gate is what kills most raw public specs.

Licences were re-verified at each source repository rather than copied from the
round-3 candidate lists:

```console
$ for r in eo-tools/eozilla sam0delkin/intellij-psa \
>          gonecentrix/gcx-access-control-management \
>          openepcis/openepcis-dpp-ready nicholas-ruest/wildfire-robotics \
>          agentic-commerce-protocol/agentic-commerce-protocol; do
>   printf '%-45s %s\n' "$r" "$(gh api repos/$r --jq '.license.spdx_id')"
> done
eo-tools/eozilla                              Apache-2.0
sam0delkin/intellij-psa                       MIT
gonecentrix/gcx-access-control-management     MIT
openepcis/openepcis-dpp-ready                 Apache-2.0
nicholas-ruest/wildfire-robotics              MIT
agentic-commerce-protocol/agentic-commerce-protocol Apache-2.0
```

**`cycle-via-additionalProperties`** — Fern emits `from __future__ import
annotations`, a forward-referenced `typing.Dict[str, "<Schema>"]`, and a trailing
`update_forward_refs(...)`. Three witnesses, three different projects:

| role | pinned URL | licence | cyclic `additionalProperties` edges | emitted |
|---|---|---|---:|---|
| primary | `https://raw.githubusercontent.com/eo-tools/eozilla/70187a1bba9fe5a77001a623322f23bb30ea49c7/tools/openapi.yaml` | Apache-2.0 | 3 | `properties: typing.Optional[typing.Dict[str, "Schema"]] = None` |
| backup | `https://raw.githubusercontent.com/sam0delkin/intellij-psa/079c0377d4e33dab1b18a97a539c30580595f4b7/doc/schema.yaml` | MIT | 1 | `options: typing.Optional[typing.Dict[str, "PsiElementModelChild"]] = None` |
| backup | `https://raw.githubusercontent.com/gonecentrix/gcx-access-control-management/e472a0819f1423fae10f9ac8ee0c01139c79f0ea/admin-interface/src/main/resources/openapi/openapi.json` | MIT | 3 | `properties: typing.Optional[typing.Dict[str, "Schema"]] = None` |

`eo-tools/eozilla` is the primary rather than round 3's `sam0delkin/intellij-psa`
because its three cycles are *direct* — `Schema.properties.<k> → Schema` — where the
`intellij-psa` cycle is two hops
(`PsiElementModel -[additionalProperties]→ PsiElementModelChild → PsiElementModel`),
and because it carries nine operations to `intellij-psa`'s six. `intellij-psa` is a
sound backup, but the round-3 lead's shape claim needed the indirect edge to hold at
all, which a direct self-reference check does not find.

**`type-array-multi-nonnull`** — Fern emits a `typing.Union[...]` whose members are
the declared non-null types. Three witnesses:

| role | pinned URL | licence | multi-non-null `type` arrays | emitted |
|---|---|---|---:|---|
| primary | `https://raw.githubusercontent.com/openepcis/openepcis-dpp-ready/5c1f308d350cfcc9abb80aa6c70262c87141f201/extensions/common/interop/api/en18222-dpp-api.openapi.yaml` | Apache-2.0 | 2 | `SingleValuedDataElementValue = typing.Union[str, float, bool]` |
| backup | `https://raw.githubusercontent.com/nicholas-ruest/wildfire-robotics/29077c9f6536fb649673b93a185ea1cbc5c35a01/contracts/openapi/wildfire-api-v1.yaml` | MIT | 1 | `ReadModelSummaryValue = typing.Union[str, float, int, bool]` |
| backup | `https://raw.githubusercontent.com/agentic-commerce-protocol/agentic-commerce-protocol/32b1cad685b566fdab43e0c73f2773fd578c8478/spec/2025-12-12/openapi/openapi.agentic_checkout.yaml` | Apache-2.0 | 1 | `IntentTraceMetadataValue = typing.Union[str, float, bool]` |

Two of round 3's leads for this gap are disqualified, and neither is a licence
problem — both are schema libraries with no `paths`, so Fern generates a complete,
valid, **empty** SDK from them and they can never be fixtures:

```console
$ uv run --no-project --quiet --with pyyaml python3 -c '
> import sys, yaml
> for f in sys.argv[1:]:
>     d = yaml.safe_load(open(f))
>     print(f, "paths=", len(d.get("paths") or {}),
>              "schemas=", len((d.get("components") or {}).get("schemas") or {}))' \
>   allez/condarc_openapi.json opensearch/security._common.yaml
allez/condarc_openapi.json paths= 0 schemas= 23
opensearch/security._common.yaml paths= 0 schemas= 52
```

`nteract/allez` was round 3's **primary** for this gap on a count of 14 occurrences;
the occurrences are real and the BSD-3-Clause licence checks out, but a zero-path
document is the failure mode this file already records under
[28 candidates generated a complete, valid, *empty* SDK](#28-candidates-generated-a-complete-valid-empty-sdk).
The `agentic-commerce-protocol` entry is likewise **one** witness and not four: the
repository holds six dated copies of the same specification
(`spec/2025-09-29`, `2025-12-12`, `2026-01-16`, `2026-01-30`, `2026-04-17`,
`unreleased`), and the round-3 list named four of them separately.

#### What this family changes about the round's headline

Round 3's result was that four gaps of fifty-nine cleared the registration bar, and
Round 4's first eleven rows added one already-pinned `implements` to that: server
metadata, XML bodies and Link objects are shapes Fern's importer flattens, and the
one Encoding field it reads is registered twice over already. This family is the
counterweight. Fern's **type system** is real — multi-type arrays become unions,
map-of-self becomes a forward-referenced map, and eighteen levels of inline nesting
become eighteen named models with no fallback anywhere in the chain. What it drops
is the *annotation beside* the type: a `const` next to a `type`, a boolean subschema
in place of one, the second of two names that normalize alike. The dividing line in
[servers and XML](#round-4--servers-and-xml) was whether a document is describing a
body Fern will send; here it is whether the document is describing a **shape** or a
**constraint on** a shape. Shapes survive. Constraints beside them do not.

### Round 4 — what the round registered

The measurement phase reported exactly two rows as **`REGISTRABLE`**:
`cycle-via-additionalProperties` and `type-array-multi-nonnull`. Both are now
corpus fixtures, and no other row is — the remaining sixteen are discards,
coincidences, refusals, or `implements` already pinned by a registered golden.
Round 4 therefore registers **two** rows where round 3 registered four, and where
[servers and XML](#round-4--servers-and-xml) and
[links and encoding](#round-4--links-and-encoding) between them registered none.

`cycle-via-additionalProperties` is `CORPUS.md` row 92, `eozilla`
(`eo-tools/eozilla@70187a1b`, `tools/openapi.yaml`);
`type-array-multi-nonnull` is row 93, `openepcis-dpp-ready`
(`openepcis/openepcis-dpp-ready@5c1f308d`,
`extensions/common/interop/api/en18222-dpp-api.openapi.yaml`). Each candidate
set's primary carried, so no backup was needed. Both licences were re-verified at
the source repository at the pinned ref rather than inherited from the round-3
screens: each repository's `LICENSE` opens `Apache License / Version 2.0, January
2004`, and `eozilla`'s document repeats it in `info.license` as
`Apache 2.0 license`. Both raw documents pass `fern check` at exit 0 with none of
the three documented killers present — zero inline (non-`$ref`) request bodies,
zero `format: date` fields whose example carries a time, zero unnamed integer
enums — and both generated at `fernapi/fern-python-sdk:5.20.0` at exit 0.

Both goldens carry the artifact their row predicted.
`eozilla`'s `types/schema.py` emits
`properties: typing.Optional[typing.Dict[str, "Schema"]] = None` under
`from __future__ import annotations` with a trailing `update_forward_refs(`;
`openepcis-dpp-ready` emits
`SingleValuedDataElementValue = typing.Union[str, float, bool]` in a module of its
own. Both rows are registered with `unmatched: &[]` — no exclusion — and their
byte-match is proven by `just test-corpus-match`, whose
`eozilla_matches_fern_output` and `openepcis_dpp_ready_matches_fern_output` lines
pass over all 105 and 90 expected files respectively.

Reproducing them cost eleven generator repairs and no golden edit. Two of the
eleven are worth recording here because they are Fern *behaviours* this file had
not measured, and both were probed directly rather than inferred: a union member
declared `format: binary` renders as the `string` it is declared as
(`oneOf: [{type: string, format: binary}, {type: integer}]` generates
`typing.Union[str, int]`, not `bytes`), and equal union members fold together
where the **last** of them stood (`oneOf: [string, integer, string/uri]` generates
`typing.Union[int, str]`). The third probe measured a member declaring nothing but
`nullable: true` as `typing.Optional[typing.Any]`.

### Round 4 — audit of the eighteen

A fifth pass, reading the four measurement subsections above as a whole rather
than row by row on their own branches. It changed no `expected/` tree, deleted no
`.crozier-fern-golden.json` marker, and touched neither `justfile`, `crates/crozier-e2e/tests/e2e.rs`
nor `tests/fixtures/CORPUS.md`. Every figure below was re-measured in this
checkout on 2026-08-22, against fetched specifications and committed goldens
rather than against the prose.

**All eighteen clear the three mechanical bars.** None still reads `unmeasured`;
every verdict is drawn from the vocabulary
[`How to read a verdict`](#how-to-read-a-verdict) defines (`implements`,
`discards`, `ignores`, `refuses`, `coincidence`, joined where relevant with
`+ supply`); and each row's table cell links to the `## Round 4` subsection that
carries its evidence.

| row | verdict | route | evidence re-taken here |
|---|---|---|---|
| `boolean-schema-true` | coincidence / discards | 1 + 2 | `etsi…apppkgmgmt` (row 46) declares `additionalProperties: true`, `anchore.io` (row 3) declares no such key, and both goldens emit `typing.Dict[str, typing.Any]`. `rocketmq-sre-phase02` **re-generated**: 253 schemas, 286 modules, exactly 4 `typing.Any` aliases **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `components-links` | discards + supply | 2 | link probe **re-run**: `GetThingById` emits 0 bytes |
| `const-boolean` | discards | 2 | census re-run: 0 boolean `const`s in 124 documents **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `const-integer` | discards | 2 | census re-run: 0 integer `const`s in 124 documents **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `cycle-via-additionalProperties` | implements | 2 | registered row 92; `eozilla_matches_fern_output` passes |
| `encoding-explode-or-allowReserved` | refuses / ignores | 2 | probe 3 **re-run**: `fern check` exit 1, `fern generate` exit 0, error text verbatim |
| `encoding-object` | implements / discards | 1 | `free5gc-pdu-session` (row 73) declares 99 `contentType`, 58 `headers`; golden emits the first, none of the second |
| `link-description` | discards | 2 | link probe **re-run**: both descriptions emit 0 bytes Contract A measurement: **Committed Fern measurement:** [`link-description`](openapi-surface/probe-expected/link-description/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `link-requestBody` | discards + supply | 2 | link probe **re-run**: `get_thing` takes only `thing_id` Contract A measurement: **Committed Fern measurement:** [`link-requestBody`](openapi-surface/probe-expected/link-requestBody/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `link-server` | discards + supply | 2 | link probe **re-run**: neither host reaches `environment.py` Contract A measurement: **Committed Fern measurement:** [`link-server`](openapi-surface/probe-expected/link-server/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `nesting-depth-ge-15` | implements | 1 | `openbanking…account-info` (row 58) reaches depth 19, 91 nodes ≥ 15; the 230-character module is present |
| `normalization-collision` | discards | 1 | row 58 declares 4 `OB_?Rate1_[01]` schemas, golden emits 2; row 51 collapses `RoleArn`/`RoleARN` |
| `server-description-multiword` | discards | 1 | `traccar.org` (row 60) declares 6 multi-word descriptions, 0 below root; golden emits one `DEFAULT` **Region row `golden` since the 2026-09-28 walk:** 71 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/document-paths.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `servers-multiple-path-or-operation` | discards | 1 | `apideck.com-file-storage` (row 14) declares 5 operation servers on `upload.apideck.com`; golden routes all through the root |
| `servers-three-levels` | discards | 2 | probe quoted in full, both exits 0, sole host occurrence quoted |
| `type-array-multi-nonnull` | implements | 2 | registered row 93; `openepcis_dpp_ready_matches_fern_output` passes |
| `xml-request` | discards | 2 | probe quoted in full, both exits 0; corpus declares `application/xml` 0 times Contract A measurement: **Committed Fern measurement:** [`xml-request`](openapi-surface/probe-expected/xml-request/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `xml-response` | discards | 2 | as `xml-request`; golden corroboration is `text/xml`, and is named as corroboration Contract A measurement: **Committed Fern measurement:** [`xml-response`](openapi-surface/probe-expected/xml-response/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 5 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |

**Every golden-derived verdict rests on a specification that does declare the
shape, and every declared count re-measures.** This was the failure mode most
worth hunting — a `discards` read off a golden whose own source never declared the
shape under test, which would make Fern's silence meaningless. It does not occur.
Each of the three measurement families ran a structural census *first* and moved
to a probe wherever the corpus was silent, which is the guard that prevents it:
the link census finds 40 Link objects declaring none of the four fields under
test, the encoding census finds `explode`/`allowReserved` declared zero times, and
the schema census finds no boolean or integer `const` and no multi-non-null `type`
array. All three censuses re-run **byte-identically** here at 124 documents. The
one row that could have gone wrong the cheap way — `xml-request`/`xml-response`,
where `amazonaws.com-cloudfront` is dense with XML — explicitly declines to use it,
records that its 256 hits are `text/xml` and not `application/xml`, and rests on a
probe instead.

**Every probe-derived verdict names its probe, both exit codes, and an emitted
call site or a recorded absence.** Three were re-run end to end on this host,
against the same pins (`fern check` then `fern generate --group python-sdk --local
--preview`, CLI `5.67.1`, generator `fernapi/fern-python-sdk:5.20.0`,
`CI=true`/`GITHUB_ACTIONS=true`):

- **The link-fields probe**, chosen because four of the eighteen rest on it alone
  and an all-zeros absence table is exactly what an unrun measurement would look
  like. `fern check` **exit 0**, `fern generate` **exit 0**. All nine markers
  return 0, `grep -ril link` over the generated tree returns 0, and
  `environment.py` and `create_thing` come back byte-identical to the blocks
  quoted above. The four rows stand.
- **The multipart-object `explode` probe**, chosen because it carries the only
  `refuses` verdict in the eighteen. `fern check` **exit 1** and `fern generate`
  **exit 0**, and the diagnostic reproduces verbatim — `meta is exploded and must
  be a list. Did you mean list<optional<Thing>>?` at `__package__.yml -> service ->
  endpoints -> mpObjectExplode` — with `mp_object_explode`'s emitted body identical
  to its control.
- **`rocketmq-sre-phase02`**, the real candidate behind `boolean-schema-true`,
  chosen because this row's draft once claimed models were missing that its own run
  showed present. The corrected row is right in every particular: `fern check` exit
  0 (`Found 0 errors and 2 warnings`), `fern generate` exit 0, 253 component
  schemas, 286 emitted modules, and exactly four `typing.Any` aliases —
  `ActionItem`, `PostmortemRevision`, `IncidentOperationResultTimelineEvent`,
  `WhatIfSimulation` — matching name for name the four schemas that declare a
  property whose schema is literally `true`. `WhatIfSimulation` declares 16
  properties and emits none of them; its six `WhatIfSimulation__*` components
  survive; and the `oneOf`-branch exception reproduces exactly, `value: typing.Any`
  beside `storage: typing.Literal["inline"]`.

**Both registrations hold.** `crates/crozier-e2e/tests/e2e.rs` declares 108 corpora and 108
`unmatched: &[]`, with no non-empty exclusion list anywhere in the file, and
`just test-corpus-match`'s `eozilla_matches_fern_output` and
`openepcis_dpp_ready_matches_fern_output` lines both pass. That recipe sets
`CROZIER_REQUIRE_CORPUS`, so an unfetched spec would have failed the run rather
than skipping it quietly. The two `expected/` trees hold 106 and 91 files, which
is the 105 and 90 compared plus the `.crozier-fern-golden.json` the comparison
walk skips.

**Three corrections, all of them staleness this round created in its own record.**
Each was a present-tense claim that was true when measured and is false in the
finished tree, because a later node in the same round registered the fixture that
falsified it:

- `cycle-via-additionalProperties` read *"not one golden file in the corpus emits a
  forward-referenced map"* over a 105-tree checkout. Re-taken over the 107 trees
  that stand now, `grep -rl 'typing\.Dict\[str, "' tests/fixtures/*/expected/`
  returns **2**, both under `tests/fixtures/eozilla/`. Scoped to the checkout it
  described, and the closure recorded.
- The `type-array-multi-nonnull` table cell read *"of the corpus's 498 `type`
  arrays every one has a single non-null member."* Re-running that census at 124
  documents returns **2 occurrences in 1 document**, `openepcis-dpp-ready` — which
  is the row's own registered primary, and matches the 2 its candidate table
  declares. Scoped, and the registration named. (`crates/crozier-e2e/tests/e2e.rs` already worded this
  correctly as *"before this row"*.)
- The servers-and-XML family's forward-looking note said the six links-and-encoding
  rows *"are still `unmeasured` until one is."* They were measured, in this same
  round; a pointer now says so.

Counts that moved without changing a finding are left as the transcripts they are:
the environment census (71 of 105 → **73 of 107**, still exactly one member each,
still only `DEFAULT` and `PRODUCTION`), the `base_url` tally (four forms, none
naming a sub-root host, counts risen), the `force_multipart.py`/`http_client.py`
hashes (104 → **106** trees, still one hash each), the description word-count split
(18/4 → **20/4**, still no exception either way), and `additionalProperties: true`
(217/30 → **219/32**, still the only boolean subschema any document declares).
Every one of these strengthens the claim it supports rather than weakening it.

## Round 5 — the seven witness-supply probes

Seven rows of
[`openapi-surface-coverage.md`](openapi-surface-coverage.md#witness-supply-probes)'s
probe backlog were shapes whose *world-wide* witness search returned
`none-found`: `$dynamicAnchor`, `$dynamicRef`, `$vocabulary`, and the four IANA
HTTP authentication schemes `concealed`, `gnap`, `privatetoken` and `vapid`. No
document anywhere declares one, so no corpus row can ever pin them and nothing
had measured what Fern does with them either. Round 5 measures all seven, on
2026-09-05, under the pins this file already declares — Fern CLI `5.67.1`,
generator `fernapi/fern-python-sdk:5.20.0`, `CI=true`/`GITHUB_ACTIONS=true` —
against a workspace scaffolded exactly as `tools/fern-goldens/generate-fern-fixture.sh`
builds one, with the workspace itself under `mktemp -d` so Fern's `.fern/`
provenance carries no `originGitCommit`.

**The probe documents are committed**, under
[`openapi-surface/probes/`](openapi-surface/probes/), one file per measurement,
so every run below can be repeated rather than taken on trust. None is a corpus
fixture, none is proposed as one, and none sits under `tests/fixtures/` — the
corpus takes real-world specifications only
([`../tests/fixtures/AGENTS.md`](../tests/fixtures/AGENTS.md)).

**Every one of the seven is `discards`.** Fern accepts each shape, emits nothing
derived from it, and — for the shape itself — reports nothing. Where a document
declaring one of the four schemes *alone* is refused, the refusal is downstream
of the discard rather than a verdict on the scheme, and the paired document is
what says so; that is the same pair of measurements
[the four dropped schemes](#the-importer-drops-four-security-schemes-outright)
already records for `apiKey-query`, `apiKey-cookie`, `mutualTLS` and
`http-digest`, and these four join them.

**Each row stays convertible.** A `discards` verdict measured on a probe settles
what Fern does; it does not close the row against a real-world witness. Each
subsection below names what a registrable witness would have to be, and the day
one is found the row leaves `limitations` for `golden` under
[the classification precedence](openapi-surface-coverage.md#the-category-rules) —
the probe is the settlement available while the world supplies nothing, not a
replacement for a golden.

**Round 5 also ran crozier.** Every probe Fern generated cleanly was then
generated by crozier from the *same* document and compared file by file under the
gate's own normalization — comments stripped from both sides, SDK-identity
headers normalized, `__init__.py` import order canonicalized with `ruff` isort,
`.fern/metadata.json`'s `generatorConfig` dropped, exactly as `crates/crozier-e2e/tests/e2e.rs`
compares a corpus golden. That comparison is corroborating evidence beside each
verdict. It moves no row's category — a probe produces no parity evidence the
coverage index counts, and every row Round 5 settles is `limitations` on its
verdict, never `golden` — and where it diverged the repair went into `src/`,
never into this file. One divergence was found and repaired; it is recorded under
[The one crozier divergence Round 5 found](#the-one-crozier-divergence-round-5-found).

### Round 5 — `$dynamicAnchor` and `$dynamicRef`

**One probe, because the pair is only exercisable together.** `$dynamicRef` is a
reference and `$dynamicAnchor` is what it resolves to; a document declaring
either alone declares a dangling half. So
[`dollar-dynamic-recursion.yml`](openapi-surface/probes/dollar-dynamic-recursion.yml)
declares both, in the 2020-12 extensible-recursion idiom the keywords exist for:

```yaml
    Tree:
      title: Tree
      type: object
      properties:
        value: { type: string }
        children:
          type: array
          items:
            $dynamicRef: "#node"          # the dynamic reference
      required: [value]
      $defs:
        node:
          $dynamicAnchor: node            # the anchor it resolves to
          $ref: "#/components/schemas/Tree"
    StrictTree:
      title: StrictTree
      $dynamicAnchor: node                # redefined, so `#node` means StrictTree here
      $ref: "#/components/schemas/Tree"
      unevaluatedProperties: false
```

`fern check` **exit 0**, `All checks passed`; `fern generate` **exit 0**. Fern
emits a `Tree` model, and the dynamic reference reaches none of it:

```python
class Tree(UniversalBaseModel):
    value: str
    children: typing.Optional[typing.List[typing.Any]] = None
```

`typing.Any` is the no-schema default, not a rendering of `#node`: the control
document
[`dollar-dynamic-recursion-control.yml`](openapi-surface/probes/dollar-dynamic-recursion-control.yml)
is the same document with the dynamic pair replaced by the static
`$ref: "#/components/schemas/Tree"` and the `$defs` dropped, and on it Fern emits

```python
from __future__ import annotations
class Tree(UniversalBaseModel):
    value: str
    children: typing.Optional[typing.List["Tree"]] = None
update_forward_refs(Tree)
```

— three artifacts the dynamic spelling does not produce. So the reference is not
resolved and its target is not modelled: `$defs.node` reaches no module, and
`$dynamicAnchor` reaches nothing either, `StrictTree` collapsing to the alias
`StrictTree = Tree` in both documents alike, with or without the anchor
redefinition that is supposed to change what `#node` means inside it. Verdict for
both rows: **discards**.

*Beside crozier:* crozier generated the probe and the control and **byte-matched
Fern on all 40 files of each** under the gate's normalization, after the repair
recorded below. `src/openapi.rs`'s `Schema` declares no `$dynamicAnchor`,
`$dynamicRef` or `$defs` field, so crozier drops all three the way Fern does.

*What a registrable witness would be:* an OpenAPI 3.1 document a real API
publishes as its own description, declaring `$dynamicRef` and the
`$dynamicAnchor` it resolves to, at a credential-free HTTPS URL ending `.json`,
`.yaml` or `.yml`, pinned to an immutable ref, under a
[redistribution-compatible](corpus-licensing.md) licence, and accepted by
`fern check`. Its golden would pin exactly the
`typing.Any` above; one turning up promotes both rows to `golden`.

### Round 5 — `$vocabulary`

[`dollar-vocabulary.yml`](openapi-surface/probes/dollar-vocabulary.yml) declares a
**custom schema dialect and the vocabulary map under it**, so the measurement is
of that feature rather than of a document that merely happens to be unusual: the
document-level `jsonSchemaDialect` names the dialect, a component schema declares
it with `$vocabulary`, and a second component schema is written against it.

```yaml
jsonSchemaDialect: https://probe.invalid/dialect/probe
...
    ProbeDialect:
      $id: https://probe.invalid/dialect/probe
      $schema: https://json-schema.org/draft/2020-12/schema
      $vocabulary:
        https://json-schema.org/draft/2020-12/vocab/core: true
        https://json-schema.org/draft/2020-12/vocab/applicator: true
        https://json-schema.org/draft/2020-12/vocab/validation: false
        https://probe.invalid/vocab/probe: true
      type: object
    ProbeResult:
      $schema: https://probe.invalid/dialect/probe
      type: object
      properties:
        ok: { type: boolean }
        count: { type: integer, minimum: 1 }
      required: [ok]
```

`fern check` **exit 0**, `All checks passed`; `fern generate` **exit 0**, no
diagnostic. Nothing emitted derives from the vocabulary map. The schema that
carries it becomes the bare-object default, `ProbeDialect = typing.Dict[str,
typing.Any]` — what a `type: object` with no properties emits with no
`$vocabulary` present at all — and the schema written *against* the dialect is
generated as if the dialect said nothing: the map declares the 2020-12 validation
vocabulary `false`, and `ProbeResult.count` is still `typing.Optional[int]`, typed
off `type: integer` exactly as it would be under the default dialect. The strings
`vocabulary` and `dialect` appear nowhere in the emitted SDK except in the module
and class names Fern derives from the schema *key* `ProbeDialect`. The
document-level `jsonSchemaDialect` reaches zero bytes too. Verdict: **discards**.

*Beside crozier:* crozier **byte-matched Fern on all 40 files** of this probe
under the gate's normalization. `src/openapi.rs`'s `Schema` declares no
`$vocabulary` field and the document model no `jsonSchemaDialect`, so crozier
ignores both the way Fern does.

*What a registrable witness would be:* an OpenAPI 3.1 document a real API
publishes as its own description, declaring `$vocabulary` on a Schema Object, at
a pinned credential-free direct spec URL under a redistribution-compatible
licence and accepted by `fern check`. The search found none — `$vocabulary` is a
*meta-schema* keyword, so an API description has no occasion to carry one — and
one turning up promotes this row to `golden`.

### Round 5 — `concealed`, `gnap`, `privatetoken` and `vapid`

Four rows, four IANA HTTP authentication scheme values Fern's importer does not
know: `concealed` (RFC 9729), `gnap` (RFC 9635), `privatetoken` (RFC 9577) and
`vapid` (RFC 8292). **Each is measured on two documents**, because the pair is
what distinguishes a scheme Fern *refuses* from one it silently drops: a document
declaring the scheme alone with every operation secured, and the same scheme
declared beside HTTP `bearer`, which Fern's importer supports. Both are committed
per scheme — `http-<scheme>-alone.yml` and `http-<scheme>-beside-bearer.yml`
under [`openapi-surface/probes/`](openapi-surface/probes/) — and each declares its
scheme in the one place the feature lives:

```yaml
  securitySchemes:
    ProbeScheme:
      type: http
      scheme: concealed        # gnap / privatetoken / vapid in the other three
```

All four schemes behave identically, and identically to the four
[already-measured dropped schemes](#the-importer-drops-four-security-schemes-outright):

| probe | `fern check` | `fern generate` | what Fern did |
|---|:--:|:--:|---|
| [`http-concealed-alone`](openapi-surface/probes/http-concealed-alone.yml) | **1** | **1** | `Service requires auth, but no auth is defined.` |
| [`http-gnap-alone`](openapi-surface/probes/http-gnap-alone.yml) | **1** | **1** | the same diagnostic |
| [`http-privatetoken-alone`](openapi-surface/probes/http-privatetoken-alone.yml) | **1** | **1** | the same diagnostic |
| [`http-vapid-alone`](openapi-surface/probes/http-vapid-alone.yml) | **1** | **1** | the same diagnostic |
| [`http-concealed-beside-bearer`](openapi-surface/probes/http-concealed-beside-bearer.yml) | 0 | 0 | a 39-file SDK generated from the **bearer** scheme — required `token: typing.Union[str, typing.Callable[[], str]]` → `Authorization` — with **zero occurrences of the string `concealed`** anywhere in the tree |
| [`http-gnap-beside-bearer`](openapi-surface/probes/http-gnap-beside-bearer.yml) | 0 | 0 | the same, zero occurrences of `gnap` |
| [`http-privatetoken-beside-bearer`](openapi-surface/probes/http-privatetoken-beside-bearer.yml) | 0 | 0 | the same, zero occurrences of `privatetoken` |
| [`http-vapid-beside-bearer`](openapi-surface/probes/http-vapid-beside-bearer.yml) | 0 | 0 | the same, zero occurrences of `vapid` |

The two answers together say what happened. The sole-scheme refusal is not a
verdict on the scheme: Fern's diagnostic names the *service*, not the scheme, and
it is what the importer having already dropped the scheme leaves behind — a
secured service with an empty scheme map. The paired document confirms it
directly: the scheme is accepted, generation succeeds, and the value leaves no
trace at all. Verdict for all four: **discards**.

*Beside crozier:* crozier generated each of the four paired documents and
**byte-matched Fern on all 39 files** of each under the gate's normalization.
`src/openapi.rs`'s `HttpAuthScheme` collapses every scheme that is not `bearer`
or `basic` into `Other` through its `#[serde(other)]` fallback, and `auth_model`
in `src/ir.rs` selects only `Bearer`/`Basic`, so crozier selects the bearer scheme
from the paired document exactly as Fern does. The four sole-scheme documents are
not compared: Fern emitted no output to compare against.

*What a registrable witness would be, for each of the four:* a document a real
API publishes as its own description, declaring `type: http` with that `scheme`
value **beside** a scheme Fern's importer supports — the sole-scheme form cannot
be registered, because Fern refuses it and a corpus row needs a golden — at a
pinned credential-free direct spec URL under a redistribution-compatible licence.
Its golden would pin precisely where the unsupported scheme is dropped, which is
what `http-dpop` and `http-mutual` are `golden` on today, and one turning up
promotes the row to `golden`.

### The one crozier divergence Round 5 found

The dynamic-recursion probe and its control both diverged from Fern in three
files — `reference.md`, `src/fern/client.py` and `src/fern/raw_client.py` — and
in one way: Fern typed `get_strict_tree` as returning `StrictTree`, and crozier
returned `Tree`, the schema the alias points at.

The cause was a load-time normalization in `src/openapi.rs`,
`normalize_response_alias_refs`, which followed a component schema that is
nothing but a `$ref` when it typed an operation response. Its stated warrant was
`helios-verifiable-api`'s `BlockResponse: {$ref: Block}` generating
`get_block_information` as returning `Block` — which Fern does, but only where
the alias target is the residue of a **remote** `$ref`: helios declares
`Block: {$ref: <execution-apis URL>#/Block}`, and it is that fetched schema the
alias points at.

Probed directly, Fern does not follow a **local** alias in a response. Four
spellings, one operation each, all `fern check` 0 and `fern generate` 0:

| the alias component | Fern's `get_a` returns |
|---|---|
| `AliasOfThing: {$ref: Thing}` | `AliasOfThing` |
| `… , title: AliasOfThing` | `AliasOfThing` |
| `… , description: an alias` | `AliasOfThing` |
| `… , unevaluatedProperties: false` | `AliasOfThing` |

The alias was declared before and after its target and with the target
referenced elsewhere as well, and none of that moved the answer either. So the
pass is confined to alias targets `src/refs.rs` reports as remotely declared, and
is `normalize_fetched_response_alias_refs` now. `crates/crozier-e2e/tests/e2e.rs`'s
`a_pure_ref_component_names_the_response_it_types` drives the real binary over a
local-alias document and holds the response to the alias name;
`src/openapi.rs` holds the load-time model to both halves —
`a_local_ref_alias_keeps_its_name_in_a_response` and
`a_response_alias_of_a_fetched_schema_resolves_to_the_fetched_name`. With the
narrowing in place all seven cleanly-generating probes byte-match Fern, and `just
test-corpus-match` is green over the whole registered corpus, helios included.
**This is a crozier repair, not a Fern limitation**: it changes no row's category
and appears in no region file.

### Round 5 — what the round measured

The seven keys this round adds to the ledger. `eligible` and `verified` are the
witness search's own counts, and they are `0` and `0` for every row by
construction: these are exactly the rows whose world-wide search returned
`none-found`, which is why each is settled by a probe rather than by a corpus row.

| gap | eligible | verified | verdict | what the probe measured |
|---|---:|---:|---|---|
| `dollar-dynamic-anchor` | 0 | 0 | discards | `$dynamicAnchor` reaches no byte: `$defs.node` is emitted as no module, and `StrictTree` collapses to `StrictTree = Tree` with or without the anchor redefinition. Measured with `$dynamicRef` on one probe, because the pair is only exercisable together. Probe [`dollar-dynamic-recursion.yml`](openapi-surface/probes/dollar-dynamic-recursion.yml), `fern check` 0, `fern generate` 0; crozier byte-matches on all 40 files. Measured in [Round 5](#round-5--dynamicanchor-and-dynamicref) Committed Fern measurement: [`probe-expected/dollar-dynamic-anchor/`](openapi-surface/probe-expected/dollar-dynamic-anchor/). |
| `dollar-dynamic-ref` | 0 | 0 | discards | `$dynamicRef: "#node"` is not resolved: the array it types emits `typing.Optional[typing.List[typing.Any]]`, where the static control emits `typing.Optional[typing.List["Tree"]]` with `from __future__ import annotations` and `update_forward_refs(Tree)`. Same probe and control as `dollar-dynamic-anchor`. Measured in [Round 5](#round-5--dynamicanchor-and-dynamicref) Committed Fern measurement: [`probe-expected/dollar-dynamic-ref/`](openapi-surface/probe-expected/dollar-dynamic-ref/). |
| `dollar-vocabulary` | 0 | 0 | discards | a custom dialect declaring `$vocabulary` reaches no byte: the declaring schema emits the bare-object default `typing.Dict[str, typing.Any]`, and a schema written against the dialect keeps `count: typing.Optional[int]` though the map declares the 2020-12 validation vocabulary `false`. Probe [`dollar-vocabulary.yml`](openapi-surface/probes/dollar-vocabulary.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 40 files. Measured in [Round 5](#round-5--vocabulary) Committed Fern measurement: [`probe-expected/dollar-vocabulary/`](openapi-surface/probe-expected/dollar-vocabulary/). |
| `http-concealed` | 0 | 0 | discards | the importer drops the scheme outright. Declared alone with every operation secured, `fern check` and `fern generate` both exit **1** with `Service requires auth, but no auth is defined.`; declared beside HTTP `bearer`, both exit 0 and the 39-file SDK is generated from the bearer scheme with zero occurrences of `concealed`. Probes [`http-concealed-alone.yml`](openapi-surface/probes/http-concealed-alone.yml) and [`http-concealed-beside-bearer.yml`](openapi-surface/probes/http-concealed-beside-bearer.yml); crozier byte-matches the paired document on all 39 files. Measured in [Round 5](#round-5--concealed-gnap-privatetoken-and-vapid) Contract A measurement: **Committed Fern measurement:** [`http-concealed`](openapi-surface/probe-expected/http-concealed/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `http-gnap` | 0 | 0 | discards | as `http-concealed`, on [`http-gnap-alone.yml`](openapi-surface/probes/http-gnap-alone.yml) and [`http-gnap-beside-bearer.yml`](openapi-surface/probes/http-gnap-beside-bearer.yml): **1**/**1** with the same diagnostic alone, 0/0 beside `bearer` with zero occurrences of `gnap`; crozier byte-matches the paired document on all 39 files. Measured in [Round 5](#round-5--concealed-gnap-privatetoken-and-vapid) Contract A measurement: **Committed Fern measurement:** [`http-gnap`](openapi-surface/probe-expected/http-gnap/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `http-privatetoken` | 0 | 0 | discards | as `http-concealed`, on [`http-privatetoken-alone.yml`](openapi-surface/probes/http-privatetoken-alone.yml) and [`http-privatetoken-beside-bearer.yml`](openapi-surface/probes/http-privatetoken-beside-bearer.yml): **1**/**1** with the same diagnostic alone, 0/0 beside `bearer` with zero occurrences of `privatetoken`; crozier byte-matches the paired document on all 39 files. Measured in [Round 5](#round-5--concealed-gnap-privatetoken-and-vapid) Contract A measurement: **Committed Fern measurement:** [`http-privatetoken`](openapi-surface/probe-expected/http-privatetoken/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `http-vapid` | 0 | 0 | discards | as `http-concealed`, on [`http-vapid-alone.yml`](openapi-surface/probes/http-vapid-alone.yml) and [`http-vapid-beside-bearer.yml`](openapi-surface/probes/http-vapid-beside-bearer.yml): **1**/**1** with the same diagnostic alone, 0/0 beside `bearer` with zero occurrences of `vapid`; crozier byte-matches the paired document on all 39 files. Measured in [Round 5](#round-5--concealed-gnap-privatetoken-and-vapid) Contract A measurement: **Committed Fern measurement:** [`http-vapid`](openapi-surface/probe-expected/http-vapid/), Fern CLI 5.216.0 and Python SDK 5.42.0. |

## Round 6 — the probe-settled rows of the coverage backlog

**This section is opened ahead of the rounds that write into it**, so that the
measurements land in one place with their pins and their reading rules already
stated rather than each restating them. A subsection carrying no row means no
measurement has been recorded for that region, never that a measurement came back
blank.

**The pins each measurement here ran under** are the ones this file already declares —
Fern CLI `5.67.1`, generator `fernapi/fern-python-sdk:5.20.0`,
`CI=true`/`GITHUB_ACTIONS=true` — against a workspace scaffolded exactly as
`tools/fern-goldens/generate-fern-fixture.sh` builds one, with the workspace itself under
`mktemp -d` so Fern's `.fern/` provenance carries no `originGitCommit`. A
measurement recorded under a different pin — the certified pair included — says so
in its own subsection.

**The probe documents are committed**, under
[`openapi-surface/probes/`](openapi-surface/probes/), one file per measurement, so
every run below can be repeated rather than taken on trust. None is a corpus
fixture, none is proposed as one, and none sits under `tests/fixtures/` — the
corpus takes real-world specifications only
([`../tests/fixtures/AGENTS.md`](../tests/fixtures/AGENTS.md)). A probe document is
a corpus fixture of nothing.

**Every row this round settles stays convertible.** A verdict measured on a probe
settles what Fern does; it does not close the row against a real-world witness.
Each subsection names what a registrable witness would have to be, and the day one
is found the row leaves `limitations` for `golden` under
[the classification precedence](openapi-surface-coverage.md#the-category-rules).

**Each row's verdict is spelled from this file's own vocabulary** — the words
[How to read a verdict](#how-to-read-a-verdict) defines — because that is what a
`limitations` row in
[`openapi-surface-coverage.md`](openapi-surface-coverage.md#the-settlement-rule-as-amended)
cites when it names this file.

**A probe produces no crozier-versus-Fern parity evidence.** It records a measured
Fern verdict and nothing about whether crozier reproduces those bytes, so no row
this round settles becomes `golden` on it. That is the whole of what settling by
probe buys and the whole of what it costs.

### Round 6 — parameters and the 3.1 tail

Six rows, measured on 2026-09-06 under the pins this section declares — five of
the `parameters` region and one of `oas31-extensions`. Every one of them was a
`FIXTURE` gap of
[the ranked backlog](openapi-surface-coverage.md#the-ranked-fixture-backlog), and
none of them was blocked on a Fern question: four have a real-world witness this
corpus cannot use and two have a search a required source never answered. What
had never been done for any of the six is the measurement — nothing anywhere
recorded what Fern *does* with the shape — so each is settled here on a probe and
each is `limitations` on the verdict below.

**Each measurement is one probe document and, beside it, its control.** The probe
declares the row's own shape and nothing else that could account for the verdict;
the control is the same document with that shape's one line removed — the `style`
token, the Header Object field, the Reference Object's `summary` sibling — so a
byte-identical pair is the shape reaching no byte, rather than an argument from
the absence of a string. Both halves are committed under
[`openapi-surface/probes/`](openapi-surface/probes/), the control under the
`…-control.yml` name [that directory's own note](openapi-surface/probes/AGENTS.md)
gives it. The one row whose control cannot be spelled that way is
`parameter-style-simple-path-object`, where the shape is a conjunction of a style
token *and* an object schema: its control drops the `style` token, and what the
object schema reaches is read off the probe's own emitted bytes.

**"Byte-identical" below is the pair compared as this repository compares a
golden**: every `.py` on both sides through `crozier internal-strip`, every other
file — `README.md`, `reference.md`, `pyproject.toml`, `.fern/metadata.json` — as
Fern wrote it. Fern's own `.py` comment is the constant *"This file was
auto-generated by Fern from our API Definition."*, so what stripping removes is
that line and nothing a document could vary.

**The census confirms each probe declares its row's selector**, rather than that
being taken on trust: run over the probe documents as if they were sources,
`just surface-census` counts `header.allowReserved` = **1** in
`header-allow-reserved.yml`, `header.deprecated` = **1** in `header-deprecated.yml`
and `reference.summary` = **1** in `reference-summary.yml`, and **0** of each in
the controls. The three style conjunctions are a crossing the selector grammar
cannot express ([the census's own note](openapi-surface-coverage.md#the-selector-grammar)),
so each of those probes declares its `(style, in, schema shape)` triple on the one
Parameter Object it carries.

| probe | `fern check` | `fern generate` | what Fern did |
|---|:--:|:--:|---|
| [`header-allow-reserved`](openapi-surface/probes/header-allow-reserved.yml) | **0** `All checks passed` | **0**, no diagnostic | a 39-file SDK **byte-identical** to its control's |
| [`header-deprecated`](openapi-surface/probes/header-deprecated.yml) | **0** `All checks passed` | **0**, no diagnostic | a 39-file SDK **byte-identical** to its control's |
| [`parameter-style-matrix-path-scalar`](openapi-surface/probes/parameter-style-matrix-path-scalar.yml) | **0** `All checks passed` | **0**, no diagnostic | a 39-file SDK **byte-identical** to its control's; the segment is `f"probe/{encode_path_param(probe_param)}"` |
| [`parameter-style-simple-path-object`](openapi-surface/probes/parameter-style-simple-path-object.yml) | **0** `All checks passed` | **0**, no diagnostic | a 40-file SDK **byte-identical** to its control's, and the object schema reaches the segment: `f"probe/{encode_path_param(convert_and_respect_annotation_metadata(object_=probe_param, annotation=ProbeParam, direction='write'))}"` |
| [`parameter-style-form-cookie-scalar`](openapi-surface/probes/parameter-style-form-cookie-scalar.yml) | **0** `All checks passed`, and `Skipping cookie parameter, probeParam, in GET /probe` | **0**, the same `Skipping cookie parameter, probeParam, in GET /probe` | a 39-file SDK **byte-identical** to its control's, with the parameter in none of it |
| [`reference-summary`](openapi-surface/probes/reference-summary.yml) | **0** `All checks passed` | **0**, no diagnostic | a 39-file SDK **byte-identical** to its control's |

**The two Header Object fields — `allowReserved` and `deprecated` — reach no
byte.** Each probe declares one Header Object on the success response of its one
operation, carrying the field and a `schema`, and each generates a 39-file SDK
byte-identical to the control that declares the same header without the field.
Neither `allowReserved` nor `deprecated` appears anywhere in either tree, and
neither does the header itself: Fern's Python SDK models a *response* header
nowhere at all, so the field's own carrier is already outside the output. Verdict
for both: **discards**.

**The three style conjunctions.** `matrix` on a path parameter over a scalar
schema is discarded exactly as
[the ledger's `matrix-array` and `matrix-object` rows](#what-round-3-did-not-register-and-why)
already record for the other two schema shapes: the request URL is
`f"probe/{encode_path_param(probe_param)}"`, the plain segment, with no `;`
prefix and no `probeParam=` pair, and dropping the `style` line moves no byte.
`simple` on a path parameter over an *object* schema is discarded the same way —
its control, the same document without the token, is byte-identical — while the
object schema itself is emphatically read: the parameter types as `ProbeParam`,
the segment serializes it through
`convert_and_respect_annotation_metadata(..., direction='write')`, and what
reaches the URL is that serialization rather than the specification's
`role=admin,level=3` pair form. `form` on a cookie parameter over a scalar schema
is discarded with the parameter that carries it: Fern reports `Skipping cookie
parameter, probeParam, in GET /probe` at both stages, exits 0 at both, and the
name reaches no file — which is
[the `cookie-parameter` row's](#what-round-3-did-not-register-and-why) own finding
met one style along. Verdict for all three: **discards**.

**The Reference Object's `summary` sibling reaches no byte.** The probe is a 3.1
document whose operation references `components.parameters.ProbeFilter` and
carries a `summary` beside the `$ref`; the control is the same reference without
it. The trees are byte-identical, the summary's text appears in neither, and the
referenced parameter is emitted in both — `probe_filter: typing.Optional[str]`,
with the referenced Parameter Object's own name and type. Verdict: **discards**.

**Beside crozier.** All twelve documents — six probes and six controls — were then
generated by crozier and compared file by file under the gate's own normalization
(`crozier internal-strip` on both sides, SDK-identity headers normalized,
`__init__.py` import order canonicalized with `ruff` isort, `.fern/metadata.json`'s
`generatorConfig` dropped), which is what `crates/crozier-e2e/tests/e2e.rs` does to a corpus golden.
Eleven byte-matched on first run. The twelfth,
`parameter-style-simple-path-object`, diverged in four files and is repaired
below. That comparison moves no row's category: a probe produces no parity
evidence [`openapi-surface-coverage.md`](openapi-surface-coverage.md) counts, and
every row here is `limitations` on its Fern verdict.

#### The crozier divergence this round's `parameters` measurement found

`parameter-style-simple-path-object` diverged from Fern in four files —
`README.md`, `reference.md`, `src/fern/client.py` and `src/fern/raw_client.py` —
in two ways, both of them about a path parameter whose schema is an object. No
registered source declares that shape (the census reports **0** across every one),
so nothing in the corpus had ever held crozier to Fern here.

1. **The URL segment.** Fern wraps the model in
   `convert_and_respect_annotation_metadata(object_=probe_param,
   annotation=ProbeParam, direction='write')` inside `encode_path_param`, the same
   wrapper it gives an object-typed *query* parameter; crozier passed the model
   straight to `encode_path_param`. `src/ir.rs`'s `PathParam` now carries the
   `convert` flag its `QueryParam` already had, under the same scalar guard, and
   `src/emit.rs`'s `url_arg` renders the wrapper and registers its import.
2. **The documented example.** Fern's two example writers disagree with each other
   on this shape, and crozier agreed with neither. The Markdown writers construct
   the model and read each field's value off its **type** — `role="string"`, not
   the `role="role"` a request body's field takes — while the docstring writer
   keeps the plain name placeholder a scalar parameter would show,
   `probe_param="probeParam"`. Crozier rendered the constructed model in both,
   with field-name values.

Which field kinds the Markdown writer can render was measured on nine further
variants of the same probe, each carried through the same `fern check` and
`fern generate` (all `0`/`0`) and none of them committed, since what they settle is
crozier's repair rather than a row: a string renders `"string"`, an integer `1`, a
`date-time` `datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")` and an
enum its first member; an array renders `[]` and a map `{}`, populated in neither
case; and a required field that is itself a generated model costs the endpoint its
**whole** example — no `Examples` docstring, no README call, and a bare
`client.probe(...)` in `reference.md`, with the README anchoring its usage snippet
on a different operation instead. `src/emit.rs`'s `path_field_render` states that
rule once, and `path_object_documented` is what the README's endpoint selection
and the `reference.md` snippet gap read. `crates/crozier-e2e/tests/e2e.rs`'s
`an_object_typed_path_parameter_is_converted_into_the_url_and_documented_by_its_type`
and `a_path_parameter_object_with_a_model_field_documents_no_example_at_all` drive
the real binary over both halves. With the repair in place all twelve documents
byte-match Fern. **This is a crozier repair, not a Fern limitation**: it changes no
row's category and appears in no region file.

One further divergence the same variants exposed is **not** repaired here and is
not this round's shape: a path parameter typed by a *named alias of an array*
(`{$ref: Tags}` where `Tags` is `type: array`) is documented `other_param="otherParam"`
by Fern's docstring writer and omitted from its Markdown writers entirely, where
crozier renders `["otherParam"]` in all three. It predates this round — crozier
behaved identically before the repair above — and it belongs to the array-schema
row rather than the object-schema one, so it is recorded here as found and left
for a change that owns it.

*What a registrable witness would be, for each of the six.* For
`header-allow-reserved` and `header-deprecated`: a document a real API publishes as
its own description, declaring the field on a Header Object — in
`components.headers` or in a Response Object's `headers` map — at a pinned
credential-free direct spec URL under a
[redistribution-compatible](corpus-licensing.md) licence, accepted by Fern. For
the three style conjunctions: the same, declaring that exact `(style, in, schema
shape)` crossing on one Parameter Object — and for `parameter-style-matrix-path-scalar`
one that does not pair the style with a security scheme Fern's importer drops,
which is what makes appNG unusable. For `reference-summary`: a 3.1 document
carrying a non-Schema Reference Object with a `summary` sibling that Fern accepts.
Each row's own region-file cell names the witness its search already found, where
it found one, and what stands between that document and registration; the day the
blocker lifts, the row leaves `limitations` for `golden` under
[the classification precedence](openapi-surface-coverage.md#the-category-rules).

### Round 6 — schemas

Thirteen `schemas` rows of the ranked `FIXTURE` backlog are measured here, on
2026-09-06, under the pins this section's preamble declares. Twelve of them reach
this subsection by
[route 2](openapi-surface-coverage.md#the-settlement-rule-as-amended) — their own
[witness search](openapi-surface/schemas.md#witness-search-issue-188) found a
real-world witness this corpus cannot use, and each row's cell names that
witness's blocker. The thirteenth, `dependent-schemas`, reaches it by **route 3**,
the open-search probe: its search found no usable witness — every
`dependentSchemas` declaration the six sources produced is a meta-schema, a
tooling fixture or a Petstore sample, and the one candidate that is neither
describes an API whose only `servers` entry is an RFC 2606 `.invalid` placeholder
— *and* it left a required source unanswered, so its record reads
`search-incomplete` and claims nothing about the world. The outstanding source is
the SwaggerHub public registry: the enumerated 3.1/3.2 sweep answered **0**, while
that registry's `openapi-3.0.x` family, **414,968** specs, exposes no body search
and those bodies went unread rather than answering the query. A probe claims
nothing about the world either, which is exactly why an unread source does not bar
one.

**Every one of the thirteen is `discards`.** Fern accepts each shape and emits
nothing derived from it. The two stages are run and recorded separately for every
probe, and on all fourteen documents they returned the same pair: `fern check`
**exit 0**, printing `All checks passed`, and `fern generate` **exit 0**, printing
`[api]: python-sdk fernapi/fern-python-sdk Finished.` after `Wrote files to
…/preview/fern-python-sdk`. Neither stage returned any other status, and neither
printed a diagnostic naming the shape under test on any of the fourteen.

**Each probe isolates its own shape, and most carry their control inside the same
document.** A keyword that could narrow an annotation is declared on one property
and omitted on a second property of the same model, so the measurement is a
difference between two fields of one generated class rather than a comparison
across documents. Where the shape is not a property-level one — the two
`contains` bounds, and `$anchor` — the control is a second document that differs
by exactly the keyword under test.

**`contains`.** [`contains.yml`](openapi-surface/probes/contains.yml) declares
`contains: {type: string}` on `Basket.withContains` and nothing on
`Basket.withoutContains`. Fern emits the two identically:

```python
class Basket(UniversalBaseModel):
    with_contains: typing_extensions.Annotated[
        typing.List[typing.Any], FieldMetadata(alias="withContains"), pydantic.Field(alias="withContains")
    ]
    without_contains: typing_extensions.Annotated[
        typing.List[typing.Any], FieldMetadata(alias="withoutContains"), pydantic.Field(alias="withoutContains")
    ]
```

`typing.List[typing.Any]` is the no-element-schema default, so the keyword
narrows nothing. Verdict: **discards**.

**`max-contains` and `min-contains`.**
[`contains-bounds.yml`](openapi-surface/probes/contains-bounds.yml) is
`contains.yml` with `maxContains: 3` and `minContains: 1` added beside the same
`contains`, and `contains.yml` is its control. The two SDKs Fern writes are
**byte-identical across all 39 files**, `.fern/metadata.json` included: adding
both bounds moves not one byte. Neither `maxContains`/`minContains` nor any
snake_case rendering of either occurs anywhere in the tree. Verdict for both
rows: **discards**.

**`multiple-of`.** [`multiple-of.yml`](openapi-surface/probes/multiple-of.yml)
declares `multipleOf: 0.5` on a `number`, `multipleOf: 10` on an `integer`, and a
third `number` property with no bound. Fern annotates the bounded fields exactly
as the unbounded one — `stepped: float`, `stepped_integer: int`, `plain: float` —
and neither `multipleOf` nor `multiple_of` occurs anywhere in the 39-file SDK.
Verdict: **discards**.

**`unevaluated-items`.**
[`unevaluated-items.yml`](openapi-surface/probes/unevaluated-items.yml) declares
the keyword in the position the row is about — the tail a `prefixItems` schema
leaves unevaluated — on `Tuple.withUnevaluatedItems`, whose two-member
`prefixItems` is followed by `unevaluatedItems: {type: boolean}`, and
`Tuple.withoutUnevaluatedItems` carries the same `prefixItems` and no tail
schema. Both emit `typing.List[typing.Any]`: the tail schema reaches no byte, and
the only occurrences of the string `Unevaluated` in the tree are the two
`withoutUnevaluatedItems` field aliases. Verdict: **discards**.

**`dependent-schemas`.**
[`dependent-schemas.yml`](openapi-surface/probes/dependent-schemas.yml) declares
`dependentSchemas` on `Payment`, keyed by its own `card` property and adding a
required `cardNumber` under it. Fern emits the two declared properties and
nothing else:

```python
class Payment(UniversalBaseModel):
    amount: float
    card: typing.Optional[bool] = None
```

`cardNumber` and `card_number` occur nowhere in the 39-file SDK, so the
conditional properties change no generated model. Verdict: **discards**.

**`$anchor`, in both halves the row's search left open.** The
[entry row](openapi-surface/schemas.md) records that the blocked Inkeep witness
declares two anchors and `$ref`s neither, so the *declaration* and the
*resolution* are two questions and one probe answers each.
[`dollar-anchor.yml`](openapi-surface/probes/dollar-anchor.yml) declares
`$anchor: anchored` on a component schema and references that schema only by
JSON pointer; its control
[`dollar-anchor-control.yml`](openapi-surface/probes/dollar-anchor-control.yml)
is the same document with the `$anchor` line removed. The two SDKs are
**byte-identical across all 40 files**, so the declaration alone reaches no byte.
[`dollar-anchor-ref.yml`](openapi-surface/probes/dollar-anchor-ref.yml) then puts
a plain-name `$ref: "#anchored"` beside the pointer `$ref` in one model, and Fern
resolves only the pointer:

```python
class Holder(UniversalBaseModel):
    via_anchor: typing_extensions.Annotated[
        typing.Any, FieldMetadata(alias="viaAnchor"), pydantic.Field(alias="viaAnchor")
    ]
    via_pointer: typing_extensions.Annotated[
        Anchored, FieldMetadata(alias="viaPointer"), pydantic.Field(alias="viaPointer")
    ]
```

So the anchor is neither recorded nor resolvable through: `typing.Any` is the
unresolved-reference default the same document's `Anchored` shows Fern would
otherwise have emitted. Verdict: **discards**.

**The six `format` values.** One probe each —
[`format-idn-email.yml`](openapi-surface/probes/format-idn-email.yml),
[`format-idn-hostname.yml`](openapi-surface/probes/format-idn-hostname.yml),
[`format-ipv6.yml`](openapi-surface/probes/format-ipv6.yml),
[`format-iri.yml`](openapi-surface/probes/format-iri.yml),
[`format-iri-reference.yml`](openapi-surface/probes/format-iri-reference.yml) and
[`format-relative-json-pointer.yml`](openapi-surface/probes/format-relative-json-pointer.yml)
— each declaring the value on one `type: string` property of `ProbeResult` and
leaving a second `type: string` property beside it unannotated. On all six, Fern
emits the pair identically:

```python
class ProbeResult(UniversalBaseModel):
    formatted: str
    plain: str
```

No narrowing type of the kind `date` and `date-time` get, and the format string
itself occurs nowhere in any of the six trees. Verdict for all six:
**discards**.

**Beside crozier.** Every one of the fourteen documents — the thirteen rows'
probes and the two controls — was generated by crozier from the *same* document
and compared file by file under the gate's own normalization: comments stripped
from both sides, SDK-identity headers normalized, `__init__.py` import order
canonicalized with `ruff` isort, `.fern/metadata.json`'s `generatorConfig`
dropped, exactly as `crates/crozier-e2e/tests/e2e.rs` compares a corpus golden. **crozier
byte-matches Fern on every file of all fourteen** — 39 files each for the eleven
single-model documents and 40 each for the three `dollar-anchor*` ones, with no
file missing from either side. **This round found no divergence and made no
`src/` repair**, which is the one thing the comparison could have produced that
this section would not be where it is recorded: a divergence is repaired in
`src/` and written up in [`matching.md`](matching.md), never written down as a
Fern limitation. The comparison corroborates the verdicts and moves no row's
category — a probe produces no parity evidence the coverage index counts.

**What a registrable witness would be**, for each of the thirteen: an OpenAPI
document a real API publishes as its own description, declaring the row's own
keyword or `format` value on a Schema Object, at a credential-free HTTPS URL
ending `.json`, `.yaml` or `.yml`, pinned to an immutable ref, under a
[redistribution-compatible](corpus-licensing.md) licence, and accepted by
`fern check` at the corpus's pins — 3.1 for the eight keywords 3.1 added, either
version for the five `format` rows that carry `both`. Its golden would pin
exactly the annotations above. One turning up promotes that row from
`limitations` to `golden` under
[the classification precedence](openapi-surface-coverage.md#the-category-rules),
which is what `dollar-comment` did as corpus row 109.

**The thirteen keys this round adds to the ledger.** `eligible` and `verified`
are the witness search's own counts and are `0` and `0` on every row: twelve of
the thirteen found a witness the corpus cannot use, and the thirteenth found no
usable one and left a source unread, so no row has a candidate this corpus could
register.

| gap | eligible | verified | verdict | what the probe measured |
|---|---:|---:|---|---|
| `contains` | 0 | 0 | discards | an array's `contains` narrows nothing: `withContains` and `withoutContains` both emit `typing.List[typing.Any]`. Probe [`contains.yml`](openapi-surface/probes/contains.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/contains/`](openapi-surface/probe-expected/contains/). **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `max-contains` | 0 | 0 | discards | adding `maxContains: 3` beside the same `contains` changes no byte: [`contains-bounds.yml`](openapi-surface/probes/contains-bounds.yml) and its control [`contains.yml`](openapi-surface/probes/contains.yml) generate byte-identical 39-file SDKs. `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/max-contains/`](openapi-surface/probe-expected/max-contains/). |
| `min-contains` | 0 | 0 | discards | as `max-contains`, on the same probe and control: `minContains: 1` moves no byte and no rendering of the keyword appears in the tree. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/min-contains/`](openapi-surface/probe-expected/min-contains/). |
| `multiple-of` | 0 | 0 | discards | a numeric bound reaches no annotation: `stepped: float` and `stepped_integer: int` are what the unbounded `plain: float` gets, and `multipleOf` occurs nowhere in the SDK. Probe [`multiple-of.yml`](openapi-surface/probes/multiple-of.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Committed measurement: [`probe-expected/multiple-of/`](openapi-surface/probe-expected/multiple-of/). Measured in [Round 6](#round-6--schemas) **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `unevaluated-items` | 0 | 0 | discards | the tail a `prefixItems` schema leaves unevaluated is not typed: the property carrying `unevaluatedItems: {type: boolean}` and the one carrying the same `prefixItems` without it both emit `typing.List[typing.Any]`. Probe [`unevaluated-items.yml`](openapi-surface/probes/unevaluated-items.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/unevaluated-items/`](openapi-surface/probe-expected/unevaluated-items/). |
| `dependent-schemas` | 0 | 0 | discards | the conditional properties reach no model: `Payment` emits `amount: float` and `card: typing.Optional[bool]`, and `cardNumber` occurs nowhere in the SDK. Probe [`dependent-schemas.yml`](openapi-surface/probes/dependent-schemas.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Settled by **route 3**, the open-search probe, on a `search-incomplete` record whose outstanding source is SwaggerHub's unread `openapi-3.0.x` family. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/dependent-schemas/`](openapi-surface/probe-expected/dependent-schemas/). |
| `dollar-anchor` | 0 | 0 | discards | the anchor is neither recorded nor resolvable through: [`dollar-anchor.yml`](openapi-surface/probes/dollar-anchor.yml) and its control [`dollar-anchor-control.yml`](openapi-surface/probes/dollar-anchor-control.yml) generate byte-identical 40-file SDKs, and in [`dollar-anchor-ref.yml`](openapi-surface/probes/dollar-anchor-ref.yml) a plain-name `$ref: "#anchored"` emits `typing.Any` where the pointer `$ref` beside it emits `Anchored`. `fern check` 0 `All checks passed`, `fern generate` 0 on all three; crozier byte-matches on all 40 files of each. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/dollar-anchor/`](openapi-surface/probe-expected/dollar-anchor/). |
| `format-idn-email` | 0 | 0 | discards | the registered format narrows nothing: the annotated property and the plain `type: string` beside it both emit `str`, and the format value occurs nowhere in the SDK. Probe [`format-idn-email.yml`](openapi-surface/probes/format-idn-email.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/format-idn-email/`](openapi-surface/probe-expected/format-idn-email/). |
| `format-idn-hostname` | 0 | 0 | discards | as `format-idn-email`, on [`format-idn-hostname.yml`](openapi-surface/probes/format-idn-hostname.yml): `formatted: str` beside `plain: str`, 0/0, crozier byte-matching on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/format-idn-hostname/`](openapi-surface/probe-expected/format-idn-hostname/). **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `format-ipv6` | 0 | 0 | discards | as `format-idn-email`, on [`format-ipv6.yml`](openapi-surface/probes/format-ipv6.yml): `formatted: str` beside `plain: str`, 0/0, crozier byte-matching on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/format-ipv6/`](openapi-surface/probe-expected/format-ipv6/). |
| `format-iri` | 0 | 0 | discards | as `format-idn-email`, on [`format-iri.yml`](openapi-surface/probes/format-iri.yml): `formatted: str` beside `plain: str`, 0/0, crozier byte-matching on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/format-iri/`](openapi-surface/probe-expected/format-iri/). **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `format-iri-reference` | 0 | 0 | discards | as `format-idn-email`, on [`format-iri-reference.yml`](openapi-surface/probes/format-iri-reference.yml): `formatted: str` beside `plain: str`, 0/0, crozier byte-matching on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/format-iri-reference/`](openapi-surface/probe-expected/format-iri-reference/). |
| `format-relative-json-pointer` | 0 | 0 | discards | as `format-idn-email`, on [`format-relative-json-pointer.yml`](openapi-surface/probes/format-relative-json-pointer.yml): `formatted: str` beside `plain: str`, 0/0, crozier byte-matching on all 39 files. Measured in [Round 6](#round-6--schemas) Committed Fern measurement: [`probe-expected/format-relative-json-pointer/`](openapi-surface/probe-expected/format-relative-json-pointer/). |

### Round 6 — security

**Five rows, all five settled by
[route 2](openapi-surface-coverage.md#the-settlement-rule-as-amended), the
blocked-witness probe.** Each one's recorded search found a real-world document
declaring the shape and this corpus cannot use that document, so what is short is
the document rather than the world: three of them share one witness, a
registry-served document declaring no licence at a version reference its owner can
edit in place; one is a bundle Fern refuses because the scheme under measurement is
its only one; and one is a document Fern never parses. Each row's own
[region-file cell](openapi-surface/security.md) names its own blocker, and every
row stays convertible.

**Four of the five are IANA HTTP authentication scheme values**, and each is
measured on **two** committed documents, because the pair is what distinguishes a
scheme Fern *refuses* from one it silently drops — the same pair
[Round 5](#round-5--concealed-gnap-privatetoken-and-vapid) and
[the four already-measured dropped schemes](#the-importer-drops-four-security-schemes-outright)
rest on. A document declaring the scheme alone leaves Fern's importer with an
empty scheme map under a secured service, and its refusal is downstream of the
discard rather than a verdict on the scheme; the paired document is what says so.
Each declares its scheme in the one place the feature lives:

```yaml
  securitySchemes:
    ProbeScheme:
      type: http
      scheme: hoba            # oauth / scram-sha-1 / scram-sha-256 in the other three
```

| probe | `fern check` | what the check printed | `fern generate` | what the generate printed |
|---|:--:|---|:--:|---|
| [`http-hoba-alone`](openapi-surface/probes/http-hoba-alone.yml) | **1** | `[sdk] 1 error`, `path: __package__.yml -> service`, `issue: Service requires auth, but no auth is defined.`, `Found 1 error and 0 warnings in 0.001 seconds.` | **1** | `[api]: python-sdk __package__.yml -> service`, `[error] Service requires auth, but no auth is defined.`, `Found 1 errors and 0 warnings in 0.077 seconds.`, `python-sdk Failed.` — and no SDK written |
| [`http-oauth-alone`](openapi-surface/probes/http-oauth-alone.yml) | **1** | the same four lines | **1** | the same, and no SDK written — the refusal `jentic`'s Noun Project bundle already met, reproduced on a document whose only other content is one operation |
| [`http-scram-sha-1-alone`](openapi-surface/probes/http-scram-sha-1-alone.yml) | **1** | the same four lines | **1** | the same, and no SDK written |
| [`http-scram-sha-256-alone`](openapi-surface/probes/http-scram-sha-256-alone.yml) | **1** | the same four lines | **1** | the same, and no SDK written |
| [`http-hoba-beside-bearer`](openapi-surface/probes/http-hoba-beside-bearer.yml) | 0 | `All checks passed` | 0 | `python-sdk ✓ All checks passed`, `fernapi/fern-python-sdk:5.20.0`, `Wrote files to …/preview/fern-python-sdk`, `fernapi/fern-python-sdk Finished.` — a 39-file SDK generated from the **bearer** scheme, required `token: typing.Union[str, typing.Callable[[], str]]` → `Authorization`, with **zero occurrences of the string `hoba`** anywhere in the tree |
| [`http-oauth-beside-bearer`](openapi-surface/probes/http-oauth-beside-bearer.yml) | 0 | `All checks passed` | 0 | the same, zero occurrences of `oauth` |
| [`http-scram-sha-1-beside-bearer`](openapi-surface/probes/http-scram-sha-1-beside-bearer.yml) | 0 | `All checks passed` | 0 | the same, zero occurrences of `scram-sha-1` |
| [`http-scram-sha-256-beside-bearer`](openapi-surface/probes/http-scram-sha-256-beside-bearer.yml) | 0 | `All checks passed` | 0 | the same, zero occurrences of `scram-sha-256` |

Verdict for all four: **discards**. `http-oauth` is the one of the four whose
sole-scheme refusal was already on the record against a real document — the Noun
Project API 2.0.0 bundle, `exit 1` with that same `Service requires auth, but no
auth is defined.` — and the paired probe is what separates that refusal from a
verdict on `scheme: oauth`: paired, Fern accepts the document and the value leaves
no trace at all.

**The fifth row is a different shape and takes a different probe.**
`securityscheme-ref` is `components.securitySchemes` holding a Reference Object
where a Security Scheme Object belongs. Every witness the search found puts that
reference **across** documents, which
`resolveSecuritySchemeReference` will not follow — so reproducing that form would
measure Fern's resolver rather than the feature. The probe therefore keeps the
reference inside one document, and carries a control that declares the same scheme
inline so the difference between them is the reference and nothing else:

```yaml
  # securityscheme-ref.yml            # securityscheme-ref-control.yml
  securitySchemes:                    #   securitySchemes:
    ProbeScheme:                      #     ProbeScheme:
      $ref: "#/components/securitySchemes/ProbeApiKey"
    ProbeApiKey:                      #       type: apiKey
      type: apiKey                    #       name: X-Probe-Key
      name: X-Probe-Key               #       in: header
      in: header
```

| probe | `fern check` | what the check printed | `fern generate` | what the generate printed |
|---|:--:|---|:--:|---|
| [`securityscheme-ref`](openapi-surface/probes/securityscheme-ref.yml) | 0 | `All checks passed` | 0 | `python-sdk ✓ All checks passed`, `Wrote files to …/preview/fern-python-sdk`, `fernapi/fern-python-sdk Finished.` — a 39-file SDK whose client takes **two** credentials, `probe_key` from the referencing key and `api_key` from the target declared under its own name, and whose `core/client_wrapper.py` writes `headers["X-Probe-Key"] = self._probe_key` and then `headers["X-Probe-Key"] = self.api_key` |
| [`securityscheme-ref-control`](openapi-surface/probes/securityscheme-ref-control.yml) | 0 | `All checks passed` | 0 | the same lines, and the same 39 files with **one** credential, `api_key`, and one `headers["X-Probe-Key"]` write |

Verdict: **implements**. The control is what makes that reading sound. Had Fern
discarded the unresolvable entry, the probe would have emitted exactly what the
control emits — one credential, from the concretely declared `ProbeApiKey` — and
it emits two. The second one exists only because Fern followed
`#/components/securitySchemes/ProbeApiKey` and imported the scheme it names under
the *referencing* key. The two writes to one header are Fern's own output and not
a defect this file rules on; what is measured here is that the reference reaches
bytes.

*Beside crozier:* crozier generated each of the six documents Fern generated
cleanly — the four paired schemes, the reference probe and its control — and
**byte-matches Fern on all 39 files** of each under the gate's normalization. The
four sole-scheme documents are not compared: Fern emitted no output to compare
against. Reaching that on the reference probe took one repair in `src/`, recorded
under [The one crozier divergence Round 6 found](#the-one-crozier-divergence-round-6-found);
the four scheme probes matched unrepaired, because `src/openapi.rs`'s
`HttpAuthScheme` collapses every scheme that is not `bearer` or `basic` into
`Other` through its `#[serde(other)]` fallback and `auth_model` in `src/ir.rs`
selects only `Bearer`/`Basic`, so crozier selects the bearer scheme exactly as Fern
does.

*What a registrable witness would be.* For each of the four schemes: a document a
real API publishes as its own description, declaring `type: http` with that
`scheme` value **beside** a scheme Fern's importer supports — the sole-scheme form
cannot be registered, because Fern refuses it and a corpus row needs a golden — at
a pinned credential-free direct spec URL under a redistribution-compatible licence.
The SwaggerHub `Auth Test` document that carries `hoba`, `scram-sha-1` and
`scram-sha-256` is exactly that shape and fails only the last two conditions, so a
redistributable copy of it at a pinnable ref settles three rows at once. For
`securityscheme-ref`: a document whose `components.securitySchemes` holds a
reference **into its own document**, at a pinned credential-free direct spec URL
under a redistribution-compatible licence — Fern parses that form, as this probe
shows, so unlike the three cross-document candidates already screened it would
generate a golden. One turning up promotes the row to `golden` under
[the classification precedence](openapi-surface-coverage.md#the-category-rules).

### The one crozier divergence Round 6 found

The reference probe diverged from Fern in four files — `README.md`,
`reference.md`, `src/fern/client.py` and `src/fern/core/client_wrapper.py` — and
in one way: Fern emitted the `probe_key` credential the resolved reference names
and crozier emitted nothing for it, so crozier's client took `api_key` alone and
wrote one `X-Probe-Key` header where Fern wrote two. Its control matched on all 39
files, which is what located the difference in the reference rather than anywhere
else in the document.

The cause was in the load-time model: `SecurityScheme` (`src/openapi.rs`) declared
no `$ref` field, so a Reference Object in that position deserialized to the default
scheme, its `type` became `SecuritySchemeType::Other`, and `auth_model` never
selected it. `normalize_security_scheme_refs` now resolves the in-document
spelling — `#/components/securitySchemes/<name>` — before anything reads the map,
which is the only spelling Fern follows: a reference into another document is left
as the unrecognized scheme it deserialized to, because that is what Fern leaves
behind too, printing `Failed to resolve` out of `resolveSecuritySchemeReference`
and parsing nothing. A reference naming another reference, or naming itself, is
left alone for the same reason.

`crates/crozier-e2e/tests/e2e.rs`'s `a_security_scheme_reference_emits_the_credential_it_names`
drives the real binary over a document holding the reference beside its target and
holds the client to both credentials; `src/openapi.rs` holds the load-time model to
both halves — `an_in_document_security_scheme_ref_resolves_to_the_scheme_it_names`
and `a_security_scheme_ref_crozier_cannot_follow_is_left_alone`. With the
resolution in place all six cleanly-generating probes byte-match Fern, and the
whole e2e corpus byte-match is green. **This is a crozier repair, not a Fern
limitation**: it changes no row's category and appears in no region file.

### Round 6 — what the round measured

The keys this round adds to the ledger, one row each, in the column layout the
[documented join](openapi-surface-coverage.md#the-category-rules) reads.
`verified` is how many documents the row's own recorded witness search verified as
declaring the shape; `eligible` is how many of those this corpus could register.
Every row here is `eligible` **0**, which is why each is settled by a probe rather
than by a corpus row, and `verified` is what separates the routes they took: a row
above zero has a real witness this corpus cannot use and is on
[route 2](openapi-surface-coverage.md#the-settlement-rule-as-amended), while a row
at **0** whose search left a required source unanswered is on route 3, which
claims nothing about the world at all. Round 5's rows took neither route: their
searches returned `none-found`.

| gap | eligible | verified | verdict | what the probe measured |
|---|---:|---:|---|---|
| `http-hoba` | 0 | 1 | discards | **Committed Fern measurement:** [`http-hoba`](openapi-surface/probe-expected/http-hoba/). The importer drops the scheme outright. Declared alone with every operation secured, `fern check` and `fern generate` both exit **1** with `Service requires auth, but no auth is defined.`; declared beside HTTP `bearer`, both exit 0 with `All checks passed` and the 39-file SDK is generated from the bearer scheme with zero occurrences of `hoba`. Probes [`http-hoba-alone.yml`](openapi-surface/probes/http-hoba-alone.yml) and [`http-hoba-beside-bearer.yml`](openapi-surface/probes/http-hoba-beside-bearer.yml); crozier byte-matches the paired document on all 39 files. Measured in [Round 6](#round-6--security) |
| `http-oauth` | 0 | 3 | discards | as `http-hoba`, on [`http-oauth-alone.yml`](openapi-surface/probes/http-oauth-alone.yml) and [`http-oauth-beside-bearer.yml`](openapi-surface/probes/http-oauth-beside-bearer.yml): **1**/**1** with the same diagnostic alone — the refusal the Noun Project bundle already met, reproduced on a document that declares nothing else — 0/0 beside `bearer` with zero occurrences of `oauth`; crozier byte-matches the paired document on all 39 files. Measured in [Round 6](#round-6--security) Contract A measurement: **Committed Fern measurement:** [`http-oauth`](openapi-surface/probe-expected/http-oauth/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `http-scram-sha-1` | 0 | 1 | discards | as `http-hoba`, on [`http-scram-sha-1-alone.yml`](openapi-surface/probes/http-scram-sha-1-alone.yml) and [`http-scram-sha-1-beside-bearer.yml`](openapi-surface/probes/http-scram-sha-1-beside-bearer.yml): **1**/**1** with the same diagnostic alone, 0/0 beside `bearer` with zero occurrences of `scram-sha-1`; crozier byte-matches the paired document on all 39 files. Measured in [Round 6](#round-6--security) Contract A measurement: **Committed Fern measurement:** [`http-scram-sha-1`](openapi-surface/probe-expected/http-scram-sha-1/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `http-scram-sha-256` | 0 | 1 | discards | as `http-hoba`, on [`http-scram-sha-256-alone.yml`](openapi-surface/probes/http-scram-sha-256-alone.yml) and [`http-scram-sha-256-beside-bearer.yml`](openapi-surface/probes/http-scram-sha-256-beside-bearer.yml): **1**/**1** with the same diagnostic alone, 0/0 beside `bearer` with zero occurrences of `scram-sha-256`; crozier byte-matches the paired document on all 39 files. Measured in [Round 6](#round-6--security) Contract A measurement: **Committed Fern measurement:** [`http-scram-sha-256`](openapi-surface/probe-expected/http-scram-sha-256/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `securityscheme-ref` | 0 | 3 | implements | Fern follows a `#/components/securitySchemes/<name>` reference and imports the scheme it names under the *referencing* key. [`securityscheme-ref.yml`](openapi-surface/probes/securityscheme-ref.yml) — the reference beside its target — checks 0 and generates 0 with `All checks passed`, and its 39-file SDK takes **two** credentials, `probe_key` and `api_key`, writing `X-Probe-Key` twice; its control [`securityscheme-ref-control.yml`](openapi-surface/probes/securityscheme-ref-control.yml), the same scheme declared inline, takes **one**. Only the in-document spelling is followed: Fern refuses a cross-document one, printing `Failed to resolve` out of `resolveSecuritySchemeReference`. crozier byte-matches both documents on all 39 files, after [the one repair this round found](#the-one-crozier-divergence-round-6-found). Measured in [Round 6](#round-6--security) |
| `header-allow-reserved` | 0 | 0 | discards | a Header Object's `allowReserved` reaches no byte: the 39-file SDK is byte-identical to the one the same document without the field generates, and Fern's Python SDK models a response header nowhere at all. Probe [`header-allow-reserved.yml`](openapi-surface/probes/header-allow-reserved.yml) and control [`header-allow-reserved-control.yml`](openapi-surface/probes/header-allow-reserved-control.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--parameters-and-the-31-tail); committed Fern measurement: [`header-allow-reserved`](openapi-surface/probe-expected/header-allow-reserved/) |
| `header-deprecated` | 0 | 2 | discards | as `header-allow-reserved`, for a Header Object's `deprecated`: byte-identical to its control on all 39 files. Probe [`header-deprecated.yml`](openapi-surface/probes/header-deprecated.yml) and control [`header-deprecated-control.yml`](openapi-surface/probes/header-deprecated-control.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--parameters-and-the-31-tail); committed Fern measurement: [`header-deprecated`](openapi-surface/probe-expected/header-deprecated/) |
| `parameter-style-matrix-path-scalar` | 0 | 1 | discards | `style: matrix` on a path parameter over a scalar schema reaches no byte: the request URL is `f"probe/{encode_path_param(probe_param)}"`, the plain segment with no `;` prefix and no `probeParam=` pair, and dropping the token leaves the 39-file tree byte-identical — the `matrix-array`/`matrix-object` finding one schema shape along. Probe [`parameter-style-matrix-path-scalar.yml`](openapi-surface/probes/parameter-style-matrix-path-scalar.yml) and its control, `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--parameters-and-the-31-tail); committed Fern measurement: [`parameter-style-matrix-path-scalar`](openapi-surface/probe-expected/parameter-style-matrix-path-scalar/) |
| `parameter-style-simple-path-object` | 0 | 1 | discards | `style: simple` on a path parameter over an object schema reaches no byte — its control, the same document without the token, is byte-identical on all 40 files — while the object schema itself does: the parameter types as `ProbeParam` and the segment serializes it through `convert_and_respect_annotation_metadata(..., direction='write')` rather than as the specification's `role=admin,level=3` pair form. Probe [`parameter-style-simple-path-object.yml`](openapi-surface/probes/parameter-style-simple-path-object.yml) and its control, `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 40 files after [the repair this round made](#the-crozier-divergence-this-rounds-parameters-measurement-found). Measured in [Round 6](#round-6--parameters-and-the-31-tail); committed Fern measurement: [`parameter-style-simple-path-object`](openapi-surface/probe-expected/parameter-style-simple-path-object/) |
| `parameter-style-form-cookie-scalar` | 0 | 0 | discards | `style: form` on a cookie parameter over a scalar schema is discarded with the parameter that carries it: Fern reports `Skipping cookie parameter, probeParam, in GET /probe` at both stages, exits 0 at both, and neither the parameter nor the style reaches any of the 39 files — the `cookie-parameter` finding one style along. Probe [`parameter-style-form-cookie-scalar.yml`](openapi-surface/probes/parameter-style-form-cookie-scalar.yml) and its control, byte-identical; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--parameters-and-the-31-tail); committed Fern measurement: [`parameter-style-form-cookie-scalar`](openapi-surface/probe-expected/parameter-style-form-cookie-scalar/) |
| `reference-summary` | 0 | 5 | ignores | a non-Schema Reference Object's `summary` sibling reaches no byte: the 39-file tree is byte-identical to the one the same reference without the sibling generates, the summary's text appears in neither, and the referenced parameter is emitted in both as `probe_filter: typing.Optional[str]`. Probe [`reference-summary.yml`](openapi-surface/probes/reference-summary.yml) and control [`reference-summary-control.yml`](openapi-surface/probes/reference-summary-control.yml), `fern check` 0 `All checks passed`, `fern generate` 0; crozier byte-matches on all 39 files. Measured in [Round 6](#round-6--parameters-and-the-31-tail) Contract A measurement: **Committed Fern measurement:** [`reference-summary`](openapi-surface/probe-expected/reference-summary/), Fern CLI 5.216.0 and Python SDK 5.42.0. |

## What Round 3 did not register, and why

The round's main result. Round 3 registers a fixture only where **both** bars are
met:

1. **Semantic** — a screen must have measured Fern *implementing* the shape and
   emitting something that reflects it, and all three candidates must witness that
   same behaviour. A successful, non-empty generation is not that: it says the
   document generates, not that the feature reaches the output.
2. **Eligibility** — a verified primary and at least two verified backups, each
   with a pinned credential-free URL and a licence tier the census measured.

Four gaps clear both bars. **Fifty-five do not** — the fifty-five rows tabulated
below, of which round 4 later measured two into **`REGISTRABLE`** and registered
both, for a standing tally of six of fifty-nine. That ratio is the finding, and
it is the opposite of what issue #148 assumed: for most of this surface Fern either
discards the shape, ignores it, refuses it, or produces output that matches only by
coincidence with an unconditional default — and where it does none of those, no
screen measured what it emits.

`eligible` and `verified` below are the screens' own counts: how many candidates
the screen carried end to end (`verified`), and how many of those also clear the
census licence bar (`eligible`). A row whose verdict is **unmeasured** is an **open
question a future probe could answer**, not a proven absence.

| gap | eligible | verified | verdict | why no fixture was proposed |
|---|---:|---:|---|---|
| `apiKey-cookie` | 4 | 6 | discards | the importer drops the scheme outright; the client is generated from whatever other scheme the document declares |
| `apiKey-query` | 2 | 6 | discards + supply | as `apiKey-cookie`; and only 2 eligible of 6 verified — 4× licence tier Q — short of a primary plus two backups Contract A measurement: **Committed Fern measurement:** [`apiKey-query`](openapi-surface/probe-expected/apiKey-query/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 3 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/security.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `boolean-schema-true` | 4 | 4 | coincidence (`additionalProperties`, `items`) / discards (property position) | the corpus declares one form of it, 217 times across 30 documents, and Fern's output for that form is the no-keyword default: `additionalProperties: true` emits the `typing.Dict[str, typing.Any]` a bare `type: object` emits, and `items: true` emits the `typing.List[typing.Any]` a bare `type: array` emits. A property whose schema is literally `true` is different — the module is still written but holds no model, and every property of the enclosing object goes with the class. Measured on this row's own candidate `rocketmq-sre-phase02`: of 253 component schemas exactly four declare the form directly, and exactly those four emit `X = typing.Any`, `WhatIfSimulation` shedding all sixteen of its properties and degrading `run_what_if_simulation` to `HttpResponse[typing.Any]`, at exit 0 with no diagnostic. Its four verified candidates are three files from the single repository `mxsm/rocketmq-rust` plus `secunet-AG/hwaas`, so the pool holds two independent witnesses, not four. Measured in [Round 4](#round-4--schema-shapes) Committed Fern measurement: [`probe-expected/boolean-schema-true/`](openapi-surface/probe-expected/boolean-schema-true/). **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `components-links` | 2 | 4 | discards + supply | probed directly: a response Link that is a `$ref` to a `components.links` entry emits nothing — the component's name, description, `requestBody` and `server` all reach zero bytes, and no corpus document declares `components.links` at all. 2 eligible of 4 verified, short of a primary plus two backups. Measured in [Round 4](#round-4--links-and-encoding) |
| `components-pathItems` | 6 | 7 | discards | `components.pathItems` reaches the SDK only through a Path Item `$ref`, which Fern discards; the one candidate that loses nothing witnesses the *declaration* alone Contract A measurement: **Committed Fern measurement:** [`components-pathItems`](openapi-surface/probe-expected/components-pathItems/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `const-boolean` | 13 | 13 | discards | measured on two of its own candidate specifications, both generating at exit 0: `omersiar/ript` emits `has_more: bool` for `{type: boolean, const: false}`, and `MarkiNote` emits `success: typing.Optional[bool] = None` for `{const: true, default: true, type: boolean}` — the `default` is dropped with the `const`, so the client can construct the flag `False`. A probe supplies the control: a `type: string` `const` in the same document becomes the single-member `StrEnum` `tamoss` (row 69) pins, while the boolean one becomes a bare `bool`. No corpus document declares a boolean `const` at all. Measured in [Round 4](#round-4--schema-shapes) Committed Fern measurement: [`probe-expected/const-boolean/`](openapi-surface/probe-expected/const-boolean/). **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `const-integer` | 7 | 8 | discards | as `const-boolean`, on three candidate specifications that all generate at exit 0: `omersiar/ript` emits `count: int`, `total: int` and `page: int` for `const` 0, 0 and 1 — indistinguishable from the `limit: int` beside them, which declares `minimum: 1` instead — and `MarkiNote` and `tltv-org/protocol` each emit a bare `int` for their own integer `const`. No corpus document declares an integer `const` at all. Measured in [Round 4](#round-4--schema-shapes) Committed Fern measurement: [`probe-expected/const-integer/`](openapi-surface/probe-expected/const-integer/). **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `cookie-array` | 0 | 3 | discards + supply | cookie parameters are dropped from the client entirely; and 0 eligible of 3 verified — 3× licence untiered; committed Fern measurement: [`cookie-array`](openapi-surface/probe-expected/cookie-array/) |
| `cookie-object` | 1 | 6 | discards + supply | as `cookie-array`; 1 eligible of 6 verified — 5× licence untiered; committed Fern measurement: [`cookie-object`](openapi-surface/probe-expected/cookie-object/) |
| `cookie-parameter` | 7 | 7 | discards | cookie parameters are dropped from the client entirely; the warning does not fail `fern check` |
| `cycle-via-additionalProperties` | 3 | 3 | implements | probed directly: a map of self emits `from __future__ import annotations`, `typing.Optional[typing.Dict[str, "Field"]]` and a trailing `update_forward_refs(Field)` — three bytes that derive from the cycle and nothing else. Confirmed on all three candidate specifications, which generate at exit 0 and each emit the same three artifacts on their own cycle. Recursion through `properties`/`items` is densely pinned already (335 golden files call `update_forward_refs`), but no golden emits a forward-referenced *map*, so this is not registered anywhere. **REGISTRABLE** — candidate set in [Round 4](#round-4--schema-shapes) |
| `deepObject-real-object` | 5 | 5 | **coincidence** | `query_encoder.py` flattens *every* dict-valued query parameter to `key[subkey]=value` unconditionally, and `form`, `pipeDelimited` and `deepObject` objects emit byte-identical code. A golden would pin the default, not style handling |
| `encoding-explode-or-allowReserved` | 3 | 3 | refuses (multipart object `explode`) / ignores (list `explode`, `allowReserved`) | probed directly, and the two fields do not behave alike. `explode: true` on a **non-list multipart part** is refused at check time: `fern check` **exit 1**, `meta is exploded and must be a list`. In the other six configurations — `explode` true and false on a list part, `allowReserved` on either, and `explode: true` on a form-urlencoded map part — the emitted method is byte-identical to a no-encoding control. `fern generate` **exits 0** even on the refused document, emitting that same identical code. Measured in [Round 4](#round-4--links-and-encoding) Contract A pairs: **Committed Fern measurement:** [`encoding-explode`](openapi-surface/probe-expected/encoding-explode/) and **Committed Fern measurement:** [`encoding-allow-reserved`](openapi-surface/probe-expected/encoding-allow-reserved/), both measured at Fern CLI 5.216.0 / Python SDK 5.42.0. The non-list multipart refusal remains without a separate Contract A key or artifact and is not gate-settled. |
| `encoding-object` | 4 | 6 | implements (`contentType`) / discards (`headers`) | the object's two fields differ. `free5gc-pdu-session` (row 73) declares 99 Encoding objects; its golden emits `default_content_type="application/vnd.3gpp.5gnas"` from one of them — the only shape Round 4 found Fern handles — while the 58 per-part `Content-Id` headers reach zero bytes. No fixture is proposed because the shape is already registered, at `CORPUS.md` rows 73 and 76, both byte-matching. Measured in [Round 4](#round-4--links-and-encoding) |
| `enum-member-float` | 2 | 2 | discards + supply | Fern accepts the schema and silently strips the enum, emitting `Kind = float` with no members; and only 2 eligible, pool exhausted Committed Fern measurement: [`probe-expected/enum-member-float/`](openapi-surface/probe-expected/enum-member-float/). |
| `enum-member-object` | 1 | 1 | discards + supply | as above, emitting `Kind = typing.Dict[str, typing.Any]`; only 1 eligible, pool exhausted Committed Fern measurement: [`probe-expected/enum-member-object/`](openapi-surface/probe-expected/enum-member-object/). |
| `explode-true-simple-header` | 0 | 0 | ignores | `fern check` and `fern generate` both exit 0; the committed control proves `explode` reaches no generated byte. This pinned measurement supersedes the earlier prose refusal verdict; no real-world candidate was carried end to end. Committed Fern measurement: [`explode-true-simple-header`](openapi-surface/probe-expected/explode-true-simple-header/) |
| `explode-true-simple-path` | 4 | 4 | ignores | the parameter is emitted but `explode` is ignored entirely on a simple-style path parameter; committed Fern measurement: [`explode-true-simple-path`](openapi-surface/probe-expected/explode-true-simple-path/) |
| `extension-callback` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-callback`](openapi-surface/probe-expected/extension-callback/) and [`extension-callback-control`](openapi-surface/probe-expected/extension-callback-control/); the two complete SDK trees agree byte for byte. |
| `extension-components` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-components`](openapi-surface/probe-expected/extension-components/) and [`extension-components-control`](openapi-surface/probe-expected/extension-components-control/); the two complete SDK trees agree byte for byte. **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/oas31-extensions.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `extension-discriminator` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-discriminator`](openapi-surface/probe-expected/extension-discriminator/) and [`extension-discriminator-control`](openapi-surface/probe-expected/extension-discriminator-control/); the two complete SDK trees agree byte for byte. |
| `extension-encoding` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-encoding`](openapi-surface/probe-expected/extension-encoding/) and [`extension-encoding-control`](openapi-surface/probe-expected/extension-encoding-control/); the two complete SDK trees agree byte for byte. |
| `extension-example` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-example`](openapi-surface/probe-expected/extension-example/) and [`extension-example-control`](openapi-surface/probe-expected/extension-example-control/); the two complete SDK trees agree byte for byte. **Region row `golden` since the 2026-09-28 walk:** 2 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/oas31-extensions.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `extension-external-docs` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-external-docs`](openapi-surface/probe-expected/extension-external-docs/) and [`extension-external-docs-control`](openapi-surface/probe-expected/extension-external-docs-control/); the two complete SDK trees agree byte for byte. |
| `extension-header` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-header`](openapi-surface/probe-expected/extension-header/) and [`extension-header-control`](openapi-surface/probe-expected/extension-header-control/); the two complete SDK trees agree byte for byte. |
| `extension-license` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-license`](openapi-surface/probe-expected/extension-license/) and [`extension-license-control`](openapi-surface/probe-expected/extension-license-control/); the two complete SDK trees agree byte for byte. |
| `extension-link` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-link`](openapi-surface/probe-expected/extension-link/) and [`extension-link-control`](openapi-surface/probe-expected/extension-link-control/); the two complete SDK trees agree byte for byte. |
| `extension-media-type` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-media-type`](openapi-surface/probe-expected/extension-media-type/) and [`extension-media-type-control`](openapi-surface/probe-expected/extension-media-type-control/); the two complete SDK trees agree byte for byte. **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape (the walk's second, corpus row 224, is withdrawn), so [its row](openapi-surface/oas31-extensions.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `extension-oauth-flow` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-oauth-flow`](openapi-surface/probe-expected/extension-oauth-flow/) and [`extension-oauth-flow-control`](openapi-surface/probe-expected/extension-oauth-flow-control/); the two complete SDK trees agree byte for byte. |
| `extension-oauth-flows` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-oauth-flows`](openapi-surface/probe-expected/extension-oauth-flows/) and [`extension-oauth-flows-control`](openapi-surface/probe-expected/extension-oauth-flows-control/); the two complete SDK trees agree byte for byte. |
| `extension-request-body` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-request-body`](openapi-surface/probe-expected/extension-request-body/) and [`extension-request-body-control`](openapi-surface/probe-expected/extension-request-body-control/); the two complete SDK trees agree byte for byte. **Region row `golden` since the 2026-09-28 walk:** 3 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/oas31-extensions.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `extension-responses` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-responses`](openapi-surface/probe-expected/extension-responses/) and [`extension-responses-control`](openapi-surface/probe-expected/extension-responses-control/); the two complete SDK trees agree byte for byte. |
| `extension-server-variable` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-server-variable`](openapi-surface/probe-expected/extension-server-variable/) and [`extension-server-variable-control`](openapi-surface/probe-expected/extension-server-variable-control/); the two complete SDK trees agree byte for byte. |
| `extension-server` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-server`](openapi-surface/probe-expected/extension-server/) and [`extension-server-control`](openapi-surface/probe-expected/extension-server-control/); the two complete SDK trees agree byte for byte. **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/oas31-extensions.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `extension-xml` | 0 | 0 | ignores | Contract A differential measurement at Fern CLI 5.216.0 / Python SDK 5.42.0: **Committed Fern measurement:** [`extension-xml`](openapi-surface/probe-expected/extension-xml/) and [`extension-xml-control`](openapi-surface/probe-expected/extension-xml-control/); the two complete SDK trees agree byte for byte. |
| `header-array` | 0 | 0 | refuses | `fern check` refuses the probe's array-typed header, exit 1, because its one operation makes it a promoted client field and it is optional with no string `default`; re-measured for issue #353, Fern generates the same inline string items as a method argument (on a subset of operations), as a required promoted field, and with a string `default` (the `list-default-not-array` header control), and Komga's registered golden generates a method `Accept` header with referenced object items; committed Fern measurement: [`header-array`](openapi-surface/probe-expected/header-array.fern-refusal.txt) |
| `header-object` | 0 | 0 | crashes | `fern generate` crashes on the probe's inline object header with properties and an internal `KeyError`; Short.io's registered golden accepts bare `schema: "object"` headers, so the refusal applies only to the measured subtype; committed Fern measurement: [`header-object`](openapi-surface/probe-expected/header-object.fern-refusal.txt) |
| `http-digest` | 0 | 4 | discards + licence | the importer drops the scheme outright; and 0 eligible of 4 verified — 3× the specification declares CC BY-NC-SA 3.0 US, 1× licence tier Q Contract A measurement: **Committed Fern measurement:** [`http-digest`](openapi-surface/probe-expected/http-digest/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `label-array-or-object` | 0 | 3 | discards + licence | Fern discards the `label` style and renders `str(list)` into the path segment; 0 eligible of 3 verified — 3× licence untiered; committed Fern measurement: [`label-array-or-object`](openapi-surface/probe-expected/label-array-or-object/) |
| `link-description` | 5 | 9 | discards | probed directly: a Link `description` reaches no docstring, no `reference.md` entry and no byte of the SDK; the generated tree holds no occurrence of `link` in any case at all. No corpus document declares the field, so this rests on the probe. Measured in [Round 4](#round-4--links-and-encoding) Contract A measurement: **Committed Fern measurement:** [`link-description`](openapi-surface/probe-expected/link-description/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `link-requestBody` | 2 | 3 | discards + supply | probed directly: a Link `requestBody` expression emits nothing — the target operation's generated method takes only its path parameter. No corpus document declares the field. 2 eligible of 3 verified, short of a primary plus two backups. Measured in [Round 4](#round-4--links-and-encoding) Contract A measurement: **Committed Fern measurement:** [`link-requestBody`](openapi-surface/probe-expected/link-requestBody/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `link-server` | 1 | 3 | discards + supply | probed directly: a Link `server` reaches neither the environment enum — which keeps the root URL alone — nor any call site. No corpus document declares the field. 1 eligible of 3 verified, so the pool holds one real-world witness where three are needed. Measured in [Round 4](#round-4--links-and-encoding) Contract A measurement: **Committed Fern measurement:** [`link-server`](openapi-surface/probe-expected/link-server/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `matrix-array` | 0 | 4 | discards + licence | Fern discards the `matrix` style and renders `str(list)` into the path segment; 0 eligible of 4 verified — 4× licence untiered; committed Fern measurement: [`matrix-array`](openapi-surface/probe-expected/matrix-array/) |
| `matrix-object` | 0 | 0 | discards | Fern discards the `matrix` style; no candidate carried end to end at all; committed Fern measurement: [`matrix-object`](openapi-surface/probe-expected/matrix-object/) |
| `mutualTLS` | 2 | 6 | discards + supply | the importer drops the scheme outright; 2 eligible of 6 verified — 2× tier Q, 2× untiered |
| `nesting-depth-ge-15` | 6 | 6 | implements | `openbanking.org.uk-account-info-openapi` (row 58) reaches inline depth 19 with 91 schema nodes at depth ≥ 15, and its golden emits a fully populated model for the deepest of them, named by concatenating all eighteen path segments — no truncation, no `typing.Any`, no depth limit. No fixture is proposed because the shape is already registered, at `CORPUS.md` row 58, byte-matching. Measured in [Round 4](#round-4--schema-shapes) |
| `nonascii-info-title` | 5 | 5 | ignores | probed directly: `info.title: 推奨データセット` is accepted and never reaches an identifier, so nothing emitted derives from it; committed Fern measurement: [`nonascii-info-title`](openapi-surface/probe-expected/nonascii-info-title/) **Region row `golden` at the 2026-10-05 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/document-paths.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `nonascii-operationId` | 1 | 1 | crashes + supply | the generator emits invalid Python for a genuinely non-ASCII operationId; the one surviving candidate carries a Latin-1 accented one that folds, so it does not carry the shape; committed Fern measurement: [`nonascii-operationId`](openapi-surface/probe-expected/nonascii-operationId.fern-refusal.txt) |
| `normalization-collision` | 4 | 5 | discards | Fern does not resolve the collision, it loses one side of it. `openbanking.org.uk-account-info-openapi` (row 58) declares `OBRate1_0` (`type: number`) and `OB_Rate1_0` (`type: string`); the golden emits one module, `ObRate10 = str`, and silently retypes every reference to the `number` schema. `amazonaws.com-cloudformation` (row 51) is a second witness, collapsing `RoleArn` and `RoleARN` into one `role_arn.py`. Both documents are registered and byte-matching, so crozier already reproduces the loss. Measured in [Round 4](#round-4--schema-shapes) |
| `oauth2-implicit` | 0 | 7 | supply | no eligible candidate carries the screen's verdict that Fern selected the flow; 0 eligible of 7 verified — 4× untiered, 3× tier Q |
| `oauth2-password` | 5 | 6 | supply | only two eligible candidates carry the screen's verdict that Fern *selected* the password flow; the others show Fern selecting a different scheme from the same document |
| `operation-security-alternatives` | 2 | 5 | ignores + supply | Fern collapses declared alternatives to a single credential — the first supported scheme — so the alternatives are not represented; 2 eligible of 5 verified — 2× tier Q, 1× OGC license |
| `options-operation` | 3 | 6 | discards | Fern emits no client method for `options` |
| `param-content-cookie` | 0 | 0 | discards | cookie parameters are dropped from the client entirely; no candidate carried end to end at all; committed Fern measurement: [`param-content-cookie`](openapi-surface/probe-expected/param-content-cookie/) |
| `param-content-path` | 0 | 0 | discards | Fern collapses a `content:`-typed parameter to a bare `str`, losing the declared object; no candidate carried end to end at all; committed Fern measurement: [`param-content-path`](openapi-surface/probe-expected/param-content-path/) |
| `pathitem-ref` | 7 | 7 | implements | The earlier single-file screens lost relative references because their targets were absent. Fern CLI 5.163.1 with fern-python-sdk 5.41.3 accepts Raybot's complete pinned tree and emits clients from its 23 sibling Path Items: `/version` becomes `src/fern/version/client.py` and `/health` becomes `src/fern/health/client.py`. Corpus row 140 byte-matches. The old remote-URL observation remains a separate resolving form. |
| `pipeDelimited-array` | 7 | 7 | discards | Fern discards the declared style: the array emits as an httpx repeated key, `"probeParam": probe_param`, not pipe-joined; committed Fern measurement: [`pipeDelimited-array`](openapi-surface/probe-expected/pipeDelimited-array/) |
| `pipeDelimited-object` | 1 | 7 | discards + supply | Fern discards the declared style; object query parameters are flattened regardless of it; 1 eligible of 7 verified — 6× licence untiered; committed Fern measurement: [`pipeDelimited-object`](openapi-surface/probe-expected/pipeDelimited-object/) |
| `range-1XX` | 1 | 6 | discards + supply | a ranged response yields no error class at all; the operation falls through to `ApiError`; 1 eligible of 6 verified — 5× licence untiered Contract A measurement: **Committed Fern measurement:** [`range-1XX`](openapi-surface/probe-expected/range-1XX/), Fern CLI 5.216.0 and Python SDK 5.42.0. |
| `range-3XX` | 3 | 5 | discards | a ranged response yields no error class at all Contract A measurement: **Committed Fern measurement:** [`range-3XX`](openapi-surface/probe-expected/range-3XX/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `range-4XX` | 5 | 6 | measured | Fern implements the shape: a ranged response is imported as its own error class, `ClientRequestError`, taking an optional `status_code` and raised for the whole range (it yielded no error class at the earlier pair, CLI 5.67.1 with fern-python-sdk 5.20.0). Contract A measurement: **Committed Fern measurement:** [`range-4XX`](openapi-surface/probe-expected/range-4XX/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `range-5XX` | 4 | 4 | measured | Fern implements the shape: a ranged response is imported as its own error class, `ServerError`, taking an optional `status_code` and raised for the whole range (it yielded no error class at the earlier pair, CLI 5.67.1 with fern-python-sdk 5.20.0). Contract A measurement: **Committed Fern measurement:** [`range-5XX`](openapi-surface/probe-expected/range-5XX/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `relative-file-ref` | 2 | 2 | implements | Fern CLI 5.163.1 with fern-python-sdk 5.41.3 generates from a relative-file Path Item when its target is present: Raybot corpus row 140 pins `openapi.yml` and all 35 sibling documents at one revision; its `/version` → `paths/version.yml` reference yields `src/fern/version/client.py` and `/health` → `paths/health.yml` yields `src/fern/health/client.py`. Both byte-match crozier in the committed golden. The earlier two eligible documents were fetched alone, so their missing targets explain their endpoint-free output rather than a discard of a resolvable reference. |
| `server-description-multiword` | 15 | 16 | discards | a multi-word server description reaches no identifier: all 18 goldens whose first root server carries one emit `DEFAULT`, while the four whose description is the single word `Production` emit `PRODUCTION`. Measured in [Round 4](#round-4--servers-and-xml); committed Fern measurement: [`server-description-multiword`](openapi-surface/probe-expected/server-description-multiword/) **Region row `golden` since the 2026-09-28 walk:** 71 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/document-paths.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `servers-multiple-path-or-operation` | 2 | 5 | discards | a Path Item or Operation `servers` block emits nothing: `apideck.com-file-storage` declares five operation-level servers on a *different* host and its golden routes every one through the single root base URL. Measured in [Round 4](#round-4--servers-and-xml) |
| `servers-three-levels` | 1 | 5 | discards | probed directly: with a root, a Path Item and an Operation server in one document, `fern check` and `fern generate` both exit 0 and only the root URL is emitted. Measured in [Round 4](#round-4--servers-and-xml); committed Fern measurement: [`servers-three-levels`](openapi-surface/probe-expected/servers-three-levels/) |
| `spaceDelimited-object` | 0 | 6 | discards + licence | Fern discards the declared style; object query parameters are flattened regardless of it; 0 eligible of 6 verified — 6× licence untiered; committed Fern measurement: [`spaceDelimited-object`](openapi-surface/probe-expected/spaceDelimited-object/) |
| `trace-operation` | 2 | 5 | discards + supply | Fern emits no client method for `trace`; 2 eligible of 5 verified — 3× licence tier Q; committed Fern measurement: [`trace-operation`](openapi-surface/probe-expected/trace-operation/) |
| `type-array-multi-nonnull` | 8 | 8 | implements | probed directly: `type: [string, integer]` emits `typing.Union[str, int]`, and the members track the declared list — `[boolean, number]` gives `typing.Union[bool, float]`, `[string, integer, boolean]` gives `typing.Union[str, int, bool]`, so no unconditional default can account for it. Confirmed at the use sites of all three candidate specifications, which generate at exit 0 — `wildfire-robotics`'s five-member `[string, number, integer, boolean, null]` emits `typing.Dict[str, typing.Optional[ReadModelSummaryValue]]` with `ReadModelSummaryValue = typing.Union[str, float, int, bool]`, representing every declared member. Before this round registered one, the `typing.Union[...]` occurrences in the goldens all arose from `oneOf`/`anyOf`, and every one of the corpus's 498 `type` arrays had a single non-null member. **REGISTRABLE** — candidate set in [Round 4](#round-4--schema-shapes); registered as `CORPUS.md` row 93 |
| `x-fern-or-crozier-ignore` | 2 | 4 | supply | two of its four verified candidates are the AssemblyAI specification `CORPUS.md` records REJECTED, leaving two eligible |
| `xml-request` | 18 | 20 | discards | probed directly: a **required** `application/xml` request body is dropped whole — the method takes no body argument and the call site sends none. No committed golden declares `application/xml`, so this rests on the probe. Measured in [Round 4](#round-4--servers-and-xml) Contract A measurement: **Committed Fern measurement:** [`xml-request`](openapi-surface/probe-expected/xml-request/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 4 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |
| `xml-response` | 20 | 24 | discards | probed directly: an `application/xml` response schema is dropped whole — the method returns `HttpResponse[None]` and never parses the body. No committed golden declares `application/xml`, so this rests on the probe. Measured in [Round 4](#round-4--servers-and-xml) Contract A measurement: **Committed Fern measurement:** [`xml-response`](openapi-surface/probe-expected/xml-response/), Fern CLI 5.216.0 and Python SDK 5.42.0. **Region row `golden` since the 2026-09-28 walk:** 5 golden-bearing registered sources now declare the shape, so [its row](openapi-surface/bodies-media.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |

### Historical APIs.guru probe corroboration

The Round 7 probes and generated expectations remain as non-settling corroboration
of Fern behavior. Their input was only the historical one-source
[`apis-guru-gap-witnesses.tsv`](openapi-surface/apis-guru-gap-witnesses.tsv): it
may establish an APIs.guru answer or candidate, but its `none-found` cells are not
the outcome of the required seven-source search and settle no row.

### The eight HTTP statuses left unpinned

The rule is applied **per status rather than per document**: a status is pinned
only when three eligible witnesses each emit that same exception name for it, so a
row claiming several statuses has to be backed for every one of them separately.
Two rows this round registers name their backups per status, because no single
document witnesses both statuses they claim.

**428 is the one to read twice.** Issue #148 reasoned from RFC 6585 that
`PreconditionError` was likely wrong; the screens measured that it is exactly what
Fern emits; and it still cannot be pinned, because only two eligible witnesses
exist in the whole pool. Both halves are true — the name is correct, and no fixture
holds it.

| status | eligible | verified | class Fern emits | why no fixture was proposed |
|---|---:|---:|---|---|
| 407 | 0 | 0 | `ProxyAuthenticationRequiredError` (probe) | **zero pool documents declare it anywhere** in the eligible pool of 4,864. Probed directly, Fern generates it correctly — a corpus supply limit, not a Fern one |
| 414 | 0 | 1 | `UriTooLongError` | 0 eligible witnesses of 1 verified — short of a primary plus two backups |
| 417 | 2 | 2 | `ExpectationFailedError` | 2 eligible witnesses of 2 verified — short of a primary plus two backups |
| 418 | 1 | 4 | `ImATeapotError` | 1 eligible witness of 4 verified — short of a primary plus two backups |
| 421 | 0 | 0 | `MisdirectedRequestError` (probe) | **zero pool documents declare it anywhere** in the eligible pool of 4,864. Probed directly, Fern generates it correctly — a corpus supply limit, not a Fern one |
| 425 | 1 | 1 | `TooEarlyError` | 1 eligible witness of 1 verified — short of a primary plus two backups |
| 428 | 2 | 2 | `PreconditionError` | 2 eligible witnesses of 2 verified — short of a primary plus two backups |
| 431 | 1 | 1 | `RequestHeaderFieldsTooLargeError` | 1 eligible witness of 1 verified — short of a primary plus two backups |

In every row above the class name itself is **not** in doubt — it was measured
against Fern's output and matches crozier's table. What is missing is a
redistributable witness set to pin it.

### Unreachable schema positions

These three schema positions have no generated Python SDK representation. Each
probe and its control differ only in the named feature; Fern CLI 5.163.1 and
`fernapi/fern-python-sdk` 5.41.3 accept and generate both, and the complete
comment-stripped trees are byte-identical. The manifest records and gates both
trees, with crozier compared against each.

| key | verdict | committed Fern measurement |
|---|---|---|
| `format-assertion-vocabulary` | ignores | [`format-assertion-vocabulary/`](openapi-surface/probe-expected/format-assertion-vocabulary/) and [`format-assertion-vocabulary-control/`](openapi-surface/probe-expected/format-assertion-vocabulary-control/) |
| `xml-prefix` | ignores | [`xml-prefix/`](openapi-surface/probe-expected/xml-prefix/) and [`xml-prefix-control/`](openapi-surface/probe-expected/xml-prefix-control/) |
| `xml-wrapped` | ignores | [`xml-wrapped/`](openapi-surface/probe-expected/xml-wrapped/) and [`xml-wrapped-control/`](openapi-surface/probe-expected/xml-wrapped-control/) **Region row `golden` since the 2026-09-28 walk:** 1 golden-bearing registered source now declares the shape, so [its row](openapi-surface/schemas.md) settles on byte-matching goldens and this measurement is kept as a cross-reference. |

## Arms only a refused document reaches

Five unreached handling sites of `golden` rows are ones a
[hand-written fixture](openapi-surface/handwritten/AGENTS.md) cannot cover,
because every document found to reach them is one Fern refuses, and a document
Fern refuses has no tree to byte-match. Each arm's six-source search reads
`exhausted` ([the unreached-arm table](openapi-surface-coverage.md#every-unreached-arm-and-its-search-verdict)).
Each record below rests on a committed pair under
[`openapi-surface/probes/`](openapi-surface/probes/): a minimal document, and a
control that differs from it on one line, the one that removes the shape the arm
requires. Fern CLI 5.67.1 with `fernapi/fern-python-sdk` 5.20.0 ran `fern check`
and then `fern generate --local --preview` on each (not re-run at the certified
pair, CLI 5.163.1 with fern-python-sdk 5.41.3), in a workspace built under
`mktemp -d` the way [`probes/AGENTS.md`](openapi-surface/probes/AGENTS.md#re-running-one)
prescribes. crozier's reach was measured with the instrumented build of commit
`63c6be58754e`, the build `just handwritten-reach` uses, with one run per
document scoped the way `tools/surface-census/handwritten-fixtures.py measure` scopes a
fixture. On every minimal document that run executes the arm (1 of its 1
region). On every control it executes none of it.

The arms fall in two classes of the
[refusal registry](fern-refusals/README.md), both decided `refuse`. The three
enum arms' documents print `enum-name-unsuitable`'s diagnostic verbatim. On
both recursion documents, crozier refuses with `generator-lint-failure` and
names `type Node property "-"`, with or without `--fern-strict`.

| key | arm | minimal document | Fern on it | control | Fern on the control |
|---|---|---|---|---|---|
| `enum-leading-zero-member` | `src/naming.rs::enum_words[if leads_with_zero_led_digits \{]` | [`enum-leading-zero-member-refused.yml`](openapi-surface/probes/enum-leading-zero-member-refused.yml), member `_01_00_AM` | `check` and `generate` exit 1: `Enum name 0100Am for value _01_00_AM is not suitable for code generation. It must start with a letter and only contain letters, numbers, and underscores.` | [`…-refused-control.yml`](openapi-surface/probes/enum-leading-zero-member-refused-control.yml), member `01_00_AM` | both exit 0; the member is `ONE00AM` |
| `enum-leading-digit-identifier` | `src/naming.rs::finalize_enum_ident[if name.starts_with]` | [`enum-leading-digit-identifier-refused.yml`](openapi-surface/probes/enum-leading-digit-identifier-refused.yml), member `_10000` | `check` and `generate` exit 1: `Enum name 10000 for value _10000 is not suitable for code generation. …` | [`…-refused-control.yml`](openapi-surface/probes/enum-leading-digit-identifier-refused-control.yml), member `10000` | both exit 0; `SlotStart = str` |
| `enum-empty-identifier-member` | `src/naming.rs::finalize_enum_ident[if name.is_empty\(\) \{]` | [`enum-empty-identifier-member-refused.yml`](openapi-surface/probes/enum-empty-identifier-member-refused.yml), member `#` | `check` and `generate` exit 1: `Enum name  for value # is not suitable for code generation. …` | [`…-refused-control.yml`](openapi-surface/probes/enum-empty-identifier-member-refused-control.yml), member `#a` | both exit 0; the member is `A` |
| `recursive-graph` | `src/ir.rs::Builder::add_object[if !self\.building_types\.insert]` | [`recursive-graph-refused.yml`](openapi-surface/probes/recursive-graph-refused.yml), `Node`'s inline-object property `"-"` holding a `$ref` back to `Node` | `check` exits 0; `generate` exits 1: `Container execution failed: Container exited with code 1.`, after the generator's `ruff check` reports `src/fern/types/node.py:12:5: SyntaxError: Expected a statement` on the field Fern wrote as `: typing_extensions.Annotated[typing.Optional["Node"], FieldMetadata(alias="-"), …]` | [`…-refused-control.yml`](openapi-surface/probes/recursive-graph-refused-control.yml), the property named `x` | both exit 0 |
| `mutually-recursive-graph` | `src/ir.rs::Builder::add_object[if !self\.building_types\.insert]` | [`mutually-recursive-graph-refused.yml`](openapi-surface/probes/mutually-recursive-graph-refused.yml), the same property closing a `Node` → `Peer` → `Node` cycle | as `recursive-graph`, at `node.py:13:5` | [`…-refused-control.yml`](openapi-surface/probes/mutually-recursive-graph-refused-control.yml), the property named `x` | both exit 0 |

**The enum arms** fall in one class: Fern refuses an enum member whose derived
name does not start with a letter. `_01_00_AM` also executes
`enum-leading-digit-identifier`'s arm, since its name keeps the digit run. Fern's
refusal is wider than either arm. `_1_00_AM`, whose first run is not zero-led,
is refused the same way (`Enum name 100Am …`) without executing
`enum-leading-zero-member`'s arm, which is why that pair's control removes the
underscore rather than the zero. The `01_00_AM` control is also where commit
`35afbf97a` repaired crozier, which named the member `ONE_00_AM` where Fern names
it `ONE00AM`. That repair narrowed the arm to a zero-led run the value does not
start with, and only such a value's name leads with a digit.

**The recursion guard** is not reached through recursion. `add_object` re-enters
the type it is building when an inline object's hoisted name,
`{Owner}{Property}`, equals its owner's, which happens when the property's name
has no identifier characters (`"-"`, `"_"` and `"$"` all do it). The cycle in
each minimal document is the row's shape, carried so the record stands on that
row's own declaration. Removing it does not stop the arm from executing. Fern
derives the same empty name, writes it as an empty field name, and its
generator's own `ruff check` fails. crozier also exits 1 on these two documents,
refusing them as `generator-lint-failure` from the IR the guard runs in, so the
guard has run first.

## New limitations at the certified pair

These document-level exceptions were measured at CLI 5.163.1 and Python SDK
5.41.3. They add to the retained historical measurements above. Each linked
evaluation validates the OpenAPI document, generates in both modes, builds and
installs the strict SDK wheel, and imports every generated Python module.
Each document below is listed because its refusal is a limitation of Fern's. An
example that Fern reports as contradicting its own schema is a fault of the
document, and crozier refuses it. This records generation soundness, not
byte parity or correctness of every example in the SDK.

| document SHA-256 | Fern limitation and crozier outcome | strict SDK evaluation |
|---|---|---|
| `0ceee3870e41b0bfb0d72172b352d6a12e5dfdfc8dd4e3f2ec28a380d3e33470` | camptocamp: valid OpenAPI; Fern refuses an optional GeoJSON object as a query parameter (`optional<root.GeometryGeoJson> is not a valid type for a query parameter`). Crozier generates in both modes. The document also holds one wrong example, text on the number `storageCrsCoordinateEpoch`, which Fern does not report. | [SDK evidence](openapi-surface/fern-refusals/limitations/0ceee3870e41b0bfb0d72172b352d6a12e5dfdfc8dd4e3f2ec28a380d3e33470.json) |
| `68532ae0fec4c3f1d5db0d88a3f6f77df1a5a0be439c05969aa2f18a77daffa6` | pangea: valid OpenAPI; Fern splits the document into files and declares one type twice (`PangeaResponseStatus is already declared in audit.yml`). Crozier generates in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/68532ae0fec4c3f1d5db0d88a3f6f77df1a5a0be439c05969aa2f18a77daffa6.json) |
| `7fa75eeafef9f358e62452d7f5663b228422274f9b16262de141ec8caa761ff2` | pyroscope: valid OpenAPI; Fern refuses an example it made up itself, the name of a number header as its value (`Expected example to be a double. Example is: "Connect-Timeout-Ms"`). Crozier generates in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/7fa75eeafef9f358e62452d7f5663b228422274f9b16262de141ec8caa761ff2.json) |
| `981dd0a3479197032c4ebd98b040f6a53d4b6878d008a3a83518fb1f7fc5e269` | braille-dev's integrations document, measured at CLI 5.216.0 and Python SDK 5.42.0 (#991): valid OpenAPI; Fern names components `TaxCode` and `Tax_Code` alike and validates its response example of the earlier against the later, refusing `Example is missing required property`. Crozier gives each component its own class and generates in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/981dd0a3479197032c4ebd98b040f6a53d4b6878d008a3a83518fb1f7fc5e269.json) |

The documents below are downloaded specs, measured at CLI 5.216.0 and Python SDK
5.42.0: Fern's stored generation refuses each, and the fault is Fern's alone.

| document SHA-256 | Fern limitation and crozier outcome | strict SDK evaluation |
|---|---|---|
| `06de078dacb55166170dd0b55f630988691ba04eb8fd0291acf6373cde8e5e4f` | Confluent byok/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `ByokV1KeyApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/06de078dacb55166170dd0b55f630988691ba04eb8fd0291acf6373cde8e5e4f.json) |
| `1235a223bbc099774593de95251550a12ef6ebd12c6cbc34890a8c81cdc3487b` | InfluxDB 2 client: a body union's member is a component Fern does not declare (`Type Query is not defined`). Crozier writes the member's fields into its variant of the union. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/1235a223bbc099774593de95251550a12ef6ebd12c6cbc34890a8c81cdc3487b.json) |
| `1a62f00fe1755725b39d27f52ccae6e953844091f2a306a434fecfb71349806e` | Statistics Norway statreg: Fern refuses the path parameter `shortname` beside the body grandparent's property of that name (`Multiple request properties have the name shortname`). Crozier takes both, as `shortname_` and `shortname`, and sends each to its own place. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/1a62f00fe1755725b39d27f52ccae6e953844091f2a306a434fecfb71349806e.json) |
| `243acd21a39894a3c2152054543ad16742f2c092757a4bec0ede3c79f63e89bb` | Hashgraph Guardian: Fern names `VcDocumentDTO` and `VCDocumentDTO` alike and checks an example of one against the other, refusing `Expected example to be a map`. Crozier gives each its own class. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/243acd21a39894a3c2152054543ad16742f2c092757a4bec0ede3c79f63e89bb.json) |
| `318c0fb8039578ed92a1546d128584745c03b1fcd02c1c536ae0769d0d9af1d2` | Confluent Flink SQL: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `SqlV1AgentApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/318c0fb8039578ed92a1546d128584745c03b1fcd02c1c536ae0769d0d9af1d2.json) |
| `352f9decebbea1fb0a8e50b3c4b63e7fae5f1fadabbfc255ad0b3744095352c3` | Confluent networking-privatelink/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `NetworkingV1PrivateLinkAttachmentApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/352f9decebbea1fb0a8e50b3c4b63e7fae5f1fadabbfc255ad0b3744095352c3.json) |
| `4ba51d73de4e5f8a0df9058555fe4d22e794e0ee02b85c4483e54cbcd8e47188` | Confluent Flink artifacts (vscode): Fern lays a component a tag's body or response restates out again in the tag's file and refuses `ArtifactV1FlinkArtifactApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/4ba51d73de4e5f8a0df9058555fe4d22e794e0ee02b85c4483e54cbcd8e47188.json) |
| `69baa70a0479df4720adb74362f345e9fc6fb2007ac02dc40c71ea6e8061877f` | HDF Group HSDS: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `CreateObjectRequestLink is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/69baa70a0479df4720adb74362f345e9fc6fb2007ac02dc40c71ea6e8061877f.json) |
| `6b244ffccd0898580f3734704d7383ab78d3334428473bce792b26a895d54f07` | Confluent connect-custom-plugin/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `ConnectV1CustomConnectorPluginApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/6b244ffccd0898580f3734704d7383ab78d3334428473bce792b26a895d54f07.json) |
| `7bec3574e88c5a48054bf674c336ffe78a51e1928e6148327cc5a464e740c72c` | Confluent cdx/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `CdxV1ProviderShareApiVersion is already declared`. Crozier points both uses at the one root type. The evaluation first failed: crozier dropped `cdx.v1.OptIn`, a body the tag's response classes extend, and now declares it. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/7bec3574e88c5a48054bf674c336ffe78a51e1928e6148327cc5a464e740c72c.json) |
| `7cf68356a2947e68177da6b32536e0879f75507d3f787280b38a5a6c02090f95` | Doga: one operation's `operationId` is `""`, a unique string, for which Fern writes `def (self` and fails its own `ruff check`. Crozier names the method `_`, as for CalorieNinjas (corpus row 35). Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/7cf68356a2947e68177da6b32536e0879f75507d3f787280b38a5a6c02090f95.json) |
| `80ee51b76abe17fc1afcd3c5447b909bc9d11c3186aefc0277a80f2462540a5d` | Confluent networking-access-point/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `NetworkingV1AccessPointApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/80ee51b76abe17fc1afcd3c5447b909bc9d11c3186aefc0277a80f2462540a5d.json) |
| `89317a5fa1ac1c252c055d9d8db2e28a6cf0183e406dd9cf67ec8a4c03a1cccb` | Confluent cmk/v2: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `CmkV2ClusterApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/89317a5fa1ac1c252c055d9d8db2e28a6cf0183e406dd9cf67ec8a4c03a1cccb.json) |
| `89c22c657edd116278ab98854e16a9651b1d2ada4eae5b8717ffa72e42ca026f` | Confluent networking-dnsforwarder/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `NetworkingV1DnsForwarderApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/89c22c657edd116278ab98854e16a9651b1d2ada4eae5b8717ffa72e42ca026f.json) |
| `9a5a5716caf4a07098e0583703f40b14c9ad0df5d61e613fe1c6786df38854e7` | Confluent flink-artifact/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `ArtifactV1FlinkArtifactApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/9a5a5716caf4a07098e0583703f40b14c9ad0df5d61e613fe1c6786df38854e7.json) |
| `9a5e64eed653938a43c46cf9c7ec2af54675dee598eace5f533204a841f5b556` | Confluent provider-integration/v2: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `PimV2IntegrationApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/9a5e64eed653938a43c46cf9c7ec2af54675dee598eace5f533204a841f5b556.json) |
| `a1e5af2855fe1e5e52360e1fd9488ed42df5c16b299bd4813a2e9feb6f99c206` | Confluent tableflow/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `TableflowV1CatalogIntegrationApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/a1e5af2855fe1e5e52360e1fd9488ed42df5c16b299bd4813a2e9feb6f99c206.json) |
| `ab8fc8f26dad2b644b5452878b6581b82f4905ce9fffd43bb1314b5f8fc818b7` | Kuma: a response example carries the nested property `bundled`, which its open schema does not declare and JSON Schema allows; Fern refuses `Unexpected property`. Crozier generates the documented calls without it. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/ab8fc8f26dad2b644b5452878b6581b82f4905ce9fffd43bb1314b5f8fc818b7.json) |
| `b137e29cee3eb64df88b5cf9b6e22d2e131425ac50600571d68996d28673a9f1` | Audiobookshelf: Fern refuses an `allOf` of two parents that both declare `id` (`Object has multiple properties named "id"`). JSON Schema only asks both to hold; crozier writes the field once. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/b137e29cee3eb64df88b5cf9b6e22d2e131425ac50600571d68996d28673a9f1.json) |
| `bca671fcc19d2b5101a0eda1fcdc37458522a4f4dae92374cbd4561c9c74e9d0` | Payroc: the request example leaves out the discriminant `channel`, which is optional and has a default; Fern refuses `Missing discriminant property`. Crozier generates every variant. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/bca671fcc19d2b5101a0eda1fcdc37458522a4f4dae92374cbd4561c9c74e9d0.json) |
| `c2ced3fe18cc51b146fd8ab81b0e5d5cee08f35d96989136221c5f2f51b51a82` | Confluent ccpm/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `CcpmV1CustomConnectPluginApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/c2ced3fe18cc51b146fd8ab81b0e5d5cee08f35d96989136221c5f2f51b51a82.json) |
| `c3b4becc6fe5aaf061e51ef90f5e8b11113ee593b723a88f156c2cb515e4af94` | Hashgraph Guardian: Fern names `VcDocumentDTO` and `VCDocumentDTO` alike and checks an example of one against the other, refusing `Expected example to be a map`. Crozier gives each its own class. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/c3b4becc6fe5aaf061e51ef90f5e8b11113ee593b723a88f156c2cb515e4af94.json) |
| `cfd1b54b021b4614076b77120add448134e88d12630e15ee35aafc9479d1110a` | CrowdStrike AIDR: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `PangeaResponseStatus is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/cfd1b54b021b4614076b77120add448134e88d12630e15ee35aafc9479d1110a.json) |
| `d57fb6da3fc5c2b2a8cc92ee46a99360000657d400f536479d7efdba4f8100c5` | Confluent networking-gateway/v1: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `NetworkingV1GatewayApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/d57fb6da3fc5c2b2a8cc92ee46a99360000657d400f536479d7efdba4f8100c5.json) |
| `d677db10d38a7db49aa592ee88cdf958035ade006e65cfe076944561480bc5ec` | Liveblocks: the enum lists `1hour` and `1 hour`, which Fern gives one member name, keeping the first, and then refuses its own example of the second (`"1 hour" is not a valid example for this enum`). Crozier's enum has the same members, without the second spelling; `1h` and `1hour` say the same duration. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/d677db10d38a7db49aa592ee88cdf958035ade006e65cfe076944561480bc5ec.json) |
| `d69ca898082c0e96615e0844ed837b23cade3fdee76910dc2257a19043ea2343` | SagarPrasad: an error example carries `errorDescription`, which its open schema does not declare and JSON Schema allows; Fern refuses `Unexpected property`. Crozier reads the example as documentation. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/d69ca898082c0e96615e0844ed837b23cade3fdee76910dc2257a19043ea2343.json) |
| `db03e356ae735979a0d942ca3eacfb57cbd2e2c8ce8bf13444083253fe5dab42` | Blockstream asset registry: a union of request bodies written inline in the body refers to a type Fern never declares (`Type UpdateAdminAnnotationsAction is not defined`). Crozier writes each member's fields into its variant of the union. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/db03e356ae735979a0d942ca3eacfb57cbd2e2c8ce8bf13444083253fe5dab42.json) |
| `dd624528201bcb19d09b4632aec4cd1645eaa6b5908d0f670b57a0b0f0f48f92` | Finago: an `integer` property's `multipleOf: 0.01` is a JSON Schema number, and Fern takes only an integer there (`Validation for 'multipleOf' must be an integer`). Crozier does not validate it on the client, as Fern does not for the values it takes. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/dd624528201bcb19d09b4632aec4cd1645eaa6b5908d0f670b57a0b0f0f48f92.json) |
| `eda89cb3a929304efebcfdc82fd4e8c52e333b4eb3704ba630321cf64c6558a9` | XTRF: Fern names `JobFilesDTO` and `JobFilesDto` alike and checks its example of one against the other, refusing `Unexpected property "inputFiles"`. Crozier gives each its own class. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/eda89cb3a929304efebcfdc82fd4e8c52e333b4eb3704ba630321cf64c6558a9.json) |
| `f0604a477d0bf202b5e070aa315b2f6307f290f9fe0279d3be7e6431bb415a28` | Confluent Flink workspaces: Fern lays a component a tag's body or response restates out again in the tag's file and refuses `WsV1WorkspaceApiVersion is already declared`. Crozier points both uses at the one root type. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/f0604a477d0bf202b5e070aa315b2f6307f290f9fe0279d3be7e6431bb415a28.json) |
| `fa648bcfd8d47d07e90ec1e41e1706070716b0712d9de5d04bee9c5f619e1f87` | BankingAPI: an error example carries `details`, which its open schema does not declare and JSON Schema allows; Fern refuses `Unexpected property`. Crozier reads the example as documentation. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/fa648bcfd8d47d07e90ec1e41e1706070716b0712d9de5d04bee9c5f619e1f87.json) |
| `fae0b400a706ed5220c346bd02f2e64efbf7e4bb7cdcbeec1be01d3f46bd709e` | Hashgraph Guardian: Fern names `VcDocumentDTO` and `VCDocumentDTO` alike and checks an example of one against the other, refusing `Expected example to be a map`. Crozier gives each its own class. Valid OpenAPI, generated in both modes. | [SDK evidence](openapi-surface/fern-refusals/limitations/fae0b400a706ed5220c346bd02f2e64efbf7e4bb7cdcbeec1be01d3f46bd709e.json) |

## Output-insensitive contexts at the certified pair

These contexts are decided, never reported as proven: deleting the modifier
changes no file in either generator's complete SDK. Contract A's `differential`
gate compares both committed Fern trees, generates each document with crozier,
and checks that the pair isolates the census selector. This disposition needs
no output-sensitive witness. Other contexts of a key retain their own verdicts.

| key | eligible real witnesses | real contexts screened here | verdict | committed Fern measurement |
|---|---:|---:|---|---|
| `schema-example-fractional-on-integer` | 0 | 0 | ignores | Optional request property: [before/after attribution](openapi-surface/witness-search-unproven-features/README.md#optional-fractional-request-property-attribution) at CLI 5.163.1 / Python SDK 5.41.3, with complete 36-file trees; deleting `example: 0.7` changes neither generator's output. Contract A differential trees: [`schema-example-fractional-on-integer`](openapi-surface/probe-expected/schema-example-fractional-on-integer/) and [`schema-example-fractional-on-integer-no-example-control`](openapi-surface/probe-expected/schema-example-fractional-on-integer-no-example-control/). Response, required request-property and parameter contexts remain refused by [`example-type-mismatch`](fern-refusals/example-type-mismatch/evaluation.md#what-fern-rejects-and-what-it-lets-through); the [event-stream refusal](openapi-surface/probe-expected/schema-example-fractional-on-integer-event-stream.fern-refusal.txt) is also retained. |
| `schema-example-on-ref-to-object` | 0 | 42 | ignores | Every measured context: [before/after attributions](openapi-surface/witness-search-unproven-features/README.md#examples-beside-a-ref-attribution) at CLI 5.163.1 / Python SDK 5.41.3, with complete 38–40-file trees, for the request body itself, a required request-body property in OpenAPI 3.0.3 and 3.1.0, an array item, and a required and an optional query parameter; deleting the example beside the `$ref` changes neither generator's output in any of them. Contract A differential trees: [`schema-example-on-ref-to-object`](openapi-surface/probe-expected/schema-example-on-ref-to-object/) and [`schema-example-on-ref-to-object-no-example-control`](openapi-surface/probe-expected/schema-example-on-ref-to-object-no-example-control/). Of the 93 census declarer rows, the 42 that a crozier-only preflight generated from each document's parsed model move no generated file when their examples are deleted; the preflight generated no SDK from the others, so they count as screened for nothing here. |
| `schema-example-on-ref-to-enum` | 0 | 55 | ignores | Every measured context: [before/after attributions](openapi-surface/witness-search-unproven-features/README.md#examples-beside-a-ref-attribution) at CLI 5.163.1 / Python SDK 5.41.3, with complete 38–40-file trees, for the request body itself, a required request-body property in OpenAPI 3.0.3 and 3.1.0, an array item, and a required and an optional query parameter; deleting the example beside the `$ref` changes neither generator's output in any of them. Contract A differential trees: [`schema-example-on-ref-to-enum`](openapi-surface/probe-expected/schema-example-on-ref-to-enum/) and [`schema-example-on-ref-to-enum-no-example-control`](openapi-surface/probe-expected/schema-example-on-ref-to-enum-no-example-control/). Of the 100 census declarer rows, the 55 that a crozier-only preflight generated from each document's parsed model move no generated file when their examples are deleted; the preflight generated no SDK from the others, so they count as screened for nothing here. |
| `schema-example-on-ref-to-union` | 0 | 6 | ignores | Every measured context: [before/after attributions](openapi-surface/witness-search-unproven-features/README.md#examples-beside-a-ref-attribution) at CLI 5.163.1 / Python SDK 5.41.3, with complete 38–40-file trees, for the request body itself, a required request-body property in OpenAPI 3.0.3 and 3.1.0, an array item, and a required and an optional query parameter; deleting the example beside the `$ref` changes neither generator's output in any of them. Contract A differential trees: [`schema-example-on-ref-to-union`](openapi-surface/probe-expected/schema-example-on-ref-to-union/) and [`schema-example-on-ref-to-union-no-example-control`](openapi-surface/probe-expected/schema-example-on-ref-to-union-no-example-control/). Of the 12 census declarer rows, the 6 that a crozier-only preflight generated from each document's parsed model move no generated file when their examples are deleted; the preflight generated no SDK from the others, so they count as screened for nothing here. |
