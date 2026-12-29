# Reference
## Events
<details><summary><code>client.events.<a href="src/fern/events/client.py#L37-L95">broadcast_a_cloud_event_to_a_namespace</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to broadcast a cloud event to a specific namespace using json encoding. Cloud events are a specification for describing event data in a common way. https://github.com/cloudevents/spec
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
    environment=FernApiEnvironment.DEFAULT,
)

client.events.broadcast_a_cloud_event_to_a_namespace(
    namespace="namespace",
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

**namespace:** `str` — The namespace to which the cloud event will be broadcasted.
    
</dd>
</dl>

<dl>
<dd>

**specversion:** `typing.Optional[str]` — The version of the CloudEvents specification.
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — The unique identifier for the event.
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[str]` — The source of the event.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[str]` — The type of the event.
    
</dd>
</dl>

<dl>
<dd>

**additional_properties:** `typing.Optional[typing.Dict[str, typing.Any]]` 
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L97-L167">retrieve_the_history_of_events_within_a_specific_namespace</a>(...) -> GetApiV2NamespacesNamespaceEventsHistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows you to retrieve the history of events within the specified namespace. You can filter events based on various criteria such as creation time, reception time, event type, and text contained in the event.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.events.retrieve_the_history_of_events_within_a_specific_namespace(
    namespace="namespace",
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

**namespace:** `str` — The namespace for which to retrieve event history.
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Retrieve events created before the specified timestamp.
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[str]` — Retrieve events created before a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[str]` — Retrieve events created after a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**received_before:** `typing.Optional[str]` — Retrieve events received before a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**received_after:** `typing.Optional[str]` — Retrieve events received after a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**event_contains:** `typing.Optional[str]` — Retrieve events containing specific text.
    
</dd>
</dl>

<dl>
<dd>

**type_contains:** `typing.Optional[str]` — Retrieve events containing specific type.
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L169-L203">replay_a_event_from_the_event_history</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint allows to replay a event from the event-history.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.events.replay_a_event_from_the_event_history(
    namespace="namespace",
    event_id="eventID",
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

**namespace:** `str` — The namespace to from which the cloud event has to be replayed.
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `str` — The event-id of the cloud event.
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L205-L273">api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time</a>(...) -> typing.Iterator[bytes]</code></summary>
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

client.events.api_for_sse_streaming_of_incoming_events_stating_the_systems_current_time(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**created_before:** `typing.Optional[str]` — Retrieve events created before a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**created_after:** `typing.Optional[str]` — Retrieve events created after a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**received_before:** `typing.Optional[str]` — Retrieve events received before a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**received_after:** `typing.Optional[str]` — Retrieve events received after a specific timestamp.
    
</dd>
</dl>

<dl>
<dd>

**event_contains:** `typing.Optional[str]` — Retrieve events containing specific text.
    
</dd>
</dl>

<dl>
<dd>

**type_contains:** `typing.Optional[str]` — Retrieve events containing specific type.
    
</dd>
</dl>

<dl>
<dd>

**last_event_id:** `typing.Optional[int]` 
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L275-L312">retrieve_a_list_of_event_listeners_within_a_specific_namespace</a>(...) -> GetApiV2NamespacesNamespaceEventsListenersResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves a list of the last 200 event listeners configured within the specified namespace. Event listeners are entities that listen for specific events within a workflow environment, allowing for event-driven architecture.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.events.retrieve_a_list_of_event_listeners_within_a_specific_namespace(
    namespace="namespace",
    limit=1,
    offset=1,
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

**namespace:** `str` — The namespace for which to retrieve event listeners.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**offset:** `int` 
    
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

<details><summary><code>client.events.<a href="src/fern/events/client.py#L314-L347">retrieve_details_of_an_individual_event_listener_within_a_namespace</a>(...) -> GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves details of an individual event listener identified by the provided listener ID within the specified namespace. Event listeners are entities configured to listen for specific events within a workflow environment, facilitating event-driven interactions.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.events.retrieve_details_of_an_individual_event_listener_within_a_namespace(
    namespace="namespace",
    listener_id="listenerID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**listener_id:** `str` 
    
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

## Files
<details><summary><code>client.files.<a href="src/fern/files/client.py#L34-L66">read_any_node_in_the_filesystem_tree</a>(...) -> GetApiV2NamespacesNamespaceFilesPathResponse</code></summary>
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

client.files.read_any_node_in_the_filesystem_tree(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — path of the node to read (with slashes)
    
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

<details><summary><code>client.files.<a href="src/fern/files/client.py#L68-L120">create_a_node_in_the_filesystem_tree</a>(...) -> PostApiV2NamespacesNamespaceFilesPathResponse</code></summary>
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

client.files.create_a_node_in_the_filesystem_tree(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — path of the parent node (with slashes)
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — name of the node(file or directory name)
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType]` — type of the node
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `typing.Optional[str]` — (only with type != directory) mime type of the file content
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[str]` — (only with type != directory) base64 encoded string of the file content
    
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

<details><summary><code>client.files.<a href="src/fern/files/client.py#L122-L153">delete_any_node_in_the_filesystem_tree</a>(...)</code></summary>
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

client.files.delete_any_node_in_the_filesystem_tree(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `str` — path of the node to delete (with slashes)
    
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

<details><summary><code>client.files.<a href="src/fern/files/client.py#L155-L199">update_a_node_in_the_filesystem_tree_change_path_or_data</a>(...) -> PatchApiV2NamespacesNamespaceFilesPathResponse</code></summary>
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

client.files.update_a_node_in_the_filesystem_tree_change_path_or_data(
    namespace="namespace",
    path_path_param="path",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path_path_param:** `str` — path of the parent node (with slashes)
    
</dd>
</dl>

<dl>
<dd>

**path:** `typing.Optional[str]` — the new absolute path of the node(file or directory name)
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[str]` — (only with type != directory) base64 encoded string of the file content
    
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

## Gateway
<details><summary><code>client.gateway.<a href="src/fern/gateway/client.py#L32-L58">get_all_consumers</a>(...) -> GetApiV2NamespacesNamespaceGatewayConsumersResponse</code></summary>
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

client.gateway.get_all_consumers(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.gateway.<a href="src/fern/gateway/client.py#L60-L103">get_config_file</a>(...) -> GetApiV2NamespacesNamespaceGatewayInfoResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A basic OpenAPI config file is not required but can add context to the API provided by the gateway.
If none is provided Direktiv generates a virtual one with a basic configuration. The paths section
is autogenerated based on the route files provided in the namespace.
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
    environment=FernApiEnvironment.DEFAULT,
)

client.gateway.get_config_file(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**expand:** `typing.Optional[str]` — Includes all relative files into one OpenAPI spec file
    
</dd>
</dl>

<dl>
<dd>

**server:** `typing.Optional[str]` — Includes a server name into the spec
    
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

<details><summary><code>client.gateway.<a href="src/fern/gateway/client.py#L105-L138">get_all_routes</a>(...) -> GetApiV2NamespacesNamespaceGatewayRoutesResponse</code></summary>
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

client.gateway.get_all_routes(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**path:** `typing.Optional[str]` — Filter result by path string
    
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

## Server
<details><summary><code>client.server.<a href="src/fern/server/client.py#L27-L47">perform_a_jx_query</a>() -> PostApiV2JxResponse</code></summary>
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

client.server.perform_a_jx_query()

```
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

<details><summary><code>client.server.<a href="src/fern/server/client.py#L49-L71">get_server_status_information</a>() -> GetApiV2StatusResponse</code></summary>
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

client.server.get_server_status_information()

```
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
<details><summary><code>client.metrics.<a href="src/fern/metrics/client.py#L28-L60">gets_all_notifications_in_a_namespace</a>(...) -> GetApiV2NamespacesNamespaceMetricsInstanceResponse</code></summary>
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

client.metrics.gets_all_notifications_in_a_namespace(
    namespace="namespace",
    workflow_path="workflowPath",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**workflow_path:** `str` — Defined which workflow the instances will be related to.
    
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

## Namespaces
<details><summary><code>client.namespaces.<a href="src/fern/namespaces/client.py#L34-L56">list_all_direktiv_namespaces</a>() -> GetApiV2NamespacesResponse</code></summary>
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

client.namespaces.list_all_direktiv_namespaces()

```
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

<details><summary><code>client.namespaces.<a href="src/fern/namespaces/client.py#L58-L92">creates_a_new_direktiv_namespace</a>(...) -> PostApiV2NamespacesResponse</code></summary>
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

client.namespaces.creates_a_new_direktiv_namespace()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `typing.Optional[str]` — a unique name string of the namespace
    
</dd>
</dl>

<dl>
<dd>

**mirror:** `typing.Optional[PostApiV2NamespacesRequestMirror]` — git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace
    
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

<details><summary><code>client.namespaces.<a href="src/fern/namespaces/client.py#L94-L120">fetches_a_direktiv_namespace</a>(...) -> GetApiV2NamespacesNamespaceResponse</code></summary>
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

client.namespaces.fetches_a_direktiv_namespace(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.namespaces.<a href="src/fern/namespaces/client.py#L122-L149">removes_a_direktiv_namespace_and_all_related_resources</a>(...)</code></summary>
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

client.namespaces.removes_a_direktiv_namespace_and_all_related_resources(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.namespaces.<a href="src/fern/namespaces/client.py#L151-L186">patches_a_direktiv_namespace</a>(...) -> PatchApiV2NamespacesNamespaceResponse</code></summary>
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

client.namespaces.patches_a_direktiv_namespace(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mirror:** `typing.Optional[PatchApiV2NamespacesNamespaceRequestMirror]` — git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace
    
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

## Notifications
<details><summary><code>client.notifications.<a href="src/fern/notifications/client.py#L28-L54">gets_all_notifications_in_a_namespace</a>(...) -> GetApiV2NamespacesNamespaceNotificationsResponse</code></summary>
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

client.notifications.gets_all_notifications_in_a_namespace(
    namespace="namespace",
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

**namespace:** `str` 
    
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

## Plattformlogs
<details><summary><code>client.plattformlogs.<a href="src/fern/plattformlogs/client.py#L26-L79">api_for_listing_the_last200log_entries_for_a_given_resource</a>(...) -> GetApiV2NamespacesNamespaceLogsResponse</code></summary>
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

client.plattformlogs.api_for_listing_the_last200log_entries_for_a_given_resource(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**instance:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**route:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**activity:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**trace:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — Optional argument for using to request logs older then the given time.
    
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

<details><summary><code>client.plattformlogs.<a href="src/fern/plattformlogs/client.py#L81-L135">api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time</a>(...) -> typing.Iterator[bytes]</code></summary>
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

client.plattformlogs.api_for_sse_streaming_of_incoming_logs_stating_the_systems_current_time(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**instance:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**route:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**activity:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**trace:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**last_event_id:** `typing.Optional[int]` 
    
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

## Registries
<details><summary><code>client.registries.<a href="src/fern/registries/client.py#L30-L56">get_all_namespace_registries</a>(...) -> GetApiV2NamespacesNamespaceRegistriesResponse</code></summary>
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

client.registries.get_all_namespace_registries(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.registries.<a href="src/fern/registries/client.py#L58-L101">create_a_new_registry_secret</a>(...) -> PostApiV2NamespacesNamespaceRegistriesResponse</code></summary>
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

client.registries.create_a_new_registry_secret(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — url of the registry
    
</dd>
</dl>

<dl>
<dd>

**user:** `typing.Optional[str]` — username of the registry
    
</dd>
</dl>

<dl>
<dd>

**password:** `typing.Optional[str]` — password string
    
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

<details><summary><code>client.registries.<a href="src/fern/registries/client.py#L103-L131">remove_a_registry_secret</a>(...)</code></summary>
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

client.registries.remove_a_registry_secret(
    namespace="namespace",
    registry_id="registryID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**registry_id:** `str` 
    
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
<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L36-L64">gets_all_direktiv_secrets_in_a_namespace</a>(...) -> GetApiV2NamespacesNamespaceSecretsResponse</code></summary>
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

client.secrets.gets_all_direktiv_secrets_in_a_namespace(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L66-L105">creates_a_new_direktiv_secret</a>(...) -> PostApiV2NamespacesNamespaceSecretsResponse</code></summary>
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

client.secrets.creates_a_new_direktiv_secret(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — a unique name string of the secret
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[str]` — base64 encoded string of the secret's data
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L107-L137">fetches_a_direktiv_secret</a>(...) -> GetApiV2NamespacesNamespaceSecretsSecretNameResponse</code></summary>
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

client.secrets.fetches_a_direktiv_secret(
    namespace="namespace",
    secret_name="secretName",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — name of the secret
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L139-L168">removes_a_direktiv_secret</a>(...)</code></summary>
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

client.secrets.removes_a_direktiv_secret(
    namespace="namespace",
    secret_name="secretName",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — name of the secret
    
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

<details><summary><code>client.secrets.<a href="src/fern/secrets/client.py#L170-L214">updates_a_direktiv_secret</a>(...) -> PatchApiV2NamespacesNamespaceSecretsSecretNameResponse</code></summary>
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

client.secrets.updates_a_direktiv_secret(
    namespace="namespace",
    secret_name="secretName",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**secret_name:** `str` — name of the secret
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — a unique name string of the secret
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[str]` — base64 encoded string of the secret's data
    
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

## Services
<details><summary><code>client.services.<a href="src/fern/services/client.py#L29-L55">get_all_services</a>(...) -> GetApiV2NamespacesNamespaceServicesResponse</code></summary>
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

client.services.get_all_services(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.services.<a href="src/fern/services/client.py#L57-L88">get_all_pods_for_a_given_service</a>(...) -> GetApiV2NamespacesNamespaceServicesServiceIdPodsResponse</code></summary>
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

client.services.get_all_pods_for_a_given_service(
    namespace="namespace",
    service_id="serviceID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `str` 
    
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

<details><summary><code>client.services.<a href="src/fern/services/client.py#L90-L123">stream_logs_for_a_given_pod</a>(...)</code></summary>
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

client.services.stream_logs_for_a_given_pod(
    namespace="namespace",
    service_id="serviceID",
    pod_id="podID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**pod_id:** `str` 
    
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

<details><summary><code>client.services.<a href="src/fern/services/client.py#L125-L153">rebuilds_service</a>(...)</code></summary>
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

client.services.rebuilds_service(
    namespace="namespace",
    service_id="serviceID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `str` 
    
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

## Syncs
<details><summary><code>client.syncs.<a href="src/fern/syncs/client.py#L27-L55">gets_all_direktiv_namespace_mirroring_syncs</a>(...) -> GetApiV2NamespacesNamespaceSyncsResponse</code></summary>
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

client.syncs.gets_all_direktiv_namespace_mirroring_syncs(
    namespace="namespace",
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

**namespace:** `str` 
    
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

<details><summary><code>client.syncs.<a href="src/fern/syncs/client.py#L57-L85">creates_trigger_a_new_namespace_mirroring_sync</a>(...) -> PostApiV2NamespacesNamespaceSyncsResponse</code></summary>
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

client.syncs.creates_trigger_a_new_namespace_mirroring_sync(
    namespace="namespace",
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

**namespace:** `str` 
    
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
<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L36-L79">gets_all_direktiv_variables_in_a_namespace</a>(...) -> GetApiV2NamespacesNamespaceVariablesResponse</code></summary>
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

client.variables.gets_all_direktiv_variables_in_a_namespace(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**workflow_path:** `typing.Optional[str]` — When set, the list will contain all variables under this workflow path
    
</dd>
</dl>

<dl>
<dd>

**instance_id:** `typing.Optional[str]` — When set, the list will contain all variables under this instance id
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — When set, the list will contain only variables having this name. Empty list return when the filter matches to no variable
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L81-L133">creates_a_new_direktiv_variable</a>(...) -> PostApiV2NamespacesNamespaceVariablesResponse</code></summary>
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

client.variables.creates_a_new_direktiv_variable(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — a unique name string of the variable (unique within the referenced object)
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `typing.Optional[str]` — mime type of the variable's data
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[str]` — base64 encoded string of the variable's data
    
</dd>
</dl>

<dl>
<dd>

**workflow_path:** `typing.Optional[str]` — (only when linking to a workflow) path string to a workflow file
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L135-L169">removes_multiple_direktiv_variables</a>(...)</code></summary>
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

client.variables.removes_multiple_direktiv_variables(
    namespace="namespace",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ids:** `typing.Optional[str]` — Comma separated string of variables ids
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L171-L203">fetches_a_direktiv_variable</a>(...) -> GetApiV2NamespacesNamespaceVariablesVariableIdResponse</code></summary>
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

client.variables.fetches_a_direktiv_variable(
    namespace="namespace",
    variable_id="variableID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**variable_id:** `str` — id string of the variable
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L205-L236">removes_a_direktiv_variable</a>(...)</code></summary>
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

client.variables.removes_a_direktiv_variable(
    namespace="namespace",
    variable_id="variableID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**variable_id:** `str` — id string of the variable
    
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

<details><summary><code>client.variables.<a href="src/fern/variables/client.py#L238-L286">updates_a_direktiv_variable</a>(...) -> PatchApiV2NamespacesNamespaceVariablesVariableIdResponse</code></summary>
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

client.variables.updates_a_direktiv_variable(
    namespace="namespace",
    variable_id="variableID",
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

**namespace:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**variable_id:** `str` — id string of the variable
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — a unique name string of the variable (unique within the referenced object)
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `typing.Optional[str]` — mime type of the variable's data
    
</dd>
</dl>

<dl>
<dd>

**data:** `typing.Optional[str]` — base64 encoded string of the variable's data
    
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

