# Reference
## ServiceDiscovery
<details><summary><code>client.service_discovery.<a href="src/fern/service_discovery/client.py#L25-L50">get_open_api_contract</a>() -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.service_discovery.get_open_api_contract()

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

<details><summary><code>client.service_discovery.<a href="src/fern/service_discovery/client.py#L52-L77">get_agent_skills</a>() -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Anonymous stable Markdown navigation guide. Dynamic Task discovery remains in the task-type JSON APIs.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.service_discovery.get_agent_skills()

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

## Authentication
<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L32-L67">login</a>(...) -> LoginResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchange a username or email address and password for a time-limited Bearer token. Copy the response token into the Authorize dialog.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.login(
    username="researcher",
    password="your-password",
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

**username:** `str` — Username or email address
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L69-L94">logout</a>() -> LogoutResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clear the auth cookie for the caller. A request authenticated with a Bearer token or API key also invalidates every token for the current user. A cookie-authenticated request is rejected with 403 unless it also presents a Bearer token (CSRF gate).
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.logout()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L96-L121">get_current_user</a>() -> CurrentUser</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accepts the same HttpOnly session cookie, Bearer token, or API key as other authenticated reads. A missing, expired, or invalid credential returns the generic 401 response.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.get_current_user()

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

<details><summary><code>client.authentication.<a href="src/fern/authentication/client.py#L123-L148">get_session_token</a>() -> SessionToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accepts a same-origin session cookie or existing Bearer token. API keys cannot be exchanged for the stronger web-session credential.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.authentication.get_session_token()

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

## Task types
<details><summary><code>client.task_types.<a href="src/fern/task_types/client.py#L28-L51">list_task_types</a>() -> TaskCatalog</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.task_types.list_task_types()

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

<details><summary><code>client.task_types.<a href="src/fern/task_types/client.py#L53-L80">get_task_type</a>(...) -> TaskTypeDetail</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.task_types.get_task_type(
    name="gremlin",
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

<details><summary><code>client.task_types.<a href="src/fern/task_types/client.py#L82-L113">get_task_parameter_schema</a>(...) -> TaskParameterSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the Draft 2020-12 JSON Schema declared under parameters in the enabled TaskType's owning task.yaml. This route is anonymous and is the canonical machine-readable parameter reference.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.task_types.get_task_parameter_schema(
    task_type="task_type",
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

**task_type:** `str` 
    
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

## Runner access
<details><summary><code>client.runner_access.<a href="src/fern/runner_access/client.py#L29-L52">get_runner_access</a>() -> GetRunnerAccessResponse</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.runner_access.get_runner_access()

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

<details><summary><code>client.runner_access.<a href="src/fern/runner_access/client.py#L54-L87">request_runner_access</a>(...)</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.runner_access.request_runner_access(
    policy_id="policy_id",
    reason="reason",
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

**policy_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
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

<details><summary><code>client.runner_access.<a href="src/fern/runner_access/client.py#L89-L111">admin_runner_access_policies</a>()</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.runner_access.admin_runner_access_policies()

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

<details><summary><code>client.runner_access.<a href="src/fern/runner_access/client.py#L113-L141">admin_runner_access_policy_detail</a>(...)</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.runner_access.admin_runner_access_policy_detail(
    policy_id="policy_id",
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

**policy_id:** `str` 
    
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

<details><summary><code>client.runner_access.<a href="src/fern/runner_access/client.py#L143-L177">admin_runner_access_events</a>(...)</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.runner_access.admin_runner_access_events()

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

**policy_id:** `typing.Optional[str]` 
    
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

<details><summary><code>client.runner_access.<a href="src/fern/runner_access/client.py#L179-L210">admin_clear_runner_suspension</a>(...)</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.runner_access.admin_clear_runner_suspension(
    user_id=1,
    policy_id="policy_id",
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

**user_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**policy_id:** `str` 
    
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

## Infrastructure
<details><summary><code>client.infrastructure.<a href="src/fern/infrastructure/client.py#L26-L53">get_infrastructure_readiness</a>() -> InfrastructureReadiness</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a safe grouped projection for authenticated users. Administrators also receive component evidence. Infrastructure readiness is independent from Runner readiness and transient capacity.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.infrastructure.get_infrastructure_readiness()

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

<details><summary><code>client.infrastructure.<a href="src/fern/infrastructure/client.py#L55-L82">refresh_infrastructure_readiness</a>() -> InfrastructureReadiness</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Admin-only manual execution of all bounded infrastructure probes.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.infrastructure.refresh_infrastructure_readiness()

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

## GPU credits
<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L32-L57">get_current_gpu_credit</a>() -> GpuCreditSummary</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Credits reset to the monthly grant at each UTC calendar-month boundary with no rollover. One credit is 60 GPU-seconds. Queue and CPU time are not charged.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.get_current_gpu_credit()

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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L59-L88">admin_get_user_gpu_credit</a>(...) -> GpuCreditSummary</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_get_user_gpu_credit(
    user_id=1,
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

**user_id:** `int` 
    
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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L90-L141">admin_adjust_user_gpu_credit</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a compensating ledger entry. Existing grants, usage, and adjustments cannot be edited or deleted. Identical retries reuse the original entry.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_adjust_user_gpu_credit(
    user_id=1,
    gpu_seconds=1,
    reason="reason",
    idempotency_key="idempotency_key",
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

**user_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**gpu_seconds:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` 
    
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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L143-L189">admin_set_user_gpu_allowance</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the future grant policy and appends an immutable delta for the current UTC month. Identical retries reuse the original entry.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_set_user_gpu_allowance(
    user_id=1,
    monthly_gpu_seconds=1,
    idempotency_key="idempotency_key",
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

**user_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**monthly_gpu_seconds:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `str` 
    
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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L191-L235">admin_reset_user_gpu_credit</a>(...) -> GpuCreditResetResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Appends one `admin_reset` ledger entry so the user's current-period remaining balance equals their effective monthly allowance (in either direction). Usage and prior adjustments are never modified or deleted, and GPU permission is unchanged. An already-at-allowance balance reports changed=false and appends a durable zero-value marker that reserves the idempotency key. Identical retries reuse the original entry.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_reset_user_gpu_credit(
    user_id=1,
    reason="reason",
    idempotency_key="idempotency_key",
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

**user_id:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `GpuCreditReset` 
    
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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L237-L273">admin_reset_all_gpu_credits</a>(...) -> GpuCreditResetAllResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Applies the reset independently to every current non-deleted account, respecting per-user allowance overrides and leaving GPU permission unchanged. All per-user entries are written in one transaction and share one batch identifier; identical retries append nothing.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_reset_all_gpu_credits(
    reason="reason",
    idempotency_key="idempotency_key",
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

**request:** `GpuCreditReset` 
    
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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L275-L300">admin_get_gpu_credit_reconciliation</a>() -> GpuCreditReconciliation</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_get_gpu_credit_reconciliation()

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

<details><summary><code>client.gpu_credits.<a href="src/fern/gpu_credits/client.py#L302-L329">admin_reconcile_gpu_credit_usage</a>() -> GpuCreditReconciliation</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Settles a lost GPU finish callback with one best-effort `scontrol show job <jobid>` query. Terminal controller state plus a trustworthy runtime settles usage; anything ambiguous is marked for review. No `sacct`/SlurmDBD accounting dependency.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.gpu_credits.admin_reconcile_gpu_credit_usage()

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

## Tasks
<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L34-L66">get_current_user_metrics</a>(...) -> UserMetrics</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Bounded aggregation over the authenticated user's persisted Tasks only. One window parameter selects the period; the endpoint never reports another user's Tasks.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.get_current_user_metrics()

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

**window:** `typing.Optional[GetCurrentUserMetricsRequestWindow]` 
    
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L68-L126">submit_task</a>(...) -> TaskStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submit uploads explicitly bound to named task input roles. Runner parameters are flat string fields named params[parameter_name]. The optional workspace field is a JSON-encoded version-2 workspace document. Accepted responses include the stable task ID and links for status and result discovery; Location also points to the status endpoint.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.submit_task(
    files=["example_files"],
    task_type="task_type",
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

**task_type:** `str` — Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.
    
</dd>
</dl>

<dl>
<dd>

**files:** `typing.Optional[typing.List[core.File]]` — Input files; requirements depend on the selected task type.
    
</dd>
</dl>

<dl>
<dd>

**input_roles:** `typing.Optional[typing.List[str]]` — Role ID corresponding positionally to each multipart files part.
    
</dd>
</dl>

<dl>
<dd>

**input_paths:** `typing.Optional[typing.List[str]]` — Optional relative paths corresponding to files, used by multi-file task types.
    
</dd>
</dl>

<dl>
<dd>

**workspace:** `typing.Optional[str]` — Optional JSON-encoded version-2 workspace document.
    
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L128-L190">preflight_task</a>(...) -> TaskPreflight</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs the same Core security, task contract, and current admission checks as submission. It does not create a Task, persist uploaded bytes, consume GPU credits, or enqueue work.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.preflight_task(
    task_type_path_param="task_type",
    files=["example_files"],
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

**task_type_path_param:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**files:** `typing.Optional[typing.List[core.File]]` — Input files; requirements depend on the selected task type.
    
</dd>
</dl>

<dl>
<dd>

**input_roles:** `typing.Optional[typing.List[str]]` — Role ID corresponding positionally to each multipart files part.
    
</dd>
</dl>

<dl>
<dd>

**input_paths:** `typing.Optional[typing.List[str]]` — Optional relative paths corresponding to files, used by multi-file task types.
    
</dd>
</dl>

<dl>
<dd>

**task_type:** `typing.Optional[str]` — Enabled task-type name from GET /compute/api/types; omitted when it is supplied by the request path.
    
</dd>
</dl>

<dl>
<dd>

**workspace:** `typing.Optional[str]` — Optional JSON-encoded version-2 workspace document.
    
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L192-L221">get_task_status</a>(...) -> TaskStatus</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.get_task_status(
    task_id="0123456789abcdef0123456789abcdef",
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

**task_id:** `TaskId` 
    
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L223-L250">cancel_task</a>(...) -> TaskStatus</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.cancel_task(
    task_id="0123456789abcdef0123456789abcdef",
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

**task_id:** `TaskId` 
    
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L252-L279">delete_task</a>(...) -> TaskStatus</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.delete_task(
    task_id="0123456789abcdef0123456789abcdef",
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

**task_id:** `TaskId` 
    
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

<details><summary><code>client.tasks.<a href="src/fern/tasks/client.py#L281-L310">delete_tasks</a>(...) -> typing.Dict[str, typing.List[str]]</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tasks.delete_tasks(
    md5sums=[
        "0123456789abcdef0123456789abcdef"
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

**md5sums:** `typing.List[TaskId]` 
    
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

## Tools
<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L34-L59">list_tools</a>() -> ListToolsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Authenticated progressive discovery. COLD runtime families remain available and start on first demand.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.list_tools()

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

<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L61-L88">get_tool</a>(...) -> ToolType</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.get_tool(
    name="structure_inspect",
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

<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L90-L119">get_tool_parameter_schema</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.get_tool_parameter_schema(
    tool_type="tool_type",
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

**tool_type:** `str` 
    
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

<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L121-L186">submit_tool_call</a>(...) -> ToolCallStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Uploads and same-user completed Task artifacts must be bound to named Tool input roles. Idempotency-Key is scoped to the authenticated user and Tool while the ephemeral call exists.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.submit_tool_call(
    name="structure_inspect",
    files=["example_files"],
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**idempotency_key:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[str]` — JSON-encoded parameter object validated against the Tool schema.
    
</dd>
</dl>

<dl>
<dd>

**files:** `typing.Optional[typing.List[core.File]]` 
    
</dd>
</dl>

<dl>
<dd>

**file_roles:** `typing.Optional[typing.List[str]]` — Named role corresponding to each uploaded file.
    
</dd>
</dl>

<dl>
<dd>

**artifact_references:** `typing.Optional[typing.List[str]]` — Same-user completed Task artifact references.
    
</dd>
</dl>

<dl>
<dd>

**artifact_roles:** `typing.Optional[typing.List[str]]` 
    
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

<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L188-L219">get_tool_call_status</a>(...) -> ToolCallStatus</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The caller must already know the ephemeral call ID. There is no Tool call history/list API.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.get_tool_call_status(
    tool_call_id="tool_call_id",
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

**tool_call_id:** `ToolCallId` 
    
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

<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L221-L250">get_tool_call_results</a>(...) -> ToolResultManifest</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.get_tool_call_results(
    tool_call_id="tool_call_id",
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

**tool_call_id:** `ToolCallId` 
    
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

<details><summary><code>client.tools.<a href="src/fern/tools/client.py#L252-L293">download_tool_output</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.tools.download_tool_output(
    tool_call_id="tool_call_id",
    output_id="output_id",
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

**tool_call_id:** `ToolCallId` 
    
</dd>
</dl>

<dl>
<dd>

**output_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**index:** `typing.Optional[int]` 
    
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

## Results
<details><summary><code>client.results.<a href="src/fern/results/client.py#L30-L59">get_results</a>(...) -> ResultManifest</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.get_results(
    task_id="0123456789abcdef0123456789abcdef",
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

**task_id:** `TaskId` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L61-L105">get_result_artifact</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Only files published by the finalized result manifest are available. Artifacts default to attachment; set download=0 to request inline delivery under the server sandbox policy.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.get_result_artifact(
    task_id="task_id",
    path="path",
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

**task_id:** `TaskId` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Slash-preserving artifact path from the manifest
    
</dd>
</dl>

<dl>
<dd>

**download:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L107-L153">get_result_logical_file</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Resolves a logical expected-file identity and index through the finalized manifest; clients do not construct filesystem paths.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.get_result_logical_file(
    task_id="task_id",
    file_id="file_id",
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

**task_id:** `TaskId` 
    
</dd>
</dl>

<dl>
<dd>

**file_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**index:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**download:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L155-L189">get_result_storyboard</a>(...) -> str</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Serves only the deployment-controlled Storyboard entrypoint declared by the task type, never task output code.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.get_result_storyboard(
    task_id="task_id",
    asset="asset",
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

**task_id:** `TaskId` 
    
</dd>
</dl>

<dl>
<dd>

**asset:** `str` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L191-L244">get_result_projection</a>(...) -> ArrayProjection</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Parses or decompresses a manifest-approved source once and returns the complete selected projection or rejects it. JSON selectors are bounded dot-separated object fields and non-negative array indices. Numeric JSON scalars use shape [] and one flattened data value. Categorical projections are tightly bounded JSON/CSV/TSV string vectors; NPY and NPZ remain numeric-only.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.get_result_projection(
    task_id="0123456789abcdef0123456789abcdef",
    path="path",
    max_elements=1,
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

**task_id:** `TaskId` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — Slash-preserving JSON/CSV/TSV/NPY/NPZ artifact path from the manifest
    
</dd>
</dl>

<dl>
<dd>

**max_elements:** `int` — Caller ceiling; the request fails rather than returning a partial projection when the selected value is larger.
    
</dd>
</dl>

<dl>
<dd>

**key:** `typing.Optional[str]` — Required bounded JSON path, CSV/TSV column, or NPZ array key
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[GetResultProjectionRequestKind]` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L246-L295">get_result_table</a>(...) -> TablePage</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reads a manifest-approved CSV or TSV artifact with bounded rows, columns, and cell lengths.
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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.get_result_table(
    task_id="0123456789abcdef0123456789abcdef",
    path="path",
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

**task_id:** `TaskId` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**matrix:** `typing.Optional[bool]` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L297-L325">request_results_archive</a>(...)</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.request_results_archive(
    task_id="0123456789abcdef0123456789abcdef",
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

**task_id:** `TaskId` 
    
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

<details><summary><code>client.results.<a href="src/fern/results/client.py#L327-L356">download_results</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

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
    api_key="<X-API-Key>",
    environment=FernApiEnvironment.DEFAULT,
)

client.results.download_results(
    task_id="task_id",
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

**task_id:** `TaskId` 
    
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

