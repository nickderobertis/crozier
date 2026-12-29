# Reference
<details><summary><code>client.<a href="src/fern/client.py#L147-L228">list_runs_api_g_group_slug_runs_get</a>(...) -> RunListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List one keyset page of simulation runs owned by the active group, newest-first.

Filters: ``scenario`` keeps runs in any of the listed scenarios (OR
semantics); ``labels`` keeps runs carrying every listed label (AND
semantics); ``run_id_contains`` keeps runs whose ``scenario/run_dir_name``
id contains the substring (case-insensitive); ``status`` restricts to a
final status; ``contains_agent_id`` keeps runs that registered that agent
(used by the cross-run replace-agent picker); each ``knob`` is one
``<knob><operator><value>`` condition on the run's recorded
``scenario_config``, such as ``round_time_budget_seconds>=200`` or
``postmortem_enabled=true``, and every one must hold. Paging is keyset: pass the
previous response's ``next_cursor`` as ``cursor`` for the next page (omit
for the first page); ``limit`` caps the page size and ``total`` is the count
matching the filters before paging.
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
    base_url="https://yourhost.com/path/to/api",
)

client.list_runs_api_g_group_slug_runs_get(
    group_slug="group_slug",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**contains_agent_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[RunStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**run_id_contains:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**knob:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L230-L266">list_branches_api_g_group_slug_branches_get</a>(...) -> BranchListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List every run that has derived children, newest parent first.

Powers the branches view. Only the parent runs are enriched into summaries
(there are far fewer parents than derivations), so this never enumerates
the whole run set. Each entry carries the source run and its child count.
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
    base_url="https://yourhost.com/path/to/api",
)

client.list_branches_api_g_group_slug_branches_get(
    group_slug="group_slug",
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

**group_slug:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L268-L311">get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get</a>(...) -> RunDetailResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get full detail for a specific simulation run.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_run_detail_api_g_group_slug_runs_scenario_run_dir_name_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L313-L360">delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stop the simulation if still running, then move the run directory to trash.

Reversible: the run's files are moved into ``{runs_dir}/_trash/`` rather
than removed, so a deletion can be undone by moving the directory back and
re-registering it. The Postgres index row is deleted so the run no longer
appears in listings.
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
    base_url="https://yourhost.com/path/to/api",
)

client.delete_run_api_g_group_slug_runs_scenario_run_dir_name_delete(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L362-L437">get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get</a>(...) -> ThreadExport</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export one agent's reconstructed thread as a drop-in provider-native request body.

``round`` is the exclusive cutoff (rounds ``1..round-1``; omit for the full
end-of-run thread); ``format`` defaults to the format matching the agent's
own provider. The returned ``request`` is a ready-to-POST Anthropic/OpenAI
body — the caller appends their own trailing user message (and ``max_tokens``
for Anthropic) and sends it to the provider.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_agent_thread_export_api_g_group_slug_runs_scenario_run_dir_name_agents_agent_id_thread_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
    agent_id="agent_id",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**agent_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**round:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**format:** `typing.Optional[GetAgentThreadExportApiGGroupSlugRunsScenarioRunDirNameAgentsAgentIdThreadGetRequestFormat]` 
    
</dd>
</dl>

<dl>
<dd>

**include_thinking:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**flatten_tools:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L439-L485">get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get</a>(...) -> typing.Optional[EvalReportResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return only the evaluation report for a run, or null if it has not been evaluated.

Lighter than the full run-detail endpoint — used by the runs list to lazy-load
measurements on hover without pulling messages, reasoning, or tool use.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_run_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L487-L598">update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put</a>(...) -> UpdateEvaluationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replace the saved evaluation report for a simulation run on disk.

Used by ``glossogen sync-metadata-to-prod`` to push freshly-evaluated
measurements onto runs that already exist on the remote without
re-uploading the full bundle. The PUT is a full replace — every
existing measurement is overwritten with the body. After writing the
file the row's ``evaluation_content_hash`` is refreshed so that later
sync passes can detect drift cheaply from the paginated runs list.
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
from fern import FernApi, Measurement, RoundObservation, AgentObservation, EvaluationCost, EvaluationTokenUsage

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.update_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluation_put(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
    simulation_id="simulation_id",
    scenario_name="scenario_name",
    measurements=[
        Measurement(
            metric_name="metric_name",
            score=1.1,
            score_unit="score_unit",
            summary="summary",
            per_round=[
                RoundObservation(
                    round_number=1,
                    value=1.1,
                    note="note",
                )
            ],
            per_agent=[
                AgentObservation(
                    agent_id="agent_id",
                    value=1.1,
                    note="note",
                )
            ],
        )
    ],
    evaluation_cost=EvaluationCost(
        usage=EvaluationTokenUsage(
            input_tokens=1,
            output_tokens=1,
            cache_read_input_tokens=1,
            cache_creation_input_tokens=1,
        ),
        estimated_cost_usd=1.1,
        model="model",
        provider_name="provider_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**simulation_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**measurements:** `typing.List[Measurement]` 
    
</dd>
</dl>

<dl>
<dd>

**evaluation_cost:** `EvaluationCost` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L600-L643">get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get</a>(...) -> EvalLogsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the contents of the evaluation stdout log file.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_eval_logs_api_g_group_slug_runs_scenario_run_dir_name_eval_logs_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L645-L688">get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get</a>(...) -> DebugLogsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the debug log entries for a simulation run.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_debug_logs_api_g_group_slug_runs_scenario_run_dir_name_debug_logs_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L690-L732">stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stop a running simulation by sending SIGTERM to its process.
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
    base_url="https://yourhost.com/path/to/api",
)

client.stop_run_api_g_group_slug_runs_scenario_run_dir_name_stop_post(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L734-L801">start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post</a>(...) -> StartEvaluationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Launch an evaluation subprocess for a completed simulation run.

Validates that the run exists and is complete, that no evaluation is
already in progress, and that the requested metrics and provider
are valid. Launches ``python -m glossogen evaluate`` as a detached
background process. Rejected with 403 when evaluations are disabled
via the ``ENABLE_EVALUATIONS`` env var.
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
    base_url="https://yourhost.com/path/to/api",
)

client.start_evaluation_api_g_group_slug_runs_scenario_run_dir_name_evaluate_post(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
    model="model",
    provider="provider",
    metrics=[
        "metrics"
    ],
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**model:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**provider:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**metrics:** `typing.List[str]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L803-L853">stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get</a>(...) -> StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stream simulation events as Server-Sent Events.

Only available for live simulations (detected via stream.json manifest).
Proxies SSE from the simulation's embedded server. Returns 404 if the
run is not found, and 409 if the simulation is not currently running.

The SSE ``data`` field of each frame contains a JSON object conforming to
one of the SSEEvent union members, discriminated by the ``event_type`` field.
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
    base_url="https://yourhost.com/path/to/api",
)

client.stream_run_events_api_g_group_slug_runs_scenario_run_dir_name_events_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L855-L902">update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put</a>(...) -> UpdateLabelsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set labels for a simulation run, replacing any existing labels.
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
    base_url="https://yourhost.com/path/to/api",
)

client.update_labels_api_g_group_slug_runs_scenario_run_dir_name_labels_put(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
    labels=[
        "labels"
    ],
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**labels:** `typing.List[str]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L904-L947">get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get</a>(...) -> NoteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get the note content for a simulation run.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_note_api_g_group_slug_runs_scenario_run_dir_name_note_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L949-L996">update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put</a>(...) -> UpdateNoteResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Set or update the note for a simulation run.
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
    base_url="https://yourhost.com/path/to/api",
)

client.update_note_api_g_group_slug_runs_scenario_run_dir_name_note_put(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**content:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L998-L1030">list_all_labels_api_g_group_slug_labels_get</a>(...) -> AllLabelsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all unique labels across the active group's simulation runs.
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
    base_url="https://yourhost.com/path/to/api",
)

client.list_all_labels_api_g_group_slug_labels_get(
    group_slug="group_slug",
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

**group_slug:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1032-L1081">export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export a simulation run as a formatted PDF document.

Generates a PDF containing messages, reasoning, and tool calls
grouped by round and turn. Optionally filters to a single channel.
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
    base_url="https://yourhost.com/path/to/api",
)

client.export_run_pdf_api_g_group_slug_runs_scenario_run_dir_name_export_pdf_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**channel_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1083-L1126">export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export a simulation run as a tar.gz bundle.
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
    base_url="https://yourhost.com/path/to/api",
)

client.export_run_bundle_api_g_group_slug_runs_scenario_run_dir_name_export_bundle_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1128-L1171">export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export a simulation run as a ``{run_dir_name}.zip`` for manual extraction.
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
    base_url="https://yourhost.com/path/to/api",
)

client.export_run_zip_api_g_group_slug_runs_scenario_run_dir_name_export_zip_get(
    group_slug="group_slug",
    scenario="scenario",
    run_dir_name="run_dir_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**run_dir_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1173-L1211">import_run_bundle_api_g_group_slug_runs_import_post</a>(...) -> ImportBundleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Import a simulation run from an exported bundle tar.gz.

Idempotent: if a run with the same run_id already exists, returns the
existing run without re-importing.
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
    base_url="https://yourhost.com/path/to/api",
)

client.import_run_bundle_api_g_group_slug_runs_import_post(
    group_slug="group_slug",
    file="example_file",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**file:** `core.File` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1213-L1266">preview_multi_run_export_api_g_group_slug_runs_export_preview_post</a>(...) -> MultiRunExportPreview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describe what a selection would export, without building anything.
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
from fern import FernApi, ExportPreviewRequestSelection_Explicit

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.preview_multi_run_export_api_g_group_slug_runs_export_preview_post(
    group_slug="group_slug",
    selection=ExportPreviewRequestSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    include_raw_size_estimate=True,
    include_logs=True,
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `ExportPreviewRequestSelection` 
    
</dd>
</dl>

<dl>
<dd>

**include_raw_size_estimate:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**include_logs:** `bool` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1268-L1313">export_runs_raw_api_g_group_slug_runs_export_raw_post</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export the selected runs' folders as one zip.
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
from fern import FernApi, RawExportRequestSelection_Explicit

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.export_runs_raw_api_g_group_slug_runs_export_raw_post(
    group_slug="group_slug",
    selection=RawExportRequestSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    include_logs=True,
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `RawExportRequestSelection` 
    
</dd>
</dl>

<dl>
<dd>

**include_logs:** `bool` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1315-L1383">export_runs_csv_api_g_group_slug_runs_export_csv_post</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Export the selected runs as CSV tables.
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
from fern import FernApi, CsvExportRequestSelection_Explicit, ExportFrame

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.export_runs_csv_api_g_group_slug_runs_export_csv_post(
    group_slug="group_slug",
    selection=CsvExportRequestSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    frames=[
        ExportFrame.RUN_LEVEL
    ],
    columns=[
        "columns"
    ],
    metrics=[
        "metrics"
    ],
    repeat_run_columns=True,
    include_metric_summaries=True,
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `CsvExportRequestSelection` 
    
</dd>
</dl>

<dl>
<dd>

**frames:** `typing.List[ExportFrame]` 
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**metrics:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**repeat_run_columns:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**include_metric_summaries:** `bool` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1385-L1430">analysis_fields_api_g_group_slug_runs_analysis_fields_post</a>(...) -> AnalysisFieldCatalog</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describe what this selection can be grouped, filtered, and measured by.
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
from fern import FernApi, AnalysisFieldsRequestSelection_Explicit, AnalysisGrain

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.analysis_fields_api_g_group_slug_runs_analysis_fields_post(
    group_slug="group_slug",
    selection=AnalysisFieldsRequestSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    grain=AnalysisGrain.RUN,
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `AnalysisFieldsRequestSelection` 
    
</dd>
</dl>

<dl>
<dd>

**grain:** `AnalysisGrain` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1432-L1508">analysis_query_api_g_group_slug_runs_analysis_query_post</a>(...) -> AnalysisResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Group and aggregate this selection, one row per group.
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
from fern import FernApi, AnalysisQueryRequestSelection_Explicit, AnalysisQuerySpec, AnalysisGrain, DimensionFilter, FilterOperator, MeasureSpec, MeasureSource, Aggregate, ResultSort

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.analysis_query_api_g_group_slug_runs_analysis_query_post(
    group_slug="group_slug",
    selection=AnalysisQueryRequestSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    query=AnalysisQuerySpec(
        grain=AnalysisGrain.RUN,
        filters=[
            DimensionFilter(
                key="key",
                operator=FilterOperator.IN,
                values=[
                    "values"
                ],
            )
        ],
        group_by=[
            "group_by"
        ],
        measures=[
            MeasureSpec(
                source=MeasureSource.METRIC,
                key="key",
                aggregate=Aggregate.MEAN,
            )
        ],
        sort=ResultSort.GROUP,
        sort_measure_index=1,
        limit=1,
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selection:** `AnalysisQueryRequestSelection` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `AnalysisQuerySpec` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1510-L1542">list_dashboards_api_g_group_slug_dashboards_get</a>(...) -> typing.List[DashboardSummary]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the group's dashboards, most recently updated first.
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
    base_url="https://yourhost.com/path/to/api",
)

client.list_dashboards_api_g_group_slug_dashboards_get(
    group_slug="group_slug",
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

**group_slug:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1544-L1658">create_dashboard_api_g_group_slug_dashboards_post</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Save a new dashboard for the group.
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
from fern import FernApi, DashboardContentSelection_Explicit, DimensionFilter, FilterOperator, ChartSpec, ChartKind, AnalysisQuerySpec, AnalysisGrain, MeasureSpec, MeasureSource, Aggregate, ResultSort, ChartEncoding

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.create_dashboard_api_g_group_slug_dashboards_post(
    group_slug="group_slug",
    name="name",
    description="description",
    selection=DashboardContentSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    filters=[
        DimensionFilter(
            key="key",
            operator=FilterOperator.IN,
            values=[
                "values"
            ],
        )
    ],
    charts=[
        ChartSpec(
            chart_id="chart_id",
            title="title",
            kind=ChartKind.BAR,
            query=AnalysisQuerySpec(
                grain=AnalysisGrain.RUN,
                filters=[
                    DimensionFilter(
                        key="key",
                        operator=FilterOperator.IN,
                        values=[
                            "values"
                        ],
                    )
                ],
                group_by=[
                    "group_by"
                ],
                measures=[
                    MeasureSpec(
                        source=MeasureSource.METRIC,
                        key="key",
                        aggregate=Aggregate.MEAN,
                    )
                ],
                sort=ResultSort.GROUP,
                sort_measure_index=1,
                limit=1,
            ),
            encoding=ChartEncoding(
                measure_index=1,
                y_measure_index=1,
            ),
        )
    ],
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `DashboardContent` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1660-L1695">get_dashboard_api_g_group_slug_dashboards_dashboard_id_get</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read one of the group's dashboards.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_dashboard_api_g_group_slug_dashboards_dashboard_id_get(
    group_slug="group_slug",
    dashboard_id="dashboard_id",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1697-L1816">update_dashboard_api_g_group_slug_dashboards_dashboard_id_put</a>(...) -> Dashboard</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replace a dashboard's name, description, selection, filters, and charts.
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
from fern import FernApi, DashboardContentSelection_Explicit, DimensionFilter, FilterOperator, ChartSpec, ChartKind, AnalysisQuerySpec, AnalysisGrain, MeasureSpec, MeasureSource, Aggregate, ResultSort, ChartEncoding

client = FernApi(
    base_url="https://yourhost.com/path/to/api",
)

client.update_dashboard_api_g_group_slug_dashboards_dashboard_id_put(
    group_slug="group_slug",
    dashboard_id="dashboard_id",
    name="name",
    description="description",
    selection=DashboardContentSelection_Explicit(
        run_ids=[
            "run_ids"
        ],
    ),
    filters=[
        DimensionFilter(
            key="key",
            operator=FilterOperator.IN,
            values=[
                "values"
            ],
        )
    ],
    charts=[
        ChartSpec(
            chart_id="chart_id",
            title="title",
            kind=ChartKind.BAR,
            query=AnalysisQuerySpec(
                grain=AnalysisGrain.RUN,
                filters=[
                    DimensionFilter(
                        key="key",
                        operator=FilterOperator.IN,
                        values=[
                            "values"
                        ],
                    )
                ],
                group_by=[
                    "group_by"
                ],
                measures=[
                    MeasureSpec(
                        source=MeasureSource.METRIC,
                        key="key",
                        aggregate=Aggregate.MEAN,
                    )
                ],
                sort=ResultSort.GROUP,
                sort_measure_index=1,
                limit=1,
            ),
            encoding=ChartEncoding(
                measure_index=1,
                y_measure_index=1,
            ),
        )
    ],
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `DashboardContent` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1818-L1852">delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete one of the group's dashboards.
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
    base_url="https://yourhost.com/path/to/api",
)

client.delete_dashboard_api_g_group_slug_dashboards_dashboard_id_delete(
    group_slug="group_slug",
    dashboard_id="dashboard_id",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**dashboard_id:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1854-L1886">list_label_descriptions_api_g_group_slug_labels_descriptions_get</a>(...) -> LabelDescriptionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the group's label descriptions, sorted by label.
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
    base_url="https://yourhost.com/path/to/api",
)

client.list_label_descriptions_api_g_group_slug_labels_descriptions_get(
    group_slug="group_slug",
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

**group_slug:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1888-L1926">set_label_description_api_g_group_slug_labels_descriptions_put</a>(...) -> LabelDescription</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Record what a label means, replacing any previous description of it.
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
    base_url="https://yourhost.com/path/to/api",
)

client.set_label_description_api_g_group_slug_labels_descriptions_put(
    group_slug="group_slug",
    label="label",
    description="description",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `LabelDescription` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1928-L1962">delete_label_description_api_g_group_slug_labels_descriptions_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a label's description.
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
    base_url="https://yourhost.com/path/to/api",
)

client.delete_label_description_api_g_group_slug_labels_descriptions_delete(
    group_slug="group_slug",
    label="label",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**label:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1964-L1996">list_scenarios_api_g_group_slug_scenarios_get</a>(...) -> ScenariosResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all available scenarios with their knobs files and supported providers.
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
    base_url="https://yourhost.com/path/to/api",
)

client.list_scenarios_api_g_group_slug_scenarios_get(
    group_slug="group_slug",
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

**group_slug:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L1998-L2037">get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get</a>(...) -> FilterableKnobsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List the scenario's scalar knobs, which are the ones the runs list can filter on.

Each carries the type its filter control should offer: a number takes the
ordering operators, a boolean takes true or false, an enum takes one of its
own values. Knobs holding a list or a mapping are not listed.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_filterable_knobs_api_g_group_slug_scenarios_scenario_name_filterable_knobs_get(
    group_slug="group_slug",
    scenario_name="scenario_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L2039-L2082">get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get</a>(...) -> KnobsContentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the contents of one of a scenario's knobs presets.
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
    base_url="https://yourhost.com/path/to/api",
)

client.get_knobs_content_api_g_group_slug_scenarios_scenario_name_knobs_knobs_name_get(
    group_slug="group_slug",
    scenario_name="scenario_name",
    knobs_name="knobs_name",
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

**group_slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scenario_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**knobs_name:** `str` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L2084-L2112">whoami_mcp_whoami_get</a>() -> WhoAmIResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return the group bound to the calling OAuth access token.

Lets the CLI learn its ``group_slug`` after the OAuth exchange so it can store it
in ``~/.glossogen/credentials.json`` and address per-group REST endpoints without
prompting the user.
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
    base_url="https://yourhost.com/path/to/api",
)

client.whoami_mcp_whoami_get()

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

<details><summary><code>client.<a href="src/fern/client.py#L2114-L2138">health_api_health_get</a>() -> HealthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Health check endpoint.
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
    base_url="https://yourhost.com/path/to/api",
)

client.health_api_health_get()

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

<details><summary><code>client.<a href="src/fern/client.py#L2140-L2166">server_config_api_server_config_get</a>() -> ServerConfigResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Public server feature flags consumed by the frontend.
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
    base_url="https://yourhost.com/path/to/api",
)

client.server_config_api_server_config_get()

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

