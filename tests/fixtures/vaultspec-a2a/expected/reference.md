# Reference
<details><summary><code>client.<a href="src/fern/client.py#L128-L173">shutdown_endpoint_admin_shutdown_post</a>(...) -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Initiate graceful server shutdown.

Administrative shutdown is a receipt-bound lifecycle operation: it requires
both authenticated runtime control (the attach credential) and receipt
ownership (the lifecycle capability that discovery never references), so a
foreign attachment that can reach the product surface still cannot stop the
gateway.

Run admission is closed first, so the gateway admits no new run while it
drains; the in-process stop is then deferred briefly so this 202 flushes
before the owning Uvicorn server begins its deadline-bound connection drain
and application lifespan teardown.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.shutdown_endpoint_admin_shutdown_post()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**vaultspec_lifecycle_capability:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L175-L247">active_runs_endpoint_v1runs_get</a>(...) -> ActiveRunsEndpointV1RunsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List runs: non-terminal by default, or every run including terminal ones.

The default is unchanged and remains the capped identity projection of
durable non-terminal runs that the engine contract certified - a caller that
passes nothing sees exactly what it saw before, byte for byte.

``state=all`` is the history read, and it differs from discovery in more than
which rows it returns. It answers through the paginated list service rather
than the discovery one, because discovery exists to find live work and is
capped for that purpose while history has to walk a store that only grows;
that is why this mode carries a total and an offset. And it answers with a
WIDER record, because the two readings are asked different questions: a
viewer binding to live work needs an identity, while a reader of history is
asking what happened and needs the projection that separates a healthy run
from a degraded one.

The two shapes are returned as two models rather than one union, so widening
history cannot perturb a single byte of the certified discovery response.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.active_runs_endpoint_v1runs_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**state:** `typing.Optional[ActiveRunsEndpointV1RunsGetRequestState]` 
    
</dd>
</dl>

<dl>
<dd>

**workspace_root:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**feature_tag:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ThreadStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L249-L352">run_start_endpoint_v1runs_post</a>(...) -> RunStartEndpointV1RunsPostResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Start, prepare, commit, or release through the single run-start verb.

The ``stage`` selector splits one verb into four shapes without growing the
verb set: ``prepare`` reserves bounded capacity without tokens or a durable
run; ``commit`` binds the exact actor-token role set to that reservation;
``release`` frees only an uncommitted reservation; and ``start`` (the
default) preserves the one-shot engine/Compose path.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, ProviderCatalogSelection

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_start_endpoint_v1runs_post(
    team_preset="team_preset",
    run_id="run_id",
    selection=ProviderCatalogSelection(
        schema_version=1,
        provider_id="provider_id",
        execution_mode="execution_mode",
        catalog_revision="catalog_revision",
        entry_id="entry_id",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**team_preset:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `ProviderCatalogSelection` 
    
</dd>
</dl>

<dl>
<dd>

**stage:** `typing.Optional[RunStage]` 
    
</dd>
</dl>

<dl>
<dd>

**reservation_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**message:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**actor_tokens:** `typing.Optional[ActorTokenBundle]` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[ThreadMetadata]` 
    
</dd>
</dl>

<dl>
<dd>

**autonomous:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**feature_tag:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**overrides:** `typing.Optional[typing.Dict[str, ProviderCatalogSelection]]` 
    
</dd>
</dl>

<dl>
<dd>

**fallbacks:** `typing.Optional[typing.List[ProviderCatalogSelection]]` 
    
</dd>
</dl>

<dl>
<dd>

**feedback_batch_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L354-L385">run_status_endpoint_v1runs_run_id_get</a>(...) -> RunStatusResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the authoritative recovery snapshot for a run.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_status_endpoint_v1runs_run_id_get(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L387-L428">run_delete_endpoint_v1runs_run_id_delete</a>(...) -> typing.Optional[RunDeleteResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a run through the durable cross-store deletion saga.

A replayed request resumes the same saga rather than starting a second
teardown, so repeated calls converge on one deletion.

Five outcomes, because the service distinguishes more states than two codes
can carry: a lifecycle refusal before the saga begins, a clean deletion, a
deletion that finalized over unremovable state, resumable incomplete
cleanup, and an already-absent run. The retryable code is reserved for the
genuinely resumable case - the abandoned case is terminal, and inviting a
retry there would send the caller to a not-found.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_delete_endpoint_v1runs_run_id_delete(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L430-L471">run_stream_endpoint_v1runs_run_id_stream_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-serve the run's bounded, versioned v1 SSE progress frames.

The public streaming companion to run-status: run-status is the authoritative
recovery snapshot, this is the droppable live progress relay. A run id is the
thread id, so this delegates to the same stream builder the internal
progress stream has always used - one code path, the same versioned
256 KiB-bounded frames, the same terminal-replay-then-close semantics. Frames
are non-authoritative by contract: a consumer reconciles run state from
run-status, never from a relay frame.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_stream_endpoint_v1runs_run_id_stream_get(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L473-L512">run_cancel_endpoint_v1runs_run_id_cancel_post</a>(...) -> RunCancelResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancel a run idempotently.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_cancel_endpoint_v1runs_run_id_cancel_post(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L514-L565">run_history_endpoint_v1runs_run_id_history_get</a>(...) -> RunHistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read one run whole, including a terminal or archived one.

Distinct from run-status by design. Run-status is the BOUNDED recovery
snapshot an engine reconciles authority from, and widening it would have
made every reconciliation pay for a transcript it does not read. This is the
wide read for a consumer that wants the record: transcript, agents, plan,
pending answers, and the run's metadata.

"Whole" is a promise about honesty, not about always having everything. The
transcript lives only in the checkpoint, and a checkpoint can be gone or
unreachable; when it is, this answers 200 with the durable half of the
record it CAN read - status, agents, plan, permissions, metadata - and says
plainly that the transcript is not part of it. Refusing the whole read over
an absent transcript would cost the caller the half that survived, and
answering an unqualified empty message list would be worse still: silent
loss dressed as a run that never spoke.

The state snapshot is embedded rather than restated, so this response cannot
drift from the snapshot it reports.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_history_endpoint_v1runs_run_id_history_get(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L567-L605">run_archive_endpoint_v1runs_run_id_archive_post</a>(...) -> RunArchiveResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Move a terminal run to the archived state.

Archiving is not deletion: the run and its records survive, marked
historical. A run whose state does not permit archiving is refused rather
than silently ignored, and repeating the call on an already-archived run is
that same refusal - the conflict IS the replay signal here.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_archive_endpoint_v1runs_run_id_archive_post(
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L607-L639">team_status_endpoint_v1team_status_get</a>() -> TeamStatusV1Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Report the team's live operational projection.

A read, and deliberately a narrow one: which agents exist and what state
they are in, which runs are active, and what is awaiting an answer. It
carries no prompt, no document body, and no credential - the same
disclosure discipline the progress channel holds.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.team_status_endpoint_v1team_status_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L641-L696">run_message_endpoint_v1runs_run_id_messages_post</a>(...) -> RunMessageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send a follow-up turn into an existing run.

Run-start cannot carry this. A repeat run identifier there is a REPLAY - it
answers with the original run and never adopts the new body - so without
this verb the versioned surface can start a run and watch it, but never say
anything further to it.

Accepted is not applied: the turn is handed to the worker and execution
continues asynchronously, so a caller reconciles from the stream or
run-status rather than from this response.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_message_endpoint_v1runs_run_id_messages_post(
    run_id="run_id",
    content="content",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**agent_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L698-L771">run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post</a>(...) -> RunPermissionRespondResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answer a permission request the run raised on its progress stream.

The versioned surface already POSES this question - ``permission_request``
is an enumerated frame on run-stream - and this is where the answer returns.
Without it the only answering channel is the transition surface, so retiring
that surface would strand every paused run.

The verb adds no state machine of its own: it is a versioned projection of
the same answer path, so at-most-once behaviour comes from there. Answering
twice replays the stored outcome rather than acting again, an answer arriving
after the request was applied reports the duplicate without re-dispatching,
and a superseded or expired request is refused with a journaled rejection
that replays identically.

Scoping matters as much as the answer. The request is resolved and checked
against the run in the path BEFORE anything acts on it, so a guessed request
id cannot be used to answer another run's question - and because that check
precedes the service call, a mismatch has no effect at all rather than being
detected after the fact.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_permission_respond_endpoint_v1runs_run_id_permissions_request_id_respond_post(
    run_id="run_id",
    request_id="request_id",
    option_id="option_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**option_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**notes:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L773-L824">run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post</a>(...) -> RunClarificationRespondResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolve through the durable clarification lease service.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.run_clarification_respond_endpoint_v1runs_run_id_clarifications_request_id_respond_post(
    run_id="run_id",
    request_id="request_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**run_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**answers:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
</dd>
</dl>

<dl>
<dd>

**prompt:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**decline:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L826-L859">provider_catalog_endpoint_v1provider_catalog_get</a>(...) -> ProviderCatalogResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Serve prompt-free, execution-lane-specific catalogs for one workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.provider_catalog_endpoint_v1provider_catalog_get(
    workspace_root="workspace_root",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_root:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L861-L898">presets_list_endpoint_v1presets_get</a>(...) -> PresetsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List team presets truthfully, marking each loadable or unloadable.

Resolution uses the requested workspace context so workspace-local presets
are listed alongside the bundled set. A single preset that fails to load or
validate is reported with ``loadable=False`` and a reason rather than
omitted or allowed to crash the whole listing. File I/O runs off the event
loop.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.presets_list_endpoint_v1presets_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_root:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L900-L932">service_state_endpoint_v1service_get</a>() -> ServiceStateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return truthful, probe-backed readiness for the resident gateway.

Runs the real dependency probes (database, checkpoint, worker) rather than
reporting a hardcoded status, and separates process-alive from
can-accept-run. Engine authoring-backend reachability is reported from
non-blocking discovery-file freshness.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.service_state_endpoint_v1service_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.<a href="src/fern/client.py#L934-L974">health_endpoint_health_get</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Top-level health check: the one probe surface for external callers.

Under the armed desktop profile the unauthenticated boundary discloses
only the minimal liveness fact - no process identity, product identity, or
product state - while an attach-authenticated caller additionally receives
the readiness projection from the single readiness authority, computed
over a live database probe. Only the authenticated branch probes: the
unauthenticated answer stays a constant so it cannot be used to measure
the gateway's dependencies.

Both profiles PROBE rather than read off app state - the DB here and, on
Compose and development, the checkpointer and worker as well - because a
healthcheck that only reports what the process believes about itself
cannot notice a dependency that has gone away.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.health_endpoint_health_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Internal
<details><summary><code>client.internal.<a href="src/fern/internal/client.py#L25-L50">internal_health</a>() -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Readiness probe -- confirms the internal API is accepting connections.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.internal.internal_health()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal.<a href="src/fern/internal/client.py#L52-L81">receive_worker_event</a>() -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receive a single event from the worker and relay to browser clients.

The ``WorkerBridge`` in the worker process POSTs here instead of
sending a WebSocket frame.  The payload format matches
``WorkerEventEnvelope``.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.internal.receive_worker_event()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal.<a href="src/fern/internal/client.py#L83-L115">receive_worker_event_batch</a>() -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receive a batch of events from the worker.

The ``WorkerBridge`` accumulates events for a short interval then
POSTs them as a single ``{"events": [...]}`` payload.  Each entry
has the same shape as a single-event envelope (``thread_id`` +
``payload``).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.internal.receive_worker_event_batch()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.internal.<a href="src/fern/internal/client.py#L117-L147">receive_worker_heartbeat</a>() -> typing.Dict[str, str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receive a heartbeat from the worker.

Updates ``app.state`` so the gateway can monitor worker
liveness without a persistent WebSocket connection.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi

client = FernApi(
    token="<token>",
    base_url="https://yourhost.com/path/to/api",
)

client.internal.receive_worker_heartbeat()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

