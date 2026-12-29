# Reference
## Workflows
<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L39-L88">list_repo_workflows</a>(...) -> ListRepoWorkflowsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the workflows in a repository. Anyone with read access to the repository can use this endpoint.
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

client.workflows.list_repo_workflows(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L90-L134">get_workflow</a>(...) -> Workflow</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific workflow. You can replace workflow_id with the workflow file name.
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

client.workflows.get_workflow(
    owner="owner",
    repo="repo",
    workflow_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**workflow_id:** `GetWorkflowRequestWorkflowId` — The ID of the workflow or the workflow file name.
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L136-L179">disable_workflow</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disables a workflow and sets the state of the workflow to disabled_manually.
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

client.workflows.disable_workflow(
    owner="owner",
    repo="repo",
    workflow_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**workflow_id:** `DisableWorkflowRequestWorkflowId` — The ID of the workflow or the workflow file name.
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L181-L224">enable_workflow</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enables a workflow and sets the state of the workflow to active.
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

client.workflows.enable_workflow(
    owner="owner",
    repo="repo",
    workflow_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**workflow_id:** `EnableWorkflowRequestWorkflowId` — The ID of the workflow or the workflow file name.
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L226-L281">create_workflow_dispatch</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Manually triggers a GitHub Actions workflow run. The workflow must be configured to support the workflow_dispatch event.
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

client.workflows.create_workflow_dispatch(
    owner="owner",
    repo="repo",
    workflow_id=1,
    ref="example_value",
    inputs={
        "key": "value"
    },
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**workflow_id:** `CreateWorkflowDispatchRequestWorkflowId` — The ID of the workflow or the workflow file name.
    
</dd>
</dl>

<dl>
<dd>

**ref:** `str` — The git reference for the workflow. The reference can be a branch or tag name.
    
</dd>
</dl>

<dl>
<dd>

**inputs:** `typing.Optional[typing.Dict[str, str]]` — Input keys and values configured in the workflow file. The maximum number of properties is 10.
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L283-L361">list_workflow_runs</a>(...) -> ListWorkflowRunsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all workflow runs for a workflow. You can replace workflow_id with the workflow file name.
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

client.workflows.list_workflow_runs(
    owner="owner",
    repo="repo",
    workflow_id=1,
    actor="example_value",
    branch="example_value",
    event="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**workflow_id:** `ListWorkflowRunsRequestWorkflowId` — The ID of the workflow or the workflow file name.
    
</dd>
</dl>

<dl>
<dd>

**actor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**branch:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**event:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ListWorkflowRunsRequestStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.workflows.<a href="src/fern/workflows/client.py#L363-L407">get_workflow_usage</a>(...) -> WorkflowUsage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the number of billable minutes used by a specific workflow during the current billing cycle.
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

client.workflows.get_workflow_usage(
    owner="owner",
    repo="repo",
    workflow_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**workflow_id:** `GetWorkflowUsageRequestWorkflowId` — The ID of the workflow or the workflow file name.
    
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

## Workflow Runs
<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L37-L109">list_workflow_runs_for_repo</a>(...) -> ListWorkflowRunsForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all workflow runs for a repository. Anyone with read access to the repository can use this endpoint.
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

client.workflow_runs.list_workflow_runs_for_repo(
    owner="owner",
    repo="repo",
    actor="example_value",
    branch="example_value",
    event="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**actor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**branch:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**event:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ListWorkflowRunsForRepoRequestStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L111-L150">get_workflow_run</a>(...) -> WorkflowRun</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific workflow run.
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

client.workflow_runs.get_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L152-L190">delete_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a specific workflow run. Anyone with write access to the repository can use this endpoint.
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

client.workflow_runs.delete_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L192-L230">approve_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approves a workflow run for a pull request from a public fork of a first time contributor.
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

client.workflow_runs.approve_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L232-L271">get_workflow_run_approvals</a>(...) -> typing.List[EnvironmentApproval]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Anyone with read access to the repository can use this endpoint.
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

client.workflow_runs.get_workflow_run_approvals(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L273-L324">get_workflow_run_attempt</a>(...) -> WorkflowRun</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific workflow run attempt.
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

client.workflow_runs.get_workflow_run_attempt(
    owner="owner",
    repo="repo",
    run_id=1,
    attempt_number=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**attempt_number:** `int` — The attempt number of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L326-L376">download_workflow_run_attempt_logs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a redirect URL to download an archive of log files for a specific workflow run attempt.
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

client.workflow_runs.download_workflow_run_attempt_logs(
    owner="owner",
    repo="repo",
    run_id=1,
    attempt_number=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**attempt_number:** `int` — The attempt number of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L378-L416">cancel_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels a workflow run using its id.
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

client.workflow_runs.cancel_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L418-L483">review_custom_gates_for_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approve or reject custom deployment protection rules for a workflow run.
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
from fern.workflow_runs import ReviewCustomGatesForRunRequestState

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflow_runs.review_custom_gates_for_run(
    owner="owner",
    repo="repo",
    run_id=1,
    environment_name="example_value",
    state=ReviewCustomGatesForRunRequestState.APPROVED,
    comment="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**environment_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `ReviewCustomGatesForRunRequestState` 
    
</dd>
</dl>

<dl>
<dd>

**comment:** `typing.Optional[str]` 
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L485-L523">force_cancel_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Force cancels a workflow run. Use this endpoint to force cancel a workflow run that is not responding to a normal cancel request.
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

client.workflow_runs.force_cancel_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L525-L563">download_workflow_run_logs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a redirect URL to download an archive of log files for a workflow run. This link expires after 1 minute.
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

client.workflow_runs.download_workflow_run_logs(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L565-L603">delete_workflow_run_logs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes all logs for a workflow run.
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

client.workflow_runs.delete_workflow_run_logs(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L605-L644">get_pending_deployments</a>(...) -> typing.List[PendingDeployment]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get all deployment environments for a workflow run that are waiting for protection rules to pass.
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

client.workflow_runs.get_pending_deployments(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L646-L712">review_pending_deployments</a>(...) -> typing.List[Deployment]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approve or reject pending deployments that are waiting on approval by a required reviewer.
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
from fern.workflow_runs import ReviewPendingDeploymentsRequestState

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.workflow_runs.review_pending_deployments(
    owner="owner",
    repo="repo",
    run_id=1,
    environment_ids=[
        10
    ],
    state=ReviewPendingDeploymentsRequestState.APPROVED,
    comment="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**environment_ids:** `typing.List[int]` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `ReviewPendingDeploymentsRequestState` 
    
</dd>
</dl>

<dl>
<dd>

**comment:** `str` 
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L714-L763">rerun_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-runs your workflow run using its id.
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

client.workflow_runs.rerun_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
    enable_debug_logging=True,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**enable_debug_logging:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L765-L814">rerun_failed_jobs</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-run all of the failed jobs and their dependent jobs in a workflow run using the id of the workflow run.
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

client.workflow_runs.rerun_failed_jobs(
    owner="owner",
    repo="repo",
    run_id=1,
    enable_debug_logging=True,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**enable_debug_logging:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.workflow_runs.<a href="src/fern/workflow_runs/client.py#L816-L855">get_workflow_run_usage</a>(...) -> WorkflowRunUsage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the number of billable minutes and total run time for a specific workflow run.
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

client.workflow_runs.get_workflow_run_usage(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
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

## Jobs
<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L32-L89">list_jobs_for_workflow_run</a>(...) -> ListJobsForWorkflowRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists jobs for a workflow run. Anyone with read access to the repository can use this endpoint.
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

client.jobs.list_jobs_for_workflow_run(
    owner="owner",
    repo="repo",
    run_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**filter:** `typing.Optional[ListJobsForWorkflowRunRequestFilter]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L91-L150">list_jobs_for_workflow_run_attempt</a>(...) -> ListJobsForWorkflowRunAttemptResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists jobs for a specific workflow run attempt.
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

client.jobs.list_jobs_for_workflow_run_attempt(
    owner="owner",
    repo="repo",
    run_id=1,
    attempt_number=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**attempt_number:** `int` — The attempt number of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L152-L190">get_job_for_workflow_run</a>(...) -> Job</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific job in a workflow run.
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

client.jobs.get_job_for_workflow_run(
    owner="owner",
    repo="repo",
    job_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `int` 
    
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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L192-L231">download_job_logs_for_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a redirect URL to download a plain text file of logs for a workflow job. This link expires after 1 minute.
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

client.jobs.download_job_logs_for_workflow_run(
    owner="owner",
    repo="repo",
    job_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `int` 
    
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

<details><summary><code>client.jobs.<a href="src/fern/jobs/client.py#L233-L281">rerun_job_for_workflow_run</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-run a job and its dependent jobs in a workflow run.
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

client.jobs.rerun_job_for_workflow_run(
    owner="owner",
    repo="repo",
    job_id=1,
    enable_debug_logging=True,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**job_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**enable_debug_logging:** `typing.Optional[bool]` 
    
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

## Artifacts
<details><summary><code>client.artifacts.<a href="src/fern/artifacts/client.py#L29-L82">list_artifacts_for_repo</a>(...) -> ListArtifactsForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all artifacts for a repository.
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

client.artifacts.list_artifacts_for_repo(
    owner="owner",
    repo="repo",
    name="Example Title",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.artifacts.<a href="src/fern/artifacts/client.py#L84-L123">get_artifact</a>(...) -> Artifact</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific artifact for a workflow run.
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

client.artifacts.get_artifact(
    owner="owner",
    repo="repo",
    artifact_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**artifact_id:** `int` — The unique identifier of the artifact.
    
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

<details><summary><code>client.artifacts.<a href="src/fern/artifacts/client.py#L125-L163">delete_artifact</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an artifact for a workflow run.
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

client.artifacts.delete_artifact(
    owner="owner",
    repo="repo",
    artifact_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**artifact_id:** `int` — The unique identifier of the artifact.
    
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

<details><summary><code>client.artifacts.<a href="src/fern/artifacts/client.py#L165-L216">download_artifact</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a redirect URL to download an archive for a repository. The archive_format must be zip.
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
from fern.artifacts import DownloadArtifactRequestArchiveFormat

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.artifacts.download_artifact(
    owner="owner",
    repo="repo",
    artifact_id=1,
    archive_format=DownloadArtifactRequestArchiveFormat.ZIP,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**artifact_id:** `int` — The unique identifier of the artifact.
    
</dd>
</dl>

<dl>
<dd>

**archive_format:** `DownloadArtifactRequestArchiveFormat` 
    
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

<details><summary><code>client.artifacts.<a href="src/fern/artifacts/client.py#L218-L276">list_workflow_run_artifacts</a>(...) -> ListWorkflowRunArtifactsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists artifacts for a workflow run.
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

client.artifacts.list_workflow_run_artifacts(
    owner="owner",
    repo="repo",
    run_id=1,
    name="Example Title",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `int` — The unique identifier of the workflow run.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

## Cache
<details><summary><code>client.cache.<a href="src/fern/cache/client.py#L29-L100">list_actions_caches</a>(...) -> ListActionsCachesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the GitHub Actions caches for a repository.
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

client.cache.list_actions_caches(
    owner="owner",
    repo="repo",
    ref="example_value",
    key="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**ref:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[ListActionsCachesRequestSort]` 
    
</dd>
</dl>

<dl>
<dd>

**direction:** `typing.Optional[ListActionsCachesRequestDirection]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.cache.<a href="src/fern/cache/client.py#L102-L150">delete_actions_cache_by_key</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes one or more GitHub Actions caches for a repository, using a complete cache key.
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

client.cache.delete_actions_cache_by_key(
    owner="owner",
    repo="repo",
    key="example_value",
    ref="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ref:** `typing.Optional[str]` 
    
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

<details><summary><code>client.cache.<a href="src/fern/cache/client.py#L152-L189">delete_actions_cache_by_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a GitHub Actions cache for a repository, using a cache ID.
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

client.cache.delete_actions_cache_by_id(
    owner="owner",
    repo="repo",
    cache_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**cache_id:** `int` 
    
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

<details><summary><code>client.cache.<a href="src/fern/cache/client.py#L191-L226">get_actions_cache_usage</a>(...) -> ActionsCacheUsage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets GitHub Actions cache usage for a repository.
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

client.cache.get_actions_cache_usage(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

## Secrets
<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L36-L85">list_repo_secrets</a>(...) -> ListRepoSecretsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all secrets available in a repository without revealing their encrypted values.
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

client.secrets.list_repo_secrets(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L87-L122">get_repo_public_key</a>(...) -> ActionsPublicKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets your public key, which you need to encrypt secrets.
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

client.secrets.get_repo_public_key(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L124-L163">get_repo_secret</a>(...) -> ActionsSecret</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a single repository secret without revealing its encrypted value.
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

client.secrets.get_repo_secret(
    owner="owner",
    repo="repo",
    secret_name="secret_name",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L165-L220">create_or_update_repo_secret</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates a repository secret with an encrypted value.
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

client.secrets.create_or_update_repo_secret(
    owner="owner",
    repo="repo",
    secret_name="secret_name",
    encrypted_value="example_value",
    key_id="500123",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
</dd>
</dl>

<dl>
<dd>

**encrypted_value:** `typing.Optional[str]` — Value for your secret, encrypted with LibSodium using the public key.
    
</dd>
</dl>

<dl>
<dd>

**key_id:** `typing.Optional[str]` — ID of the key you used to encrypt the secret.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L222-L260">delete_repo_secret</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a secret in a repository using the secret name.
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

client.secrets.delete_repo_secret(
    owner="owner",
    repo="repo",
    secret_name="secret_name",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L262-L311">list_repo_org_secrets</a>(...) -> ListRepoOrgSecretsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all organization secrets shared with a repository without revealing their encrypted values.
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

client.secrets.list_repo_org_secrets(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L313-L357">list_org_secrets</a>(...) -> ListOrgSecretsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all secrets available in an organization without revealing their encrypted values.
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

client.secrets.list_org_secrets(
    org="org",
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L359-L390">get_org_public_key</a>(...) -> ActionsPublicKey</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets your public key, which you need to encrypt secrets.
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

client.secrets.get_org_public_key(
    org="org",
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

**org:** `str` — The organization name.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L392-L427">get_org_secret</a>(...) -> OrgActionsSecret</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a single organization secret without revealing its encrypted value.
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

client.secrets.get_org_secret(
    org="org",
    secret_name="secret_name",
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L429-L493">create_or_update_org_secret</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates an organization secret with an encrypted value.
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
from fern.secrets import CreateOrUpdateOrgSecretRequestVisibility

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.secrets.create_or_update_org_secret(
    org="org",
    secret_name="secret_name",
    encrypted_value="example_value",
    key_id="500123",
    visibility=CreateOrUpdateOrgSecretRequestVisibility.ALL,
    selected_repository_ids=[
        10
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
</dd>
</dl>

<dl>
<dd>

**encrypted_value:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**key_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[CreateOrUpdateOrgSecretRequestVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**selected_repository_ids:** `typing.Optional[typing.List[int]]` 
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L495-L529">delete_org_secret</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a secret in an organization using the secret name.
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

client.secrets.delete_org_secret(
    org="org",
    secret_name="secret_name",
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L531-L580">list_selected_repos_for_org_secret</a>(...) -> ListSelectedReposForOrgSecretResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all repositories that have been selected when the visibility for repository access to a secret is set to selected.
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

client.secrets.list_selected_repos_for_org_secret(
    org="org",
    secret_name="secret_name",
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L582-L626">set_selected_repos_for_org_secret</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces all repositories for an organization secret when the visibility for repository access is set to selected.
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

client.secrets.set_selected_repos_for_org_secret(
    org="org",
    secret_name="secret_name",
    selected_repository_ids=[
        10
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — The name of the secret.
    
</dd>
</dl>

<dl>
<dd>

**selected_repository_ids:** `typing.List[int]` 
    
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

## Variables
<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L30-L79">list_repo_variables</a>(...) -> ListRepoVariablesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all repository variables.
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

client.variables.list_repo_variables(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L81-L123">create_repo_variable</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a repository variable that you can reference in a GitHub Actions workflow.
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

client.variables.create_repo_variable(
    owner="owner",
    repo="repo",
    name="Example Title",
    value="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `str` 
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L125-L164">get_repo_variable</a>(...) -> ActionsVariable</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific variable in a repository.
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

client.variables.get_repo_variable(
    owner="owner",
    repo="repo",
    name="name",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The name of the variable.
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L166-L204">delete_repo_variable</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a repository variable using the variable name.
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

client.variables.delete_repo_variable(
    owner="owner",
    repo="repo",
    name="name",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The name of the variable.
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L206-L259">update_repo_variable</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates a repository variable that you can reference in a GitHub Actions workflow.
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

client.variables.update_repo_variable(
    owner="owner",
    repo="repo",
    name_path_param="name",
    name="Example Title",
    value="example_value",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**name_path_param:** `str` — The name of the variable.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**value:** `typing.Optional[str]` 
    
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

## Self-Hosted Runners
<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L45-L98">list_self_hosted_runners_for_repo</a>(...) -> ListSelfHostedRunnersForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all self-hosted runners configured in a repository.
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

client.self_hosted_runners.list_self_hosted_runners_for_repo(
    owner="owner",
    repo="repo",
    name="Example Title",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L100-L141">get_self_hosted_runner_for_repo</a>(...) -> SelfHostedRunner</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific self-hosted runner configured in a repository.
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

client.self_hosted_runners.get_self_hosted_runner_for_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L143-L183">delete_self_hosted_runner_from_repo</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Forces the removal of a self-hosted runner from a repository.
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

client.self_hosted_runners.delete_self_hosted_runner_from_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L185-L220">list_runner_applications_for_repo</a>(...) -> typing.List[RunnerApplication]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists binaries for the runner application that you can download.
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

client.self_hosted_runners.list_runner_applications_for_repo(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L222-L257">create_registration_token_for_repo</a>(...) -> AuthenticationToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a token that you can pass to the config script for a self-hosted runner.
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

client.self_hosted_runners.create_registration_token_for_repo(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L259-L294">create_remove_token_for_repo</a>(...) -> AuthenticationToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a token that you can pass to remove a self-hosted runner from a repository.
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

client.self_hosted_runners.create_remove_token_for_repo(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L296-L337">list_labels_for_self_hosted_runner_for_repo</a>(...) -> ListLabelsForSelfHostedRunnerForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all labels for a self-hosted runner configured in a repository.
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

client.self_hosted_runners.list_labels_for_self_hosted_runner_for_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L339-L389">add_custom_labels_to_self_hosted_runner_for_repo</a>(...) -> AddCustomLabelsToSelfHostedRunnerForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds custom labels to a self-hosted runner configured in a repository.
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

client.self_hosted_runners.add_custom_labels_to_self_hosted_runner_for_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
    labels=[
        "example_value"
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L391-L441">set_custom_labels_for_self_hosted_runner_for_repo</a>(...) -> SetCustomLabelsForSelfHostedRunnerForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove all previous custom labels and set the new custom labels for a specific self-hosted runner.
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

client.self_hosted_runners.set_custom_labels_for_self_hosted_runner_for_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
    labels=[
        "example_value"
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L443-L484">remove_all_custom_labels_from_self_hosted_runner_for_repo</a>(...) -> RemoveAllCustomLabelsFromSelfHostedRunnerForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove all custom labels from a self-hosted runner configured in a repository.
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

client.self_hosted_runners.remove_all_custom_labels_from_self_hosted_runner_for_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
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

<details><summary><code>client.self_hosted_runners.<a href="src/fern/self_hosted_runners/client.py#L486-L536">remove_custom_label_from_self_hosted_runner_for_repo</a>(...) -> RemoveCustomLabelFromSelfHostedRunnerForRepoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Remove a custom label from a self-hosted runner configured in a repository.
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

client.self_hosted_runners.remove_custom_label_from_self_hosted_runner_for_repo(
    owner="owner",
    repo="repo",
    runner_id=1,
    name="Example Title",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**runner_id:** `int` — Unique identifier of the self-hosted runner.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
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

## Permissions
<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L39-L74">get_github_actions_permissions_repo</a>(...) -> ActionsRepositoryPermissions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the GitHub Actions permissions policy for a repository.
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

client.permissions.get_github_actions_permissions_repo(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L76-L133">set_github_actions_permissions_repo</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the GitHub Actions permissions policy for enabling GitHub Actions and allowed actions and reusable workflows in the repository.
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
from fern import FernApi, ActionsRepositoryPermissionsAllowedActions
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.permissions.set_github_actions_permissions_repo(
    owner="owner",
    repo="repo",
    enabled=True,
    allowed_actions=ActionsRepositoryPermissionsAllowedActions.ALL,
    selected_actions_url="https://www.example.com",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ActionsRepositoryPermissions` 
    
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

<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L135-L172">get_github_actions_default_workflow_permissions_repo</a>(...) -> ActionsDefaultWorkflowPermissions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the default workflow permissions granted to the GITHUB_TOKEN when running workflows in a repository.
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

client.permissions.get_github_actions_default_workflow_permissions_repo(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L174-L231">set_github_actions_default_workflow_permissions_repo</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the default workflow permissions granted to the GITHUB_TOKEN when running workflows in a repository.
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
from fern import FernApi, ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.permissions.set_github_actions_default_workflow_permissions_repo(
    owner="owner",
    repo="repo",
    default_workflow_permissions=ActionsDefaultWorkflowPermissionsDefaultWorkflowPermissions.READ,
    can_approve_pull_request_reviews=True,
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ActionsDefaultWorkflowPermissions` 
    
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

<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L233-L264">get_github_actions_permissions_org</a>(...) -> ActionsOrganizationPermissions</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the GitHub Actions permissions policy for repositories and allowed actions and reusable workflows in an organization.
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

client.permissions.get_github_actions_permissions_org(
    org="org",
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

**org:** `str` — The organization name.
    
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

<details><summary><code>client.permissions.<a href="src/fern/permissions/client.py#L266-L326">set_github_actions_permissions_org</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the GitHub Actions permissions policy for repositories and allowed actions and reusable workflows in an organization.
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
from fern import FernApi, ActionsOrganizationPermissionsEnabledRepositories, ActionsOrganizationPermissionsAllowedActions
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.permissions.set_github_actions_permissions_org(
    org="org",
    enabled_repositories=ActionsOrganizationPermissionsEnabledRepositories.ALL,
    selected_repositories_url="https://www.example.com",
    allowed_actions=ActionsOrganizationPermissionsAllowedActions.ALL,
    selected_actions_url="https://www.example.com",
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**request:** `ActionsOrganizationPermissions` 
    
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

## OIDC
<details><summary><code>client.oidc.<a href="src/fern/oidc/client.py#L30-L65">get_custom_oidc_sub_claim_for_repo</a>(...) -> OidcCustomSub</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the customization template for an OpenID Connect (OIDC) subject claim.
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

client.oidc.get_custom_oidc_sub_claim_for_repo(
    owner="owner",
    repo="repo",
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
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

<details><summary><code>client.oidc.<a href="src/fern/oidc/client.py#L67-L115">set_custom_oidc_sub_claim_for_repo</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the customization template for an OpenID Connect (OIDC) subject claim.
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

client.oidc.set_custom_oidc_sub_claim_for_repo(
    owner="owner",
    repo="repo",
    use_default=True,
    include_claim_keys=[
        "example_value"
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

**owner:** `str` — The account owner of the repository.
    
</dd>
</dl>

<dl>
<dd>

**repo:** `str` — The name of the repository without the .git extension.
    
</dd>
</dl>

<dl>
<dd>

**request:** `OidcCustomSub` 
    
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

<details><summary><code>client.oidc.<a href="src/fern/oidc/client.py#L117-L148">get_custom_oidc_sub_claim_for_org</a>(...) -> OidcCustomSubOrg</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets the customization template for an OpenID Connect (OIDC) subject claim for an organization.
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

client.oidc.get_custom_oidc_sub_claim_for_org(
    org="org",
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

**org:** `str` — The organization name.
    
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

<details><summary><code>client.oidc.<a href="src/fern/oidc/client.py#L150-L189">set_custom_oidc_sub_claim_for_org</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates or updates the customization template for an OpenID Connect (OIDC) subject claim for an organization.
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

client.oidc.set_custom_oidc_sub_claim_for_org(
    org="org",
    include_claim_keys=[
        "example_value"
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**request:** `OidcCustomSubOrg` 
    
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

## Self-Hosted Runner Groups
<details><summary><code>client.self_hosted_runner_groups.<a href="src/fern/self_hosted_runner_groups/client.py#L36-L80">list_self_hosted_runner_groups_for_org</a>(...) -> ListSelfHostedRunnerGroupsForOrgResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists all self-hosted runner groups configured in an organization.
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

client.self_hosted_runner_groups.list_self_hosted_runner_groups_for_org(
    org="org",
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**per_page:** `typing.Optional[int]` — The number of results per page (max 100).
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — The page number of the results to fetch.
    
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

<details><summary><code>client.self_hosted_runner_groups.<a href="src/fern/self_hosted_runner_groups/client.py#L82-L143">create_self_hosted_runner_group_for_org</a>(...) -> RunnerGroup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new self-hosted runner group for an organization.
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
from fern.self_hosted_runner_groups import CreateSelfHostedRunnerGroupForOrgRequestVisibility

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.self_hosted_runner_groups.create_self_hosted_runner_group_for_org(
    org="org",
    name="Example Title",
    visibility=CreateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED,
    selected_repository_ids=[
        10
    ],
    runners=[
        10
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[CreateSelfHostedRunnerGroupForOrgRequestVisibility]` 
    
</dd>
</dl>

<dl>
<dd>

**selected_repository_ids:** `typing.Optional[typing.List[int]]` 
    
</dd>
</dl>

<dl>
<dd>

**runners:** `typing.Optional[typing.List[int]]` 
    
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

<details><summary><code>client.self_hosted_runner_groups.<a href="src/fern/self_hosted_runner_groups/client.py#L145-L182">get_self_hosted_runner_group_for_org</a>(...) -> RunnerGroup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gets a specific self-hosted runner group for an organization.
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

client.self_hosted_runner_groups.get_self_hosted_runner_group_for_org(
    org="org",
    runner_group_id=1,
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**runner_group_id:** `int` — Unique identifier of the self-hosted runner group.
    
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

<details><summary><code>client.self_hosted_runner_groups.<a href="src/fern/self_hosted_runner_groups/client.py#L184-L220">delete_self_hosted_runner_group_from_org</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a self-hosted runner group from an organization.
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

client.self_hosted_runner_groups.delete_self_hosted_runner_group_from_org(
    org="org",
    runner_group_id=1,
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**runner_group_id:** `int` — Unique identifier of the self-hosted runner group.
    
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

<details><summary><code>client.self_hosted_runner_groups.<a href="src/fern/self_hosted_runner_groups/client.py#L222-L275">update_self_hosted_runner_group_for_org</a>(...) -> RunnerGroup</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the name and visibility of a self-hosted runner group in an organization.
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
from fern.self_hosted_runner_groups import UpdateSelfHostedRunnerGroupForOrgRequestVisibility

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.self_hosted_runner_groups.update_self_hosted_runner_group_for_org(
    org="org",
    runner_group_id=1,
    name="Example Title",
    visibility=UpdateSelfHostedRunnerGroupForOrgRequestVisibility.SELECTED,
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

**org:** `str` — The organization name.
    
</dd>
</dl>

<dl>
<dd>

**runner_group_id:** `int` — Unique identifier of the self-hosted runner group.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**visibility:** `typing.Optional[UpdateSelfHostedRunnerGroupForOrgRequestVisibility]` 
    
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

