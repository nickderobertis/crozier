# Reference
## Operations
<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L27-L53">get_release_workflow_capabilities</a>() -> ReleaseWorkflowCapabilities</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns token owner/scopes, supported features, upload schema compatibility, and non-secret configured resource choices.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.get_release_workflow_capabilities()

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

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L55-L78">get_open_api</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the generated OpenAPI 3.1 contract used by the instance-local interactive documentation.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.get_open_api()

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

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L80-L115">get_workflow_operation</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns durable status for one owner-scoped workflow operation.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.get_workflow_operation(
    workflow_id="workflow-example",
    operation_id="operation-example",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**operation_id:** `str` — Durable workflow operation identifier.
    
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

<details><summary><code>client.operations.<a href="src/fern/operations/client.py#L117-L154">cancel_workflow_operation</a>(...) -> Operation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Requests cancellation without workflow revision or idempotency authority.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.operations.cancel_workflow_operation(
    workflow_id="workflow-example",
    operation_id="operation-example",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**operation_id:** `str` — Durable workflow operation identifier.
    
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

## Workflow
<details><summary><code>client.workflow.<a href="src/fern/workflow/client.py#L36-L126">continue_workflow</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a workflow or advances an existing owner-scoped workflow toward the requested goal.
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
from fern import FernApi, WorkflowAuthority, WorkflowIntent, ReleaseFactInstructions, ExternalIdOverrides, MetadataOverrides, PlaylistInstruction, ReleaseNameOverrides
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflow.continue_workflow(
    idempotency_key="example-command-001",
    authority=WorkflowAuthority(
        expected_revision=1,
        workflow_id="workflow-example",
    ),
    goal="prepared",
    intent=WorkflowIntent(
        fact_instructions=ReleaseFactInstructions(
            bluray_release_id="BlurayReleaseID",
            identity=ExternalIdOverrides(),
            metadata=MetadataOverrides(),
            playlist=PlaylistInstruction(
                selected=[
                    "Selected"
                ],
                set_=True,
                use_all=True,
            ),
            release_name=ReleaseNameOverrides(),
            source_lookup="SourceLookup",
            tracker_i_ds={
                "key": "value"
            },
        ),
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

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**goal:** `WorkflowGoal` 
    
</dd>
</dl>

<dl>
<dd>

**intent:** `WorkflowIntent` 
    
</dd>
</dl>

<dl>
<dd>

**answers:** `typing.Optional[typing.List[RequiredActionAnswer]]` 
    
</dd>
</dl>

<dl>
<dd>

**approval:** `typing.Optional[UploadApproval]` 
    
</dd>
</dl>

<dl>
<dd>

**authority:** `typing.Optional[WorkflowAuthority]` 
    
</dd>
</dl>

<dl>
<dd>

**tracker_approval:** `typing.Optional[TrackerApproval]` 
    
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

<details><summary><code>client.workflow.<a href="src/fern/workflow/client.py#L128-L159">get_workflow</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the authoritative owner-scoped workflow and retained stage snapshots.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflow.get_workflow(
    workflow_id="workflow-example",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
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

<details><summary><code>client.workflow.<a href="src/fern/workflow/client.py#L161-L214">cancel_workflow</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels the current workflow using exact revision and idempotency authority.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflow.cancel_workflow(
    workflow_id="workflow-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**reason:** `typing.Optional[str]` 
    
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

<details><summary><code>client.workflow.<a href="src/fern/workflow/client.py#L216-L275">invalidate_workflow_trackers</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Invalidates selected tracker projections and their dependent workflow state.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflow.invalidate_workflow_trackers(
    workflow_id="workflow-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    reason="reason",
    tracker_ids=[
        "trackerIds"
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tracker_ids:** `typing.List[TrackerId]` 
    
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

## Uploads
<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L45-L153">create_workflow_upload</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates one owner-scoped workflow and drives it toward an upload or debug dry-run behind one durable operation.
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
from fern import FernApi, ReleaseWorkflowUploadClient, ReleaseWorkflowUploadExecution, ReleaseWorkflowUploadMode, ReleaseWorkflowUploadSource, ReleaseWorkflowUploadTrackers, ReleaseWorkflowUploadUnattended
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uploads.create_workflow_upload(
    idempotency_key="example-command-001",
    client=ReleaseWorkflowUploadClient(
        no_seed=True,
    ),
    execution=ReleaseWorkflowUploadExecution(
        mode=ReleaseWorkflowUploadMode.DEBUG,
    ),
    source=ReleaseWorkflowUploadSource(
        path="D:\\Example Release 2026",
    ),
    trackers=ReleaseWorkflowUploadTrackers(
        include=[
            "EXAMPLE"
        ],
    ),
    unattended=ReleaseWorkflowUploadUnattended(
        confirm=False,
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

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**source:** `ReleaseWorkflowUploadSource` 
    
</dd>
</dl>

<dl>
<dd>

**authority:** `typing.Optional[WorkflowAuthority]` 
    
</dd>
</dl>

<dl>
<dd>

**client:** `typing.Optional[ReleaseWorkflowUploadClient]` 
    
</dd>
</dl>

<dl>
<dd>

**descriptions:** `typing.Optional[ReleaseWorkflowUploadDescriptions]` 
    
</dd>
</dl>

<dl>
<dd>

**duplicates:** `typing.Optional[ReleaseWorkflowUploadDuplicates]` 
    
</dd>
</dl>

<dl>
<dd>

**execution:** `typing.Optional[ReleaseWorkflowUploadExecution]` 
    
</dd>
</dl>

<dl>
<dd>

**image_hosting:** `typing.Optional[ReleaseWorkflowUploadImageHosting]` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `typing.Optional[ReleaseWorkflowUploadMedia]` 
    
</dd>
</dl>

<dl>
<dd>

**preparation:** `typing.Optional[ReleaseWorkflowUploadPreparation]` 
    
</dd>
</dl>

<dl>
<dd>

**torrent:** `typing.Optional[ReleaseWorkflowUploadTorrent]` 
    
</dd>
</dl>

<dl>
<dd>

**trackers:** `typing.Optional[ReleaseWorkflowUploadTrackers]` 
    
</dd>
</dl>

<dl>
<dd>

**unattended:** `typing.Optional[ReleaseWorkflowUploadUnattended]` 
    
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

<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L155-L229">submit_workflow_upload_feedback</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolves one exact pending action and starts one new composite operation when more work can proceed.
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
from fern import FernApi, ReleaseWorkflowUploadActionIdentity, ReleaseWorkflowUploadFeedbackResponse, ReleaseWorkflowUploadDuplicateReview, ReleaseWorkflowUploadFeedbackKind
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uploads.submit_workflow_upload_feedback(
    workflow_id="workflow-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    action=ReleaseWorkflowUploadActionIdentity(
        id="action-example",
        workflow_revision=14,
    ),
    response=ReleaseWorkflowUploadFeedbackResponse(
        duplicate_review=ReleaseWorkflowUploadDuplicateReview(
            decision="ignored",
            tracker_id="EXAMPLE",
        ),
        kind=ReleaseWorkflowUploadFeedbackKind.DUPLICATE_REVIEW,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**action:** `ReleaseWorkflowUploadActionIdentity` 
    
</dd>
</dl>

<dl>
<dd>

**response:** `ReleaseWorkflowUploadFeedbackResponse` 
    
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

<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L231-L297">retry_workflow_client_injections</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retries selected client injections from retained registered tracker artifacts without resubmitting tracker uploads.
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
from fern import FernApi, ClientInjectionRetryRef, UploadResultRef
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uploads.retry_workflow_client_injections(
    workflow_id="workflow-example",
    result_id="result-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    retry=ClientInjectionRetryRef(
        result=UploadResultRef(
            id="id",
            revision=1,
        ),
        tracker_ids=[
            "trackerIds"
        ],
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**result_id:** `str` — Route-bound prior upload-result identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**retry:** `ClientInjectionRetryRef` 
    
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

<details><summary><code>client.uploads.<a href="src/fern/uploads/client.py#L299-L374">retry_workflow_uploads</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts durable upload retries for selected failed trackers from the route-bound prior result.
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
from fern.environment import FernApiEnvironment
from fern.uploads import RetryWorkflowUploadsRequestRetry, RetryWorkflowUploadsRequestRetryResult

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.uploads.retry_workflow_uploads(
    workflow_id="workflow-example",
    result_id="result-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    no_seed=True,
    retry=RetryWorkflowUploadsRequestRetry(
        result=RetryWorkflowUploadsRequestRetryResult(
            revision=1,
        ),
        tracker_ids=[
            "trackerIds"
        ],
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**result_id:** `str` — Route-bound prior upload-result identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**no_seed:** `bool` 
    
</dd>
</dl>

<dl>
<dd>

**retry:** `RetryWorkflowUploadsRequestRetry` 
    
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

## Descriptions
<details><summary><code>client.descriptions.<a href="src/fern/descriptions/client.py#L33-L110">reset_workflow_description_override</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resets one route-bound description group to its generated value.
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
from fern.environment import FernApiEnvironment
from fern.descriptions import ResetWorkflowDescriptionOverrideRequestDescriptions

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.descriptions.reset_workflow_description_override(
    workflow_id="workflow-example",
    description_id="description-example",
    group_key_path_param="overview",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    descriptions=ResetWorkflowDescriptionOverrideRequestDescriptions(
        revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**description_id:** `str` — Route-bound description-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**group_key_path_param:** `str` — Route-bound description group key.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**descriptions:** `ResetWorkflowDescriptionOverrideRequestDescriptions` 
    
</dd>
</dl>

<dl>
<dd>

**group_key:** `typing.Optional[str]` — Server supplied from the {groupKey} path parameter; compatibility values are accepted but ignored.
    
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

<details><summary><code>client.descriptions.<a href="src/fern/descriptions/client.py#L112-L188">save_workflow_description_override</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves one route-bound description group override.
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
from fern.environment import FernApiEnvironment
from fern.descriptions import SaveWorkflowDescriptionOverrideRequestOverride, SaveWorkflowDescriptionOverrideRequestOverrideDescriptions

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.descriptions.save_workflow_description_override(
    workflow_id="workflow-example",
    description_id="description-example",
    group_key="overview",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    override=SaveWorkflowDescriptionOverrideRequestOverride(
        descriptions=SaveWorkflowDescriptionOverrideRequestOverrideDescriptions(
            revision=1,
        ),
        source="source",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**description_id:** `str` — Route-bound description-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**group_key:** `str` — Route-bound description group key.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**override:** `SaveWorkflowDescriptionOverrideRequestOverride` 
    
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

## Media
<details><summary><code>client.media.<a href="src/fern/media/client.py#L42-L108">attach_workflow_media</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Attaches staged resources to the workflow's current media lineage.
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
from fern import FernApi, MediaAttachment, WorkflowResourceRef
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.attach_workflow_media(
    workflow_id="workflow-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    attachments=[
        MediaAttachment(
            kind="kind",
            purpose="purpose",
            resource=WorkflowResourceRef(
                id="id",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**attachments:** `typing.List[MediaAttachment]` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `typing.Optional[MediaArtifactSetRef]` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L110-L141">get_workflow_media_plan</a>(...) -> MediaPlan</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the safe media capture and artifact plan for the workflow.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.get_workflow_media_plan(
    workflow_id="workflow-example",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L143-L201">preview_workflow_media_frame</a>(...) -> FramePreview</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a non-authoritative frame preview at the requested timestamp.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.preview_workflow_media_frame(
    workflow_id="workflow-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    timestamp_seconds=1.1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**timestamp_seconds:** `float` 
    
</dd>
</dl>

<dl>
<dd>

**disc_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L203-L240">open_workflow_media_preview</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams a retained preview with its runtime image content type.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.open_workflow_media_preview(
    workflow_id="workflowId",
    preview_id="previewId",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**preview_id:** `str` — Retained frame-preview identifier.
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L242-L287">stage_workflow_media_resource</a>(...) -> WorkflowResourceRef</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stages one PNG, JPEG, or WebP resource of at most 20 MiB.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.stage_workflow_media_resource(
    workflow_id="workflow-example",
    if_match="\"1\"",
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L289-L340">open_workflow_media_artifact</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Streams an artifact from the exact requested media revision with its runtime image content type.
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
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.open_workflow_media_artifact(
    workflow_id="workflowId",
    media_id="mediaId",
    artifact_id="artifactId",
    revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**artifact_id:** `str` — Opaque public artifact identifier.
    
</dd>
</dl>

<dl>
<dd>

**revision:** `int` — Exact positive revision of the route-bound media artifact set.
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L342-L411">delete_workflow_media</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes retained artifacts from the route-bound media set.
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
from fern.environment import FernApiEnvironment
from fern.media import DeleteWorkflowMediaRequestMedia

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.delete_workflow_media(
    workflow_id="workflow-example",
    media_id="media-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    artifact_ids=[
        "artifactIds"
    ],
    media=DeleteWorkflowMediaRequestMedia(
        revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**artifact_ids:** `typing.List[PublicResourceId]` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `DeleteWorkflowMediaRequestMedia` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L413-L482">remove_workflow_hosted_images</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes hosted outcomes for selected route-bound media artifacts.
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
from fern.environment import FernApiEnvironment
from fern.media import RemoveWorkflowHostedImagesRequestMedia

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.remove_workflow_hosted_images(
    workflow_id="workflow-example",
    media_id="media-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    artifact_ids=[
        "artifactIds"
    ],
    media=RemoveWorkflowHostedImagesRequestMedia(
        revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**artifact_ids:** `typing.List[PublicResourceId]` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `RemoveWorkflowHostedImagesRequestMedia` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L484-L558">retry_workflow_image_host</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a durable retry for a prior image-hosting failure.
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
from fern.environment import FernApiEnvironment
from fern.media import RetryWorkflowImageHostRequestMedia

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.retry_workflow_image_host(
    workflow_id="workflow-example",
    media_id="media-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    artifact_ids=[
        "artifactIds"
    ],
    host="host",
    media=RetryWorkflowImageHostRequestMedia(
        revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**artifact_ids:** `typing.List[PublicResourceId]` 
    
</dd>
</dl>

<dl>
<dd>

**host:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `RetryWorkflowImageHostRequestMedia` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L560-L632">upload_workflow_images</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts durable image-hosting work for selected artifacts in the route-bound media set.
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
from fern.environment import FernApiEnvironment
from fern.media import UploadWorkflowImagesRequestMedia

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.upload_workflow_images(
    workflow_id="workflow-example",
    media_id="media-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    media=UploadWorkflowImagesRequestMedia(
        revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**media:** `UploadWorkflowImagesRequestMedia` 
    
</dd>
</dl>

<dl>
<dd>

**artifact_ids:** `typing.Optional[typing.List[PublicResourceId]]` 
    
</dd>
</dl>

<dl>
<dd>

**host:** `typing.Optional[str]` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L634-L703">reorder_workflow_media</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Establishes the exact artifact order for the route-bound media set.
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
from fern.environment import FernApiEnvironment
from fern.media import ReorderWorkflowMediaRequestMedia

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.reorder_workflow_media(
    workflow_id="workflow-example",
    media_id="media-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    artifact_ids=[
        "artifactIds"
    ],
    media=ReorderWorkflowMediaRequestMedia(
        revision=1,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**artifact_ids:** `typing.List[PublicResourceId]` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `ReorderWorkflowMediaRequestMedia` 
    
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

<details><summary><code>client.media.<a href="src/fern/media/client.py#L705-L779">select_workflow_media</a>(...) -> ReleaseWorkflowCurrent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes selected artifacts in the route-bound media set.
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
from fern.environment import FernApiEnvironment
from fern.media import SelectWorkflowMediaRequestMedia

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.media.select_workflow_media(
    workflow_id="workflow-example",
    media_id="media-example",
    if_match="\"1\"",
    idempotency_key="example-command-001",
    artifact_ids=[
        "artifactIds"
    ],
    media=SelectWorkflowMediaRequestMedia(
        revision=1,
    ),
    selected=True,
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

**workflow_id:** `str` — Owner-scoped workflow identifier.
    
</dd>
</dl>

<dl>
<dd>

**media_id:** `str` — Route-bound media artifact-set identifier.
    
</dd>
</dl>

<dl>
<dd>

**if_match:** `str` — Optimistic workflow revision authority. Send the current ETag value returned by a workflow response.
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` — One stable key per logical mutation. Reuse it only when retrying that same logical request.
    
</dd>
</dl>

<dl>
<dd>

**artifact_ids:** `typing.List[PublicResourceId]` 
    
</dd>
</dl>

<dl>
<dd>

**media:** `SelectWorkflowMediaRequestMedia` 
    
</dd>
</dl>

<dl>
<dd>

**selected:** `bool` 
    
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

