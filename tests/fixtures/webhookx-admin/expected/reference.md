# Reference
<details><summary><code>client.<a href="src/fern/client.py#L127-L147">get_webhook_x_information</a>() -> GetResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.get_webhook_x_information()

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

<details><summary><code>client.<a href="src/fern/client.py#L149-L171">get_current_license_information</a>() -> GetLicenseResponse</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.get_current_license_information()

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

## Workspace
<details><summary><code>client.workspace.<a href="src/fern/workspace/client.py#L33-L102">list_workspaces</a>(...) -> GetWorkspacesResponseOne</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace.list_workspaces()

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

**page_no:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetWorkspacesRequestSort]` — Only id.asc and id.desc are supported.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — name filter
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[GetWorkspacesRequestCreatedAt]` — created_at filter (unix time in milliseconds).
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` — 
    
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

<details><summary><code>client.workspace.<a href="src/fern/workspace/client.py#L104-L154">create_a_workspace</a>(...) -> Workspace</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace.create_a_workspace()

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

**request:** `Workspace` 
    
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

<details><summary><code>client.workspace.<a href="src/fern/workspace/client.py#L156-L180">retrieve_a_workspace</a>(...) -> Workspace</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace.retrieve_a_workspace(
    id="id",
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

**id:** `str` 
    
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

<details><summary><code>client.workspace.<a href="src/fern/workspace/client.py#L182-L238">update_a_workspace</a>(...) -> Workspace</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace.update_a_workspace(
    id_="id",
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

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Workspace` 
    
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

<details><summary><code>client.workspace.<a href="src/fern/workspace/client.py#L240-L263">delete_a_workspace</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.workspace.delete_a_workspace(
    id="id",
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

**id:** `str` 
    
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

## Endpoint
<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L36-L117">list_endpoints</a>(...) -> GetWorkspacesWsIdEndpointsResponseOne</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.endpoint.list_endpoints(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**page_no:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetWorkspacesWsIdEndpointsRequestSort]` — Only id.asc and id.desc are supported.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — name filter
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — enabled filter
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt]` — created_at filter (unix time in milliseconds).
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` — 
    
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

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L119-L196">create_a_endpoint</a>(...) -> Endpoint</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.endpoint.create_a_endpoint(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**request:** `Endpoint` 
    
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

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L198-L228">retrieve_a_endpoint</a>(...) -> Endpoint</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.endpoint.retrieve_a_endpoint(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L230-L312">update_a_endpoint</a>(...) -> Endpoint</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.endpoint.update_a_endpoint(
    ws_id="default",
    id_="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Endpoint` 
    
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

<details><summary><code>client.endpoint.<a href="src/fern/endpoint/client.py#L314-L343">delete_a_endpoint</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.endpoint.delete_a_endpoint(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

## Attempt
<details><summary><code>client.attempt.<a href="src/fern/attempt/client.py#L30-L116">list_webhook_attempts</a>(...) -> GetWorkspacesWsIdAttemptsResponseOne</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.attempt.list_webhook_attempts(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**page_no:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetWorkspacesWsIdAttemptsRequestSort]` — Only id.asc and id.desc are supported.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt]` — created_at filter (unix time in milliseconds).
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `typing.Optional[str]` — event_id filter
    
</dd>
</dl>

<dl>
<dd>

**endpoint_id:** `typing.Optional[str]` — endpoint_id filter
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — status filter
    
</dd>
</dl>

<dl>
<dd>

**attempted_at:** `typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt]` — attempted_at filter (unix time in milliseconds).
    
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

<details><summary><code>client.attempt.<a href="src/fern/attempt/client.py#L118-L148">retrieve_a_webhook_attempt</a>(...) -> Attempt</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.attempt.retrieve_a_webhook_attempt(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

## Event
<details><summary><code>client.event.<a href="src/fern/event/client.py#L33-L114">list_events</a>(...) -> GetWorkspacesWsIdEventsResponseOne</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.event.list_events(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**page_no:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetWorkspacesWsIdEventsRequestSort]` — Only id.asc and id.desc are supported.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt]` — created_at filter (unix time in milliseconds).
    
</dd>
</dl>

<dl>
<dd>

**event_type:** `typing.Optional[str]` — event_type filter
    
</dd>
</dl>

<dl>
<dd>

**unique_id:** `typing.Optional[str]` — unique_id filter
    
</dd>
</dl>

<dl>
<dd>

**ingested_at:** `typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt]` — ingested_at filter (unix time in milliseconds).
    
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

<details><summary><code>client.event.<a href="src/fern/event/client.py#L116-L181">create_an_event</a>(...) -> Event</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.event.create_an_event(
    ws_id="default",
    event_type="event_type",
    data={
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**request:** `Event` 
    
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

<details><summary><code>client.event.<a href="src/fern/event/client.py#L183-L213">retrieve_an_event</a>(...) -> Event</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.event.retrieve_an_event(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

<details><summary><code>client.event.<a href="src/fern/event/client.py#L215-L249">manually_retry_an_event</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.event.manually_retry_an_event(
    ws_id="default",
    id="id",
    endpoint_id="endpoint_id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**endpoint_id:** `str` 
    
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

## Source
<details><summary><code>client.source.<a href="src/fern/source/client.py#L36-L117">list_sources</a>(...) -> GetWorkspacesWsIdSourcesResponseOne</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.source.list_sources(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**page_no:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetWorkspacesWsIdSourcesRequestSort]` — Only id.asc and id.desc are supported.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — name filter
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — enabled filter
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[GetWorkspacesWsIdSourcesRequestCreatedAt]` — created_at filter (unix time in milliseconds).
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` — 
    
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

<details><summary><code>client.source.<a href="src/fern/source/client.py#L119-L196">create_a_source</a>(...) -> Source</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SourceConfig, HttpSourceConfig
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.source.create_a_source(
    ws_id="default",
    config=SourceConfig(
        http=HttpSourceConfig(),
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**request:** `Source` 
    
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

<details><summary><code>client.source.<a href="src/fern/source/client.py#L198-L228">retrieve_a_source</a>(...) -> Source</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.source.retrieve_a_source(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

<details><summary><code>client.source.<a href="src/fern/source/client.py#L230-L312">update_a_source</a>(...) -> Source</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi, SourceConfig, HttpSourceConfig
from fern.environment import FernApiEnvironment

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.source.update_a_source(
    ws_id="default",
    id_="id",
    config=SourceConfig(
        http=HttpSourceConfig(),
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Source` 
    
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

<details><summary><code>client.source.<a href="src/fern/source/client.py#L314-L341">delete_a_source</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.source.delete_a_source(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

## Plugin
<details><summary><code>client.plugin.<a href="src/fern/plugin/client.py#L33-L124">list_plugins</a>(...) -> GetWorkspacesWsIdPluginsResponseOne</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.plugin.list_plugins(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**page_no:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[GetWorkspacesWsIdPluginsRequestSort]` — Only id.asc and id.desc are supported.
    
</dd>
</dl>

<dl>
<dd>

**after:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — A cursor for use in pagination.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — name filter
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — enabled filter
    
</dd>
</dl>

<dl>
<dd>

**created_at:** `typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt]` — created_at filter (unix time in milliseconds).
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` — 
    
</dd>
</dl>

<dl>
<dd>

**endpoint_id:** `typing.Optional[str]` — endpoint_id filter
    
</dd>
</dl>

<dl>
<dd>

**source_id:** `typing.Optional[str]` — source_id filter
    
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

<details><summary><code>client.plugin.<a href="src/fern/plugin/client.py#L126-L195">create_a_plugin</a>(...) -> Plugin</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.plugin.create_a_plugin(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**request:** `Plugin` 
    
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

<details><summary><code>client.plugin.<a href="src/fern/plugin/client.py#L197-L227">retrieve_a_plugin</a>(...) -> Plugin</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.plugin.retrieve_a_plugin(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

<details><summary><code>client.plugin.<a href="src/fern/plugin/client.py#L229-L303">update_a_plugin</a>(...) -> Plugin</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.plugin.update_a_plugin(
    ws_id="default",
    id_="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `Plugin` 
    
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

<details><summary><code>client.plugin.<a href="src/fern/plugin/client.py#L305-L332">delete_a_plugin</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.plugin.delete_a_plugin(
    ws_id="default",
    id="id",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` 
    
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

## Declarative
<details><summary><code>client.declarative.<a href="src/fern/declarative/client.py#L30-L67">sync_declarative_configuration</a>(...)</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.declarative.sync_declarative_configuration(
    ws_id="default",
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

**ws_id:** `str` — The workspace id
    
</dd>
</dl>

<dl>
<dd>

**endpoints:** `typing.Optional[typing.List[ConfigurationEndpointsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**sources:** `typing.Optional[typing.List[ConfigurationSourcesItem]]` 
    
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

<details><summary><code>client.declarative.<a href="src/fern/declarative/client.py#L69-L96">dump_declarative_configuration</a>(...) -> str</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.declarative.dump_declarative_configuration(
    ws_id="ws_id",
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

**ws_id:** `str` — The workspace id
    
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

## Debug
<details><summary><code>client.debug.<a href="src/fern/debug/client.py#L26-L50">responds_the_pprof_html_page_listing_the_available_profiles</a>() -> str</code></summary>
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
    environment=FernApiEnvironment.DEFAULT,
)

client.debug.responds_the_pprof_html_page_listing_the_available_profiles()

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

<details><summary><code>client.debug.<a href="src/fern/debug/client.py#L52-L79">responds_a_specific_pprof_profile</a>(...)</code></summary>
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
from fern.debug import GetDebugPprofProfileRequestProfile

client = FernApi(
    environment=FernApiEnvironment.DEFAULT,
)

client.debug.responds_a_specific_pprof_profile(
    profile=GetDebugPprofProfileRequestProfile.ALLOCS,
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

**profile:** `GetDebugPprofProfileRequestProfile` 
    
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

