# Reference
## Event Catalog
<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L48-L73">list_events</a>() -> ListEventsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve list of available business events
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.list_events()

```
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

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L75-L191">create_custom_event</a>(...) -> EventConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reserve an org-scoped custom event name and persist its immutable v1.0 draft definition. Custom events are always projected from an entity graph: entity_graph is required and, in guided mapping mode, every schema field needs a graph_source expression. Caller-supplied trigger fields are ignored for custom events.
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
from fern import FernApi, PrimitiveField, GraphDefinition, GraphNode, GraphEdge
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.create_custom_event(
    event_name="event_name",
    event_title="event_title",
    schema_fields={
        "key": PrimitiveField(
            json_schema={
                "type": "string",
                "format": "date-time",
                "description": "ISO 8601 timestamp when reading was taken"
            },
        )
    },
    entity_graph=GraphDefinition(
        nodes=[
            GraphNode(
                id="contact",
                schema="contact",
            )
        ],
        edges=[
            GraphEdge(
                from_="contact",
                to="billing_account",
            )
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

**request:** `CreateCustomEventPayload` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L193-L223">get_event</a>(...) -> EventConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the configuration of a specific business event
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.get_event(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L225-L348">replace_custom_event_draft</a>(...) -> EventConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replace the complete v1.0 definition of an org-scoped custom event while it is still an
unpublished draft. Drafts have no consumers, so their definition is not yet immutable;
the event name is the identity and cannot change. Publication remains a separate action.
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
from fern import FernApi, PrimitiveField, GraphDefinition, GraphNode, GraphEdge
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.replace_custom_event_draft(
    event_name_="event_name",
    event_name="event_name",
    event_title="event_title",
    schema_fields={
        "key": PrimitiveField(
            json_schema={
                "type": "string",
                "format": "date-time",
                "description": "ISO 8601 timestamp when reading was taken"
            },
        )
    },
    entity_graph=GraphDefinition(
        nodes=[
            GraphNode(
                id="contact",
                schema="contact",
            )
        ],
        edges=[
            GraphEdge(
                from_="contact",
                to="billing_account",
            )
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

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateCustomEventPayload` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L350-L380">deprecate_custom_event</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Soft-deprecate an org-scoped custom event. Definitions and v1.0 history remain readable.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.deprecate_custom_event(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L382-L432">patch_event</a>(...) -> EventConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Update the configuration of a specific business event for the organization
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.patch_event(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_trigger:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**success_criteria:** `typing.Optional[typing.List[SuccessCriterion]]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L434-L518">preview_custom_event</a>(...) -> PreviewEventResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assemble and fully validate a persisted custom-event draft without publishing it.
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
from fern import FernApi, TriggerEventPayloadSeed
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.preview_custom_event(
    event_name="event_name",
    seed=TriggerEventPayloadSeed(
        entity_id="3fa85f64-5717-4562-b3fc-2c963f66afa6",
        node_id="ticket",
    ),
    trigger_source_type="automation",
    trigger_source="execution-id/action-id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `TriggerEventPayload` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L520-L570">publish_custom_event_definition</a>(...) -> EventConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Conditionally activate an immutable custom-event v1.0 definition.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.publish_custom_event_definition(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**auto_trigger:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**base_auto_trigger_enabled:** `typing.Optional[bool]` — Optional publication choice. False disables only the named lineage base event's org auto-trigger overlay.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L572-L604">get_custom_event_version_draft</a>(...) -> CustomEventVersionDraft</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Read the in-progress successor of a published custom event, together with the version it
would be published as. The live version keeps firing while the successor is authored.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.get_custom_event_version_draft(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L606-L733">put_custom_event_version_draft</a>(...) -> CustomEventVersionDraft</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Create or replace the successor of a published custom event. The published definition stays
immutable and keeps firing; only publishing the draft promotes it.

The response classifies the change against the live version: additive changes mint a MINOR,
a changed projection mints a MAJOR (the schema is identical, so nothing else would warn a
pinned consumer that the values moved), and removals, retypes and loosened requiredness are
rejected as `blocked` because no sound downgrade can be generated for them.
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
from fern import FernApi, PrimitiveField, GraphDefinition, GraphNode, GraphEdge
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.put_custom_event_version_draft(
    event_name_="event_name",
    event_name="event_name",
    event_title="event_title",
    schema_fields={
        "key": PrimitiveField(
            json_schema={
                "type": "string",
                "format": "date-time",
                "description": "ISO 8601 timestamp when reading was taken"
            },
        )
    },
    entity_graph=GraphDefinition(
        nodes=[
            GraphNode(
                id="contact",
                schema="contact",
            )
        ],
        edges=[
            GraphEdge(
                from_="contact",
                to="billing_account",
            )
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

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateCustomEventPayload` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L735-L765">delete_custom_event_version_draft</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Discard the next-version draft. The published version is untouched.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.delete_custom_event_version_draft(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L767-L817">publish_custom_event_version</a>(...) -> EventConfig</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publish the next-version draft as the event's new live version.

The version label, the declared field changes and the JSONata downgrade back to the previous
version are all derived from the diff — never supplied by the caller — so the downgrade
cannot disagree with the definition it accompanies. Consumers pinned to an earlier version
keep receiving their own shape through the stamped downgrade chain.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.publish_custom_event_version(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**change_summary:** `typing.Optional[str]` 

One line describing what changed, shown on the event's version timeline. Derived from the
diff when omitted.
    
</dd>
</dl>

<dl>
<dd>

**change_notes:** `typing.Optional[str]` — Optional longer-form prose (markdown) for the version timeline.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L819-L862">get_event_json_schema</a>(...) -> EventJsonSchema</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retrieve the JSON Schema of a specific business event. Pass an optional
`Epilot-Event-Version` header to retrieve a specific version's schema;
when omitted, the event's latest version is returned.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.get_event_json_schema(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**epilot_event_version:** `typing.Optional[str]` — Event payload version (`MAJOR.MINOR`). Defaults to the event's latest version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L864-L907">get_event_example</a>(...) -> typing.Dict[str, typing.Any]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Generate a sample event payload based on the event's JSON Schema. Pass an
optional `Epilot-Event-Version` header to generate the example for a
specific version; when omitted, the event's latest version is used.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.get_event_example(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**epilot_event_version:** `typing.Optional[str]` — Event payload version (`MAJOR.MINOR`). Defaults to the event's latest version.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L909-L943">list_event_versions</a>(...) -> EventVersionRegistrySummary</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

List every known version of an event, along with the `latest`
and the set of currently `active` versions. See §3.2 of the
Event Payload Versioning RFC.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.list_event_versions(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L945-L1003">search_event_history</a>(...) -> SearchEventHistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Paginated history of events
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.search_event_history(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**request:** `SearchOptions` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L1005-L1073">search_event_history_v2</a>(...) -> SearchEventHistoryV2Response</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Paginated history of events with projected/lightweight payload (v2).

Returns `EventSummary` objects instead of fully hydrated `Event` objects:
hydrated entity objects (values carrying `_schema`/`_id`) are reduced to
reference stubs `{_schema, _id, _title}` — the full entity is recoverable
via GET /v2/events/{event_name}/history/{event_id} or by hitting
entity-api directly with the `_id`.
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.search_event_history_v2(
    event_name="event_name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Maximum number of results to return
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[SearchOptionsCursor]` — Cursor for pagination. Use the next_cursor from the previous response to get the next page.
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `typing.Optional[SearchOptionsTimestamp]` — Filter events by timestamp range
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `typing.Optional[str]` — Filter by specific event ID
    
</dd>
</dl>

<dl>
<dd>

**fields:** `typing.Optional[FieldsParam]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L1075-L1111">get_historical_event</a>(...) -> Event</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Fetch a single historical event by id with full hydration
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
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.get_historical_event(
    event_name="event_name",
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

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**event_id:** `str` — Unique event identifier (ULID)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.event_catalog.<a href="src/fern/event_catalog/client.py#L1113-L1207">trigger_event</a>(...) -> TriggerEventResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Explicitly trigger an event by providing input field values and an optional entity seed
for graph hydration. The event must be enabled for the organization.

- For events with an entity_graph, a seed (entity_id + node_id) is required
- For events without an entity_graph, only fields are needed
- Entity operation context fields (operation, trigger_entity, activity_id, activity_type)
  are not included when triggering via API
- Events marked `automation_trigger_only` require `_trigger_source_type: automation` and a
  stable execution/action ID in `_trigger_source`; retries with that ID return the same
  logical event, including while durable delivery is pending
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
from fern import FernApi, TriggerEventPayloadSeed
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    epilot_org_id="<x-epilot-org-id>",
    environment=FernApiEnvironment.DEFAULT,
)

client.event_catalog.trigger_event(
    event_name="event_name",
    seed=TriggerEventPayloadSeed(
        entity_id="3fa85f64-5717-4562-b3fc-2c963f66afa6",
        node_id="ticket",
    ),
    trigger_source_type="automation",
    trigger_source="execution-id/action-id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**event_name:** `str` — Unique human readable name of the event
    
</dd>
</dl>

<dl>
<dd>

**request:** `TriggerEventPayload` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

