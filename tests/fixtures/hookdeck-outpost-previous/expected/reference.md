# Reference
## Health
<details><summary><code>client.health.<a href="src/fern/health/client.py#L26-L56">check</a>() -> HealthCheckResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Health check endpoint that reports the status of all workers.

> This endpoint is only available for **self-hosted** Outpost deployments. Managed Outpost health is monitored by Hookdeck.

Returns HTTP 200 when all workers are healthy, or HTTP 503 if any worker has failed.

Note: Error details are not exposed for security reasons. Check application logs for detailed error information.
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

client.health.check()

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

## Configuration
<details><summary><code>client.configuration.<a href="src/fern/configuration/client.py#L29-L56">get_managed_config</a>() -> ManagedConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns managed Outpost configuration values.

This endpoint is only available for the managed version.
In self-hosted deployments, configuration is controlled through environment variables instead.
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

client.configuration.get_managed_config()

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

<details><summary><code>client.configuration.<a href="src/fern/configuration/client.py#L58-L407">update_managed_config</a>(...) -> ManagedConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates one or more managed Outpost configuration values. Null values clear the configuration and reverts to Outpost default behavior.

This endpoint is only available for the managed version.
In self-hosted deployments, configuration is controlled through environment variables instead.

Only the supported configuration keys are accepted.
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

client.configuration.update_managed_config(
    destinations_webhook_mode="default",
    topics="user.created,user.updated",
    topics_allow_wildcards="false",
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

**request:** `ManagedConfig` 
    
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

## Tenants
<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L35-L90">list_tenants</a>(...) -> TenantPaginatedResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List all tenants with cursor-based pagination.

> When self-hosting this endpoint requires Redis with RediSearch module (e.g., `redis/redis-stack-server`).
If RediSearch is not available, this endpoint returns `501 Not Implemented`.

When authenticated with a Tenant JWT, returns only the authenticated tenant.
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

client.tenants.list_tenants()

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

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter tenants by ID(s). Use bracket notation for multiple values (e.g., `id[0]=t1&id[1]=t2` or `id[]=t1&id[]=t2`).
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of tenants to return per page (1-100, default 20).
    
</dd>
</dl>

<dl>
<dd>

**dir:** `typing.Optional[ListTenantsRequestDir]` — Sort direction.
    
</dd>
</dl>

<dl>
<dd>

**next:** `typing.Optional[str]` — Cursor for the next page of results. Mutually exclusive with `prev`.
    
</dd>
</dl>

<dl>
<dd>

**prev:** `typing.Optional[str]` — Cursor for the previous page of results. Mutually exclusive with `next`.
    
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

<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L92-L121">get_tenant</a>(...) -> Tenant</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details for a specific tenant.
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

client.tenants.get_tenant(
    tenant_id="tenant_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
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

<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L123-L162">upsert_tenant</a>(...) -> Tenant</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Idempotently creates or updates a tenant. Required before associating destinations.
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

client.tenants.upsert_tenant(
    tenant_id="tenant_id",
    metadata={
        "name": "Acme Inc."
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, typing.Optional[str]]]` — Optional key/value metadata to store with the tenant.
    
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

<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L164-L195">delete_tenant</a>(...) -> SuccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the tenant and all associated destinations.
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

client.tenants.delete_tenant(
    tenant_id="tenant_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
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

<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L197-L235">get_tenant_portal_url</a>(...) -> PortalRedirect</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a redirect URL containing a JWT to authenticate the user with the portal. Requires Admin API Key.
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

client.tenants.get_tenant_portal_url(
    tenant_id="tenant_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**theme:** `typing.Optional[GetTenantPortalUrlRequestTheme]` — Optional theme preference for the portal.
    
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

<details><summary><code>client.tenants.<a href="src/fern/tenants/client.py#L237-L268">get_tenant_token</a>(...) -> TenantToken</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a JWT token scoped to the tenant for safe browser API calls. Requires Admin API Key.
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

client.tenants.get_tenant_token(
    tenant_id="tenant_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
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

## Events
<details><summary><code>client.events.<a href="src/fern/events/client.py#L30-L115">list_events</a>(...) -> EventPaginatedResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a list of events.

When authenticated with a Tenant JWT, returns only events belonging to that tenant.
When authenticated with Admin API Key, returns events across all tenants. Use `tenant_id` query parameter to filter by tenant.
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

client.events.list_events()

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

**id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter events by ID(s). Use bracket notation for multiple values (e.g., `id[0]=abc&id[1]=def`).
    
</dd>
</dl>

<dl>
<dd>

**tenant_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Filter events by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
If not provided with API key auth, returns events from all tenants.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter events by matched destination ID(s). Returns events that were routed to the specified destination(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).
    
</dd>
</dl>

<dl>
<dd>

**topic:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter events by topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).
    
</dd>
</dl>

<dl>
<dd>

**time:** `typing.Optional[Operator]` — Filter events by time range using comparison operators.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of items per page (default 100, max 1000).
    
</dd>
</dl>

<dl>
<dd>

**next:** `typing.Optional[str]` — Cursor for next page of results.
    
</dd>
</dl>

<dl>
<dd>

**prev:** `typing.Optional[str]` — Cursor for previous page of results.
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[ListEventsRequestOrderBy]` — Field to sort by.
    
</dd>
</dl>

<dl>
<dd>

**dir:** `typing.Optional[ListEventsRequestDir]` — Sort direction.
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L117-L158">get_event</a>(...) -> Event</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details for a specific event.

When authenticated with a Tenant JWT, only events belonging to that tenant can be accessed.
When authenticated with Admin API Key, events from any tenant can be accessed.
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

client.events.get_event(
    event_id="event_id",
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

**event_id:** `str` — The ID of the event.
    
</dd>
</dl>

<dl>
<dd>

**tenant_id:** `typing.Optional[str]` — Filter by tenant ID. Returns 404 if the event does not belong to the specified tenant. Ignored when using Tenant JWT authentication.
    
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

## Attempts
<details><summary><code>client.attempts.<a href="src/fern/attempts/client.py#L32-L136">list_attempts</a>(...) -> AttemptPaginatedResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a paginated list of attempts.

When authenticated with a Tenant JWT, returns only attempts belonging to that tenant.
When authenticated with Admin API Key, returns attempts across all tenants. Use `tenant_id` query parameter to filter by tenant.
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

client.attempts.list_attempts()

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

**tenant_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Filter attempts by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
If not provided with API key auth, returns attempts from all tenants.
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter attempts by destination ID(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).
    
</dd>
</dl>

<dl>
<dd>

**destination_type:** `typing.Optional[ListAttemptsRequestDestinationType]` — Filter attempts by destination type(s). Use bracket notation for multiple values (e.g., `destination_type[0]=webhook&destination_type[1]=aws_sqs`).
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ListAttemptsRequestStatus]` — Filter attempts by status.
    
</dd>
</dl>

<dl>
<dd>

**topic:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter attempts by event topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).
    
</dd>
</dl>

<dl>
<dd>

**time:** `typing.Optional[Operator]` — Filter attempts by event time range using comparison operators.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of items per page (default 100, max 1000).
    
</dd>
</dl>

<dl>
<dd>

**next:** `typing.Optional[str]` — Cursor for next page of results.
    
</dd>
</dl>

<dl>
<dd>

**prev:** `typing.Optional[str]` — Cursor for previous page of results.
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
- `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
- `event.data`: Include full event with payload data
- `response_data`: Include response body and headers
- `destination`: Include the full destination object
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[ListAttemptsRequestOrderBy]` — Field to sort by.
    
</dd>
</dl>

<dl>
<dd>

**dir:** `typing.Optional[ListAttemptsRequestDir]` — Sort direction.
    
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

<details><summary><code>client.attempts.<a href="src/fern/attempts/client.py#L138-L189">get_attempt</a>(...) -> Attempt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details for a specific attempt.

When authenticated with a Tenant JWT, only attempts belonging to that tenant can be accessed.
When authenticated with Admin API Key, attempts from any tenant can be accessed.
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

client.attempts.get_attempt(
    attempt_id="attempt_id",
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

**attempt_id:** `str` — The ID of the attempt.
    
</dd>
</dl>

<dl>
<dd>

**tenant_id:** `typing.Optional[str]` — Filter by tenant ID. Returns 404 if the attempt does not belong to the specified tenant. Ignored when using Tenant JWT authentication.
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
- `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
- `event.data`: Include full event with payload data
- `response_data`: Include response body and headers
- `destination`: Include the full destination object
    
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

## Destinations
<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L39-L83">list_tenant_destinations</a>(...) -> typing.List[Destination]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Return a list of the destinations for the tenant. The endpoint is not paged.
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

client.destinations.list_tenant_destinations(
    tenant_id="tenant_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[ListTenantDestinationsRequestType]` — Filter destinations by type(s). Use bracket notation for multiple values (e.g., `type[0]=webhook&type[1]=aws_sqs`).
    
</dd>
</dl>

<dl>
<dd>

**topics:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter destinations by supported topic(s). Use bracket notation for multiple values (e.g., `topics[0]=user.created&topics[1]=user.deleted`).
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L85-L126">create_tenant_destination</a>(...) -> Destination</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new destination for the tenant. The request body structure depends on the `type`.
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
from fern import FernApi, DestinationCreate_Webhook, TopicsZero, WebhookConfig
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.destinations.create_tenant_destination(
    tenant_id="tenant_id",
    request=DestinationCreate_Webhook(
        topics=TopicsZero.ALL,
        config=WebhookConfig(
            url="https://example.com/webhooks/user",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**request:** `DestinationCreate` 
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L128-L163">get_tenant_destination</a>(...) -> Destination</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details for a specific destination.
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

client.destinations.get_tenant_destination(
    tenant_id="tenant_id",
    destination_id="destination_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L165-L202">delete_tenant_destination</a>(...) -> SuccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a specific destination.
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

client.destinations.delete_tenant_destination(
    tenant_id="tenant_id",
    destination_id="destination_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L204-L249">update_tenant_destination</a>(...) -> Destination</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Updates the configuration of an existing destination. The request body structure depends on the destination's `type`. Type itself cannot be updated. May return an OAuth redirect URL for certain types.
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
from fern import FernApi, DestinationUpdate_Webhook
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.destinations.update_tenant_destination(
    tenant_id="tenant_id",
    destination_id="destination_id",
    request=DestinationUpdate_Webhook(),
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
</dd>
</dl>

<dl>
<dd>

**request:** `DestinationUpdate` 
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L251-L288">enable_tenant_destination</a>(...) -> Destination</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Enables a previously disabled destination.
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

client.destinations.enable_tenant_destination(
    tenant_id="tenant_id",
    destination_id="destination_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L290-L327">disable_tenant_destination</a>(...) -> Destination</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disables a previously enabled destination.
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

client.destinations.disable_tenant_destination(
    tenant_id="tenant_id",
    destination_id="destination_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L329-L426">list_tenant_destination_attempts</a>(...) -> AttemptPaginatedResult</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves a paginated list of attempts scoped to a specific destination.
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

client.destinations.list_tenant_destination_attempts(
    tenant_id="tenant_id",
    destination_id="destination_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter attempts by event ID(s). Use bracket notation for multiple values (e.g., `event_id[0]=e1&event_id[1]=e2`).
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[ListTenantDestinationAttemptsRequestStatus]` — Filter attempts by status.
    
</dd>
</dl>

<dl>
<dd>

**topic:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter attempts by event topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).
    
</dd>
</dl>

<dl>
<dd>

**time:** `typing.Optional[Operator]` — Filter attempts by event time range using comparison operators.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Number of items per page (default 100, max 1000).
    
</dd>
</dl>

<dl>
<dd>

**next:** `typing.Optional[str]` — Cursor for next page of results.
    
</dd>
</dl>

<dl>
<dd>

**prev:** `typing.Optional[str]` — Cursor for previous page of results.
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
- `event`: Include event summary (id, topic, time, eligible_for_retry, metadata)
- `event.data`: Include full event with payload data
- `response_data`: Include response body and headers
- `destination`: Include the full destination object
    
</dd>
</dl>

<dl>
<dd>

**order_by:** `typing.Optional[ListTenantDestinationAttemptsRequestOrderBy]` — Field to sort by.
    
</dd>
</dl>

<dl>
<dd>

**dir:** `typing.Optional[ListTenantDestinationAttemptsRequestDir]` — Sort direction.
    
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

<details><summary><code>client.destinations.<a href="src/fern/destinations/client.py#L428-L482">get_tenant_destination_attempt</a>(...) -> Attempt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieves details for a specific attempt scoped to a destination.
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

client.destinations.get_tenant_destination_attempt(
    tenant_id="tenant_id",
    destination_id="destination_id",
    attempt_id="attempt_id",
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

**tenant_id:** `str` — The ID of the tenant. Required when using AdminApiKey authentication.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination.
    
</dd>
</dl>

<dl>
<dd>

**attempt_id:** `str` — The ID of the attempt.
    
</dd>
</dl>

<dl>
<dd>

**include:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` 

Fields to include in the response. Use bracket notation for multiple values (e.g., `include[0]=event&include[1]=response_data`).
- `event`: Include event summary
- `event.data`: Include full event with payload data
- `response_data`: Include response body and headers
- `destination`: Include the full destination object
    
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

## Publish
<details><summary><code>client.publish.<a href="src/fern/publish/client.py#L30-L107">event</a>(...) -> PublishResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publishes an event to the specified topic, potentially routed to a specific destination. Requires Admin API Key.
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

client.publish.event(
    id="evt_abc123xyz789",
    tenant_id="tenant_123",
    topic="user.created",
    eligible_for_retry=True,
    metadata={
        "source": "crm"
    },
    data={
        "user_id": "userid",
        "status": "active"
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

**data:** `typing.Dict[str, typing.Any]` — Any JSON payload for the event data.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — Optional. A unique identifier for the event. If not provided, a ID will be generated.
    
</dd>
</dl>

<dl>
<dd>

**tenant_id:** `typing.Optional[str]` — The ID of the tenant to publish for.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `typing.Optional[str]` — Optional. Route event to a specific destination.
    
</dd>
</dl>

<dl>
<dd>

**topic:** `typing.Optional[str]` — Topic name for the event. Required if Outpost has been configured with topics.
    
</dd>
</dl>

<dl>
<dd>

**eligible_for_retry:** `typing.Optional[bool]` — Should event delivery be retried on failure.
    
</dd>
</dl>

<dl>
<dd>

**time:** `typing.Optional[datetime.datetime]` — Optional. Custom timestamp for the event. If not provided, defaults to the current time.
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` — Any key-value string pairs for metadata.
    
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

## Retry
<details><summary><code>client.retry.<a href="src/fern/retry/client.py#L29-L69">event</a>(...) -> SuccessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Triggers a retry for delivering an event to a destination. The event must exist and the destination must be enabled and match the event's topic.

When authenticated with a Tenant JWT, only events belonging to that tenant can be retried.
When authenticated with Admin API Key, events from any tenant can be retried.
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

client.retry.event(
    event_id="evt_abc123xyz789",
    destination_id="des_webhook_123",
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

**event_id:** `str` — The ID of the event to retry.
    
</dd>
</dl>

<dl>
<dd>

**destination_id:** `str` — The ID of the destination to deliver to.
    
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

## Schemas
<details><summary><code>client.schemas.<a href="src/fern/schemas/client.py#L27-L53">list_destination_type_schemas</a>() -> typing.List[DestinationTypeSchema]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of JSON-based input schemas for each available destination type.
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

client.schemas.list_destination_type_schemas()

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

<details><summary><code>client.schemas.<a href="src/fern/schemas/client.py#L55-L88">get_destination_type_schema</a>(...) -> DestinationTypeSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the input schema for a specific destination type.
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
from fern.schemas import GetDestinationTypeSchemaRequestType

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.schemas.get_destination_type_schema(
    type=GetDestinationTypeSchemaRequestType.WEBHOOK,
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

**type:** `GetDestinationTypeSchemaRequestType` — The type of the destination.
    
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

## Topics
<details><summary><code>client.topics.<a href="src/fern/topics/client.py#L25-L49">list_topics</a>() -> typing.List[str]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a list of available event topics configured in the Outpost instance.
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

client.topics.list_topics()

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

## Metrics
<details><summary><code>client.metrics.<a href="src/fern/metrics/client.py#L35-L126">get_event_metrics</a>(...) -> MetricsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns aggregated event publish metrics. Supports time bucketing via granularity,
dimensional grouping, and filtering.

**Measures:** `count`, `rate`

**Dimensions:** `tenant_id` (admin-only), `topic`, `destination_id`

**Filters:** `tenant_id` (admin-only), `topic`, `destination_id`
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
from fern.metrics import GetEventMetricsRequestTime, GetEventMetricsRequestMeasuresZero
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metrics.get_event_metrics(
    time=GetEventMetricsRequestTime(
        start=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        end=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    ),
    measures=GetEventMetricsRequestMeasuresZero.COUNT,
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

**time:** `GetEventMetricsRequestTime` — Time range for the metrics query.
    
</dd>
</dl>

<dl>
<dd>

**measures:** `GetEventMetricsRequestMeasures` — Measures to compute. At least one required. `rate` is events/second throughput. Use bracket notation for multiple values (e.g., `measures[0]=count`).
    
</dd>
</dl>

<dl>
<dd>

**granularity:** `typing.Optional[str]` 

Time bucketing granularity. Pattern: `<number><unit>`.
Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
When omitted, returns a single aggregate row per dimension combination.
    
</dd>
</dl>

<dl>
<dd>

**dimensions:** `typing.Optional[GetEventMetricsRequestDimensions]` — Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=topic&dimensions[1]=destination_id`).
    
</dd>
</dl>

<dl>
<dd>

**filters_topic:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).
    
</dd>
</dl>

<dl>
<dd>

**filters_destination_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).
    
</dd>
</dl>

<dl>
<dd>

**filters_tenant_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).
    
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

<details><summary><code>client.metrics.<a href="src/fern/metrics/client.py#L128-L246">get_attempt_metrics</a>(...) -> MetricsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns aggregated delivery attempt metrics. Supports time bucketing via granularity,
dimensional grouping, and filtering.

**Measures:** `count`, `successful_count`, `failed_count`, `error_rate`,
`first_attempt_count`, `retry_count`, `manual_retry_count`, `avg_attempt_number`,
`rate`, `successful_rate`, `failed_rate`

**Dimensions:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

**Filters:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`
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
from fern.metrics import GetAttemptMetricsRequestTime, GetAttemptMetricsRequestMeasuresZero
import datetime

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.metrics.get_attempt_metrics(
    time=GetAttemptMetricsRequestTime(
        start=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        end=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    ),
    measures=GetAttemptMetricsRequestMeasuresZero.COUNT,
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

**time:** `GetAttemptMetricsRequestTime` — Time range for the metrics query.
    
</dd>
</dl>

<dl>
<dd>

**measures:** `GetAttemptMetricsRequestMeasures` — Measures to compute. At least one required. Rate measures (`rate`, `successful_rate`, `failed_rate`) are throughput in events/second. Use bracket notation for multiple values (e.g., `measures[0]=count&measures[1]=error_rate`).
    
</dd>
</dl>

<dl>
<dd>

**granularity:** `typing.Optional[str]` 

Time bucketing granularity. Pattern: `<number><unit>`.
Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
When omitted, returns a single aggregate row per dimension combination.
    
</dd>
</dl>

<dl>
<dd>

**dimensions:** `typing.Optional[GetAttemptMetricsRequestDimensions]` — Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=status&dimensions[1]=destination_id`).
    
</dd>
</dl>

<dl>
<dd>

**filters_destination_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).
    
</dd>
</dl>

<dl>
<dd>

**filters_destination_type:** `typing.Optional[GetAttemptMetricsRequestFiltersDestinationType]` — Filter by destination type(s). Use bracket notation for multiple values (e.g., `filters[destination_type][0]=webhook&filters[destination_type][1]=aws_sqs`).
    
</dd>
</dl>

<dl>
<dd>

**filters_topic:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).
    
</dd>
</dl>

<dl>
<dd>

**filters_status:** `typing.Optional[GetAttemptMetricsRequestFiltersStatus]` — Filter by attempt status(es). Use bracket notation for multiple values (e.g., `filters[status][0]=success&filters[status][1]=failed`).
    
</dd>
</dl>

<dl>
<dd>

**filters_code:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by HTTP status code(s). Use bracket notation for multiple values (e.g., `filters[code][0]=200&filters[code][1]=500`).
    
</dd>
</dl>

<dl>
<dd>

**filters_manual:** `typing.Optional[GetAttemptMetricsRequestFiltersManual]` — Filter by manual retry flag.
    
</dd>
</dl>

<dl>
<dd>

**filters_attempt_number:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by attempt number(s). Use bracket notation for multiple values (e.g., `filters[attempt_number][0]=1&filters[attempt_number][1]=2`).
    
</dd>
</dl>

<dl>
<dd>

**filters_tenant_id:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).
    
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

