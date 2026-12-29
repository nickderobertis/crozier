# Reference
<details><summary><code>client.<a href="src/fern/client.py#L135-L161">send_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Send one or several messages via agrirouter to other endpoints.
The payload is sent as a binary stream in the request body.
If the payload is too large, it would be split into several messages
by agrirouter itself, client does not need to care about doing that.
Depending on size of the payload, result could be a single message
or several messages in the target endpoint outboxes.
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
client.send_messages(...)
```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]` 
    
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

<details><summary><code>client.<a href="src/fern/client.py#L163-L238">receive_events</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Receive stream of events from the agrirouter outbox.
The events are retrieved for every endpoint of an
authorized application.

These are possible event types:
- MESSAGE_RECEIVED - when one message is received
- FILE_RECEIVED - when chunked payload has been completely received
- ENDPOINTS_LIST_CHANGED - when the list of endpoints in a tenant changes
- AUTHORIZATION_ADDED - when a tenant authorization is newly added
- AUTHORIZATION_REVOKED - when a tenant authorization is revoked

These events are sent as Server-Sent Events (SSE), where one line
prefixed "event:" would define event type and another line
prefixed "data:" would contain the actual event data.

See Server-Sent Events specification here:
https://html.spec.whatwg.org/multipage/server-sent-events.html#server-sent-events

For example:

```
event: MESSAGE_RECEIVED
data: {"messageId":"12345","timestamp":"2023-01-01T12:00:00Z"}
```

In this API, `data` would always be JSON encoded object, every
event data schema is defined in the `#/components/schemas`, with
schema name always ending with `EventData`. 

Here is a table:

| Event Type          | Schema                                                                     |
|---------------------|----------------------------------------------------------------------------|
| MESSAGE_RECEIVED    | [MessageReceivedEventData](#/components/schemas/MessageReceivedEventData)  |
| FILE_RECEIVED       | [FileReceivedEventData](#/components/schemas/FileReceivedEventData)        |
| ENDPOINT_DELETED    | [EndpointDeletedEventData](#/components/schemas/EndpointDeletedEventData)  |
| ENDPOINTS_LIST_CHANGED | [EndpointsListChangedEventData](#/components/schemas/EndpointsListChangedEventData) |
| AUTHORIZATION_ADDED | [AuthorizationAddedEventData](#/components/schemas/AuthorizationAddedEventData) |
| AUTHORIZATION_REVOKED | [AuthorizationRevokedEventData](#/components/schemas/AuthorizationRevokedEventData) |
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

client.receive_events()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**types:** `typing.Optional[typing.Union[ReceiveEventsRequestTypesItem, typing.Sequence[ReceiveEventsRequestTypesItem]]]` 

Events type filter, if provided would limit the events returned to only those of the specified types.
If not provided, all supported events will be streamed.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L240-L288">confirm_messages</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Confirm that messages have been received and processed by the application.
Each confirmation carries a message ID and the endpoint ID that received it.
The same message may be received by different endpoints and can be confirmed
separately, either in the same request or in different ones.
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
from fern import FernApi, MessageConfirmation
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.confirm_messages(
    agrirouter_tenant_id="x-agrirouter-tenant-id",
    confirmations=[
        MessageConfirmation(
            message_id="message_id",
            endpoint_id="endpoint_id",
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

**agrirouter_tenant_id:** `str` — The farmer's tenant ID in relation to which communication is done.
    
</dd>
</dl>

<dl>
<dd>

**confirmations:** `typing.List[MessageConfirmation]` — List of message confirmations.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L290-L336">list_tenant_endpoints</a>(...) -> EndpointsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the current list of endpoints in the tenant together with their
capability information.

For endpoints owned by the authorized application, this operation also
returns route-derived maps describing which endpoints they can send to
and receive from for each message type.

This operation is tenant-scoped and is intended for inspecting or
refreshing endpoint information for one already-known tenant. Use it
for example if you cannot/do not want to persist information from the
`ENDPOINT_LIST_CHANGED` event or if your frontend doesn't have access to that
data.

It is not intended as the primary application-start or global re-sync operation.
For that purpose, use `GET /tenants`, which returns all currently
authorized tenants together with their related endpoints.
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

client.list_tenant_endpoints(
    tenant_id="tenantId",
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

**tenant_id:** `str` — The farmer's tenant ID in relation to which this operation is performed.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L338-L369">list_authorized_tenants</a>() -> TenantsListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns all tenants for which the current application has an existing
authorization together with the related endpoints known for each tenant.

This operation is intended as the primary global synchronization
endpoint, for example when an application starts, recovers after a
crash, or otherwise needs to rebuild its complete tenant state.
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

client.list_authorized_tenants()

```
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

<details><summary><code>client.<a href="src/fern/client.py#L371-L408">list_compatible_applications</a>(...) -> CompatibleApplicationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the catalog of applications whose declared capabilities are
compatible with the application that would initiate the connection,
i.e. messages could flow between them in at least one direction.
Compatibility is computed from declared capabilities, so the result
is available before any endpoint exists for the source.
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

client.list_compatible_applications(
    initiating_application_id="initiating_application_id",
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

**initiating_application_id:** `str` — The initiating application to find compatible applications for.
    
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

<details><summary><code>client.<a href="src/fern/client.py#L410-L538">put_endpoint</a>(...) -> Endpoint</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This resource could be used to create new endpoint or reconfigure existing one.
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
from fern import FernApi, EndpointCapability, EndpointCapabilityDirection, EndpointSubscription, EndpointTypeToCreate
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.put_endpoint(
    external_id="externalId",
    agrirouter_tenant_id="x-agrirouter-tenant-id",
    application_id="application_id",
    software_version_id="software_version_id",
    capabilities=[
        EndpointCapability(
            message_type="iso:11783:-10:taskdata:zip",
            direction=EndpointCapabilityDirection.SEND,
        )
    ],
    subscriptions=[
        EndpointSubscription(
            message_type="iso:11783:-10:taskdata:zip",
        )
    ],
    endpoint_type=EndpointTypeToCreate.CLOUD_SOFTWARE,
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

**external_id:** `str` 

Application-defined external ID of the endpoint. SHOULD be formatted as a
URN as defined by RFC 8141 (e.g. `urn:my-app:endpoint:42`). The `urn:`
prefix itself is optional for backwards compatibility, but the value must
always contain a namespace identifier and a namespace-specific string
separated by a colon. The URN namespace identifier and namespace-specific
string allow applications to scope their endpoint IDs in a stable,
globally unique way.
    
</dd>
</dl>

<dl>
<dd>

**agrirouter_tenant_id:** `str` — The farmer's tenant ID in relation to which communication is done.
    
</dd>
</dl>

<dl>
<dd>

**application_id:** `str` — The ID of the application that owns the endpoint
    
</dd>
</dl>

<dl>
<dd>

**software_version_id:** `str` — The ID of the software version that owns the endpoint
    
</dd>
</dl>

<dl>
<dd>

**capabilities:** `typing.List[EndpointCapability]` — The effective capabilities of the endpoint, must be subset of the capabilities of software version.
    
</dd>
</dl>

<dl>
<dd>

**subscriptions:** `typing.List[EndpointSubscription]` 
    
</dd>
</dl>

<dl>
<dd>

**endpoint_type:** `EndpointTypeToCreate` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 

Optional name of the endpoint, for easier identification in agrirouter web interface.
Does not have to be unique.
If not specified, the name would be generated automatically.

When provided, must be 1-200 characters long and may contain letters from any
script, digits, spaces, and the following special characters: `-`, `_`, `.`, `,`, `:`, `@`.
Names consisting only of whitespace are not allowed as well, which is not
expressed in the regex pattern.

It is not guaranteed that this "application-set" name would be used, 
because user may override it with "user-set" name in agrirouter web interface.
Name send via this API cannot override "user-set" name, but
it can update "application-set" name at any time and user can choose to
switch name back to "application-set".
    
</dd>
</dl>

<dl>
<dd>

**allow_delete_by_user:** `typing.Optional[bool]` 

Flag indicating whether the user is allowed to delete this endpoint.
Note that even when this flag is not set, the user can still force deletion of the endpoint. Applications must handle the ENDPOINT_DELETED event on a best-effort basis. It is also possible that an endpoint is deleted immediately after creation due to a race with the user disconnecting the entire application, so applications should not rely on this flag to prevent endpoint deletion entirely.
    
</dd>
</dl>

<dl>
<dd>

**connections_uri:** `typing.Optional[str]` — URI pointing to where the user can manage the entity connected to this endpoint, e.g. to disconnect or delete equipment from an equipment vendor. When provided, this URI will be shown when the user attempts to delete the endpoint, instead of the usual deletion dialog, directing them to the vendor's management page.
    
</dd>
</dl>

<dl>
<dd>

**owner_endpoint_external_id:** `typing.Optional[str]` 

Optional external ID of the endpoint that should own (be the parent of) this endpoint. The referenced owner endpoint must belong to the same tenant and the same application as this endpoint, otherwise the request is rejected.
When the owner endpoint is deleted, the endpoints it owns are deleted as well.
Note that the owner endpoint must already be processed internally. Since endpoint state is propagated asynchronously, an owner endpoint that was just created may not yet be resolvable
    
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

<details><summary><code>client.<a href="src/fern/client.py#L540-L582">delete_endpoint</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete endpoint by external ID. This would remove the endpoint from agrirouter and it would no longer receive messages.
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

client.delete_endpoint(
    external_id="externalId",
    agrirouter_tenant_id="x-agrirouter-tenant-id",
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

**external_id:** `str` 

Application-defined external ID of the endpoint. SHOULD be formatted as a
URN as defined by RFC 8141 (e.g. `urn:my-app:endpoint:42`). The `urn:`
prefix itself is optional for backwards compatibility, but the value must
always contain a namespace identifier and a namespace-specific string
separated by a colon. The URN namespace identifier and namespace-specific
string allow applications to scope their endpoint IDs in a stable,
globally unique way.
    
</dd>
</dl>

<dl>
<dd>

**agrirouter_tenant_id:** `str` — The farmer's tenant ID in relation to which communication is done.
    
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

