

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.custom_event_lineage import CustomEventLineage
from ..types.custom_event_version_draft import CustomEventVersionDraft
from ..types.custom_schema_field import CustomSchemaField
from ..types.entity_operation_trigger import EntityOperationTrigger
from ..types.event import Event
from ..types.event_config import EventConfig
from ..types.event_json_schema import EventJsonSchema
from ..types.event_mapping import EventMapping
from ..types.event_version_registry_summary import EventVersionRegistrySummary
from ..types.fields_param import FieldsParam
from ..types.graph_definition import GraphDefinition
from ..types.preview_event_response import PreviewEventResponse
from ..types.search_options_cursor import SearchOptionsCursor
from ..types.search_options_timestamp import SearchOptionsTimestamp
from ..types.success_criterion import SuccessCriterion
from ..types.trigger_event_payload_seed import TriggerEventPayloadSeed
from ..types.trigger_event_response import TriggerEventResponse
from .raw_client import AsyncRawEventCatalogClient, RawEventCatalogClient
from .types.list_events_response import ListEventsResponse
from .types.search_event_history_response import SearchEventHistoryResponse
from .types.search_event_history_v2response import SearchEventHistoryV2Response


OMIT = typing.cast(typing.Any, ...)


class EventCatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventCatalogClient
        """
        return self._raw_client

    def list_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListEventsResponse:
        """
        Retrieve list of available business events

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListEventsResponse
            A JSON array of event objects

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.list_events()
        """
        _response = self._raw_client.list_events(request_options=request_options)
        return _response.data

    def create_custom_event(
        self,
        *,
        event_name: str,
        event_title: str,
        schema_fields: typing.Dict[str, CustomSchemaField],
        entity_graph: GraphDefinition,
        event_description: typing.Optional[str] = OMIT,
        event_tags: typing.Optional[typing.Sequence[str]] = OMIT,
        entity_operation: typing.Optional[EntityOperationTrigger] = OMIT,
        automation_trigger: typing.Optional[bool] = OMIT,
        api_trigger: typing.Optional[bool] = OMIT,
        automation_trigger_only: typing.Optional[bool] = OMIT,
        automation_trigger_seed_node: typing.Optional[str] = OMIT,
        mapping: typing.Optional[EventMapping] = OMIT,
        lineage: typing.Optional[CustomEventLineage] = OMIT,
        example: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Reserve an org-scoped custom event name and persist its immutable v1.0 draft definition. Custom events are always projected from an entity graph: entity_graph is required and, in guided mapping mode, every schema field needs a graph_source expression. Caller-supplied trigger fields are ignored for custom events.

        Parameters
        ----------
        event_name : str

        event_title : str

        schema_fields : typing.Dict[str, CustomSchemaField]

        entity_graph : GraphDefinition

        event_description : typing.Optional[str]

        event_tags : typing.Optional[typing.Sequence[str]]

        entity_operation : typing.Optional[EntityOperationTrigger]

        automation_trigger : typing.Optional[bool]

        api_trigger : typing.Optional[bool]
            Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.

        automation_trigger_only : typing.Optional[bool]
            Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.

        automation_trigger_seed_node : typing.Optional[str]
            Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.

        mapping : typing.Optional[EventMapping]

        lineage : typing.Optional[CustomEventLineage]

        example : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Custom event draft created

        Examples
        --------
        from fern import FernApi, GraphDefinition, GraphEdge, GraphNode, PrimitiveField

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.create_custom_event(
            event_name="event_name",
            event_title="event_title",
            schema_fields={
                "key": PrimitiveField(
                    json_schema={
                        "type": "string",
                        "format": "date-time",
                        "description": "ISO 8601 timestamp when reading was taken",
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
        """
        _response = self._raw_client.create_custom_event(
            event_name=event_name,
            event_title=event_title,
            schema_fields=schema_fields,
            entity_graph=entity_graph,
            event_description=event_description,
            event_tags=event_tags,
            entity_operation=entity_operation,
            automation_trigger=automation_trigger,
            api_trigger=api_trigger,
            automation_trigger_only=automation_trigger_only,
            automation_trigger_seed_node=automation_trigger_seed_node,
            mapping=mapping,
            lineage=lineage,
            example=example,
            request_options=request_options,
        )
        return _response.data

    def get_event(self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> EventConfig:
        """
        Retrieve the configuration of a specific business event

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Event configuration object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.get_event(
            event_name="event_name",
        )
        """
        _response = self._raw_client.get_event(event_name, request_options=request_options)
        return _response.data

    def replace_custom_event_draft(
        self,
        event_name_: str,
        *,
        event_name: str,
        event_title: str,
        schema_fields: typing.Dict[str, CustomSchemaField],
        entity_graph: GraphDefinition,
        event_description: typing.Optional[str] = OMIT,
        event_tags: typing.Optional[typing.Sequence[str]] = OMIT,
        entity_operation: typing.Optional[EntityOperationTrigger] = OMIT,
        automation_trigger: typing.Optional[bool] = OMIT,
        api_trigger: typing.Optional[bool] = OMIT,
        automation_trigger_only: typing.Optional[bool] = OMIT,
        automation_trigger_seed_node: typing.Optional[str] = OMIT,
        mapping: typing.Optional[EventMapping] = OMIT,
        lineage: typing.Optional[CustomEventLineage] = OMIT,
        example: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Replace the complete v1.0 definition of an org-scoped custom event while it is still an
        unpublished draft. Drafts have no consumers, so their definition is not yet immutable;
        the event name is the identity and cannot change. Publication remains a separate action.

        Parameters
        ----------
        event_name_ : str

        event_name : str

        event_title : str

        schema_fields : typing.Dict[str, CustomSchemaField]

        entity_graph : GraphDefinition

        event_description : typing.Optional[str]

        event_tags : typing.Optional[typing.Sequence[str]]

        entity_operation : typing.Optional[EntityOperationTrigger]

        automation_trigger : typing.Optional[bool]

        api_trigger : typing.Optional[bool]
            Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.

        automation_trigger_only : typing.Optional[bool]
            Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.

        automation_trigger_seed_node : typing.Optional[str]
            Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.

        mapping : typing.Optional[EventMapping]

        lineage : typing.Optional[CustomEventLineage]

        example : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Updated draft event configuration

        Examples
        --------
        from fern import FernApi, GraphDefinition, GraphEdge, GraphNode, PrimitiveField

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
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
                        "description": "ISO 8601 timestamp when reading was taken",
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
        """
        _response = self._raw_client.replace_custom_event_draft(
            event_name_,
            event_name=event_name,
            event_title=event_title,
            schema_fields=schema_fields,
            entity_graph=entity_graph,
            event_description=event_description,
            event_tags=event_tags,
            entity_operation=entity_operation,
            automation_trigger=automation_trigger,
            api_trigger=api_trigger,
            automation_trigger_only=automation_trigger_only,
            automation_trigger_seed_node=automation_trigger_seed_node,
            mapping=mapping,
            lineage=lineage,
            example=example,
            request_options=request_options,
        )
        return _response.data

    def deprecate_custom_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Soft-deprecate an org-scoped custom event. Definitions and v1.0 history remain readable.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.deprecate_custom_event(
            event_name="event_name",
        )
        """
        _response = self._raw_client.deprecate_custom_event(event_name, request_options=request_options)
        return _response.data

    def patch_event(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        success_criteria: typing.Optional[typing.Sequence[SuccessCriterion]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Update the configuration of a specific business event for the organization

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        enabled : typing.Optional[bool]

        auto_trigger : typing.Optional[bool]

        success_criteria : typing.Optional[typing.Sequence[SuccessCriterion]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Updated event configuration object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.patch_event(
            event_name="event_name",
        )
        """
        _response = self._raw_client.patch_event(
            event_name,
            enabled=enabled,
            auto_trigger=auto_trigger,
            success_criteria=success_criteria,
            request_options=request_options,
        )
        return _response.data

    def preview_custom_event(
        self,
        event_name: str,
        *,
        seed: typing.Optional[TriggerEventPayloadSeed] = OMIT,
        fields: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        skip_hydration: typing.Optional[typing.Sequence[str]] = OMIT,
        trigger_source_type: typing.Optional[str] = OMIT,
        trigger_source: typing.Optional[str] = OMIT,
        automation_chain: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreviewEventResponse:
        """
        Assemble and fully validate a persisted custom-event draft without publishing it.

        Parameters
        ----------
        event_name : str

        seed : typing.Optional[TriggerEventPayloadSeed]
            Entity seed for graph hydration. Required for events that have an entity_graph defined.
            Specifies which entity to start graph traversal from.

        fields : typing.Optional[typing.Dict[str, typing.Any]]
            Input field values for built-in events. Keys must match the event's
            schema_fields definitions. Values are validated against each
            field's JSON Schema. Ignored for custom events, whose fields are
            always projected from the entity graph.

        skip_hydration : typing.Optional[typing.Sequence[str]]
            Optional list of node IDs to skip during entity graph hydration.
            These nodes will be null/undefined in the event payload.

        trigger_source_type : typing.Optional[str]
            The type of system that triggered the event.
            Examples: api, automation, operation, portal_user
            Defaults to "api" if not specified.

        trigger_source : typing.Optional[str]
            Identifier of the specific trigger source.
            Examples: user ID, automation execution ID, activity ID, portal user email
            Defaults to the calling user ID if not specified.
            Required for events marked `automation_trigger_only` and must remain stable across
            action retries.

        automation_chain : typing.Optional[typing.Sequence[str]]
            Ordered automation flow ids that caused this trigger (at most 100); propagated verbatim onto the published event for automation loop prevention.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewEventResponse
            Deterministic preview result

        Examples
        --------
        from fern import FernApi, TriggerEventPayloadSeed

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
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
        """
        _response = self._raw_client.preview_custom_event(
            event_name,
            seed=seed,
            fields=fields,
            skip_hydration=skip_hydration,
            trigger_source_type=trigger_source_type,
            trigger_source=trigger_source,
            automation_chain=automation_chain,
            request_options=request_options,
        )
        return _response.data

    def publish_custom_event_definition(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        base_auto_trigger_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Conditionally activate an immutable custom-event v1.0 definition.

        Parameters
        ----------
        event_name : str

        enabled : typing.Optional[bool]

        auto_trigger : typing.Optional[bool]

        base_auto_trigger_enabled : typing.Optional[bool]
            Optional publication choice. False disables only the named lineage base event's org auto-trigger overlay.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Published event configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.publish_custom_event_definition(
            event_name="event_name",
        )
        """
        _response = self._raw_client.publish_custom_event_definition(
            event_name,
            enabled=enabled,
            auto_trigger=auto_trigger,
            base_auto_trigger_enabled=base_auto_trigger_enabled,
            request_options=request_options,
        )
        return _response.data

    def get_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomEventVersionDraft:
        """
        Read the in-progress successor of a published custom event, together with the version it
        would be published as. The live version keeps firing while the successor is authored.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEventVersionDraft
            The next-version draft and its classification

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.get_custom_event_version_draft(
            event_name="event_name",
        )
        """
        _response = self._raw_client.get_custom_event_version_draft(event_name, request_options=request_options)
        return _response.data

    def put_custom_event_version_draft(
        self,
        event_name_: str,
        *,
        event_name: str,
        event_title: str,
        schema_fields: typing.Dict[str, CustomSchemaField],
        entity_graph: GraphDefinition,
        event_description: typing.Optional[str] = OMIT,
        event_tags: typing.Optional[typing.Sequence[str]] = OMIT,
        entity_operation: typing.Optional[EntityOperationTrigger] = OMIT,
        automation_trigger: typing.Optional[bool] = OMIT,
        api_trigger: typing.Optional[bool] = OMIT,
        automation_trigger_only: typing.Optional[bool] = OMIT,
        automation_trigger_seed_node: typing.Optional[str] = OMIT,
        mapping: typing.Optional[EventMapping] = OMIT,
        lineage: typing.Optional[CustomEventLineage] = OMIT,
        example: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomEventVersionDraft:
        """
        Create or replace the successor of a published custom event. The published definition stays
        immutable and keeps firing; only publishing the draft promotes it.

        The response classifies the change against the live version: additive changes mint a MINOR,
        a changed projection mints a MAJOR (the schema is identical, so nothing else would warn a
        pinned consumer that the values moved), and removals, retypes and loosened requiredness are
        rejected as `blocked` because no sound downgrade can be generated for them.

        Parameters
        ----------
        event_name_ : str

        event_name : str

        event_title : str

        schema_fields : typing.Dict[str, CustomSchemaField]

        entity_graph : GraphDefinition

        event_description : typing.Optional[str]

        event_tags : typing.Optional[typing.Sequence[str]]

        entity_operation : typing.Optional[EntityOperationTrigger]

        automation_trigger : typing.Optional[bool]

        api_trigger : typing.Optional[bool]
            Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.

        automation_trigger_only : typing.Optional[bool]
            Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.

        automation_trigger_seed_node : typing.Optional[str]
            Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.

        mapping : typing.Optional[EventMapping]

        lineage : typing.Optional[CustomEventLineage]

        example : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEventVersionDraft
            The stored draft and its classification

        Examples
        --------
        from fern import FernApi, GraphDefinition, GraphEdge, GraphNode, PrimitiveField

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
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
                        "description": "ISO 8601 timestamp when reading was taken",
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
        """
        _response = self._raw_client.put_custom_event_version_draft(
            event_name_,
            event_name=event_name,
            event_title=event_title,
            schema_fields=schema_fields,
            entity_graph=entity_graph,
            event_description=event_description,
            event_tags=event_tags,
            entity_operation=entity_operation,
            automation_trigger=automation_trigger,
            api_trigger=api_trigger,
            automation_trigger_only=automation_trigger_only,
            automation_trigger_seed_node=automation_trigger_seed_node,
            mapping=mapping,
            lineage=lineage,
            example=example,
            request_options=request_options,
        )
        return _response.data

    def delete_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Discard the next-version draft. The published version is untouched.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.delete_custom_event_version_draft(
            event_name="event_name",
        )
        """
        _response = self._raw_client.delete_custom_event_version_draft(event_name, request_options=request_options)
        return _response.data

    def publish_custom_event_version(
        self,
        event_name: str,
        *,
        change_summary: typing.Optional[str] = OMIT,
        change_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Publish the next-version draft as the event's new live version.

        The version label, the declared field changes and the JSONata downgrade back to the previous
        version are all derived from the diff — never supplied by the caller — so the downgrade
        cannot disagree with the definition it accompanies. Consumers pinned to an earlier version
        keep receiving their own shape through the stamped downgrade chain.

        Parameters
        ----------
        event_name : str

        change_summary : typing.Optional[str]
            One line describing what changed, shown on the event's version timeline. Derived from the
            diff when omitted.

        change_notes : typing.Optional[str]
            Optional longer-form prose (markdown) for the version timeline.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            The newly live event configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.publish_custom_event_version(
            event_name="event_name",
        )
        """
        _response = self._raw_client.publish_custom_event_version(
            event_name, change_summary=change_summary, change_notes=change_notes, request_options=request_options
        )
        return _response.data

    def get_event_json_schema(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventJsonSchema:
        """
        Retrieve the JSON Schema of a specific business event. Pass an optional
        `Epilot-Event-Version` header to retrieve a specific version's schema;
        when omitted, the event's latest version is returned.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        epilot_event_version : typing.Optional[str]
            Event payload version (`MAJOR.MINOR`). Defaults to the event's latest version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventJsonSchema
            Event JSON Schema object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.get_event_json_schema(
            event_name="event_name",
        )
        """
        _response = self._raw_client.get_event_json_schema(
            event_name, epilot_event_version=epilot_event_version, request_options=request_options
        )
        return _response.data

    def get_event_example(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Generate a sample event payload based on the event's JSON Schema. Pass an
        optional `Epilot-Event-Version` header to generate the example for a
        specific version; when omitted, the event's latest version is used.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        epilot_event_version : typing.Optional[str]
            Event payload version (`MAJOR.MINOR`). Defaults to the event's latest version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sample event payload object

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.get_event_example(
            event_name="event_name",
        )
        """
        _response = self._raw_client.get_event_example(
            event_name, epilot_event_version=epilot_event_version, request_options=request_options
        )
        return _response.data

    def list_event_versions(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EventVersionRegistrySummary:
        """
        List every known version of an event, along with the `latest`
        and the set of currently `active` versions. See §3.2 of the
        Event Payload Versioning RFC.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventVersionRegistrySummary
            Registry summary for the event.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.list_event_versions(
            event_name="event_name",
        )
        """
        _response = self._raw_client.list_event_versions(event_name, request_options=request_options)
        return _response.data

    def search_event_history(
        self,
        event_name: str,
        *,
        limit: typing.Optional[int] = OMIT,
        cursor: typing.Optional[SearchOptionsCursor] = OMIT,
        timestamp: typing.Optional[SearchOptionsTimestamp] = OMIT,
        event_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchEventHistoryResponse:
        """
        Paginated history of events

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        limit : typing.Optional[int]
            Maximum number of results to return

        cursor : typing.Optional[SearchOptionsCursor]
            Cursor for pagination. Use the next_cursor from the previous response to get the next page.

        timestamp : typing.Optional[SearchOptionsTimestamp]
            Filter events by timestamp range

        event_id : typing.Optional[str]
            Filter by specific event ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchEventHistoryResponse
            List of events in the event history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.search_event_history(
            event_name="event_name",
        )
        """
        _response = self._raw_client.search_event_history(
            event_name,
            limit=limit,
            cursor=cursor,
            timestamp=timestamp,
            event_id=event_id,
            request_options=request_options,
        )
        return _response.data

    def search_event_history_v2(
        self,
        event_name: str,
        *,
        fields: typing.Optional[FieldsParam] = OMIT,
        limit: typing.Optional[int] = OMIT,
        cursor: typing.Optional[SearchOptionsCursor] = OMIT,
        timestamp: typing.Optional[SearchOptionsTimestamp] = OMIT,
        event_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchEventHistoryV2Response:
        """
        Paginated history of events with projected/lightweight payload (v2).

        Returns `EventSummary` objects instead of fully hydrated `Event` objects:
        hydrated entity objects (values carrying `_schema`/`_id`) are reduced to
        reference stubs `{_schema, _id, _title}` — the full entity is recoverable
        via GET /v2/events/{event_name}/history/{event_id} or by hitting
        entity-api directly with the `_id`.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        fields : typing.Optional[FieldsParam]

        limit : typing.Optional[int]
            Maximum number of results to return

        cursor : typing.Optional[SearchOptionsCursor]
            Cursor for pagination. Use the next_cursor from the previous response to get the next page.

        timestamp : typing.Optional[SearchOptionsTimestamp]
            Filter events by timestamp range

        event_id : typing.Optional[str]
            Filter by specific event ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchEventHistoryV2Response
            List of event summaries in the event history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.search_event_history_v2(
            event_name="event_name",
        )
        """
        _response = self._raw_client.search_event_history_v2(
            event_name,
            fields=fields,
            limit=limit,
            cursor=cursor,
            timestamp=timestamp,
            event_id=event_id,
            request_options=request_options,
        )
        return _response.data

    def get_historical_event(
        self, event_name: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Event:
        """
        Fetch a single historical event by id with full hydration

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        event_id : str
            Unique event identifier (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            The fully hydrated historical event

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )
        client.event_catalog.get_historical_event(
            event_name="event_name",
            event_id="event_id",
        )
        """
        _response = self._raw_client.get_historical_event(event_name, event_id, request_options=request_options)
        return _response.data

    def trigger_event(
        self,
        event_name: str,
        *,
        seed: typing.Optional[TriggerEventPayloadSeed] = OMIT,
        fields: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        skip_hydration: typing.Optional[typing.Sequence[str]] = OMIT,
        trigger_source_type: typing.Optional[str] = OMIT,
        trigger_source: typing.Optional[str] = OMIT,
        automation_chain: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TriggerEventResponse:
        """
        Explicitly trigger an event by providing input field values and an optional entity seed
        for graph hydration. The event must be enabled for the organization.

        - For events with an entity_graph, a seed (entity_id + node_id) is required
        - For events without an entity_graph, only fields are needed
        - Entity operation context fields (operation, trigger_entity, activity_id, activity_type)
          are not included when triggering via API
        - Events marked `automation_trigger_only` require `_trigger_source_type: automation` and a
          stable execution/action ID in `_trigger_source`; retries with that ID return the same
          logical event, including while durable delivery is pending

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        seed : typing.Optional[TriggerEventPayloadSeed]
            Entity seed for graph hydration. Required for events that have an entity_graph defined.
            Specifies which entity to start graph traversal from.

        fields : typing.Optional[typing.Dict[str, typing.Any]]
            Input field values for built-in events. Keys must match the event's
            schema_fields definitions. Values are validated against each
            field's JSON Schema. Ignored for custom events, whose fields are
            always projected from the entity graph.

        skip_hydration : typing.Optional[typing.Sequence[str]]
            Optional list of node IDs to skip during entity graph hydration.
            These nodes will be null/undefined in the event payload.

        trigger_source_type : typing.Optional[str]
            The type of system that triggered the event.
            Examples: api, automation, operation, portal_user
            Defaults to "api" if not specified.

        trigger_source : typing.Optional[str]
            Identifier of the specific trigger source.
            Examples: user ID, automation execution ID, activity ID, portal user email
            Defaults to the calling user ID if not specified.
            Required for events marked `automation_trigger_only` and must remain stable across
            action retries.

        automation_chain : typing.Optional[typing.Sequence[str]]
            Ordered automation flow ids that caused this trigger (at most 100); propagated verbatim onto the published event for automation loop prevention.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TriggerEventResponse
            Event published successfully

        Examples
        --------
        from fern import FernApi, TriggerEventPayloadSeed

        client = FernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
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
        """
        _response = self._raw_client.trigger_event(
            event_name,
            seed=seed,
            fields=fields,
            skip_hydration=skip_hydration,
            trigger_source_type=trigger_source_type,
            trigger_source=trigger_source,
            automation_chain=automation_chain,
            request_options=request_options,
        )
        return _response.data


class AsyncEventCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventCatalogClient
        """
        return self._raw_client

    async def list_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> ListEventsResponse:
        """
        Retrieve list of available business events

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListEventsResponse
            A JSON array of event objects

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.list_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_events(request_options=request_options)
        return _response.data

    async def create_custom_event(
        self,
        *,
        event_name: str,
        event_title: str,
        schema_fields: typing.Dict[str, CustomSchemaField],
        entity_graph: GraphDefinition,
        event_description: typing.Optional[str] = OMIT,
        event_tags: typing.Optional[typing.Sequence[str]] = OMIT,
        entity_operation: typing.Optional[EntityOperationTrigger] = OMIT,
        automation_trigger: typing.Optional[bool] = OMIT,
        api_trigger: typing.Optional[bool] = OMIT,
        automation_trigger_only: typing.Optional[bool] = OMIT,
        automation_trigger_seed_node: typing.Optional[str] = OMIT,
        mapping: typing.Optional[EventMapping] = OMIT,
        lineage: typing.Optional[CustomEventLineage] = OMIT,
        example: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Reserve an org-scoped custom event name and persist its immutable v1.0 draft definition. Custom events are always projected from an entity graph: entity_graph is required and, in guided mapping mode, every schema field needs a graph_source expression. Caller-supplied trigger fields are ignored for custom events.

        Parameters
        ----------
        event_name : str

        event_title : str

        schema_fields : typing.Dict[str, CustomSchemaField]

        entity_graph : GraphDefinition

        event_description : typing.Optional[str]

        event_tags : typing.Optional[typing.Sequence[str]]

        entity_operation : typing.Optional[EntityOperationTrigger]

        automation_trigger : typing.Optional[bool]

        api_trigger : typing.Optional[bool]
            Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.

        automation_trigger_only : typing.Optional[bool]
            Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.

        automation_trigger_seed_node : typing.Optional[str]
            Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.

        mapping : typing.Optional[EventMapping]

        lineage : typing.Optional[CustomEventLineage]

        example : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Custom event draft created

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            GraphDefinition,
            GraphEdge,
            GraphNode,
            PrimitiveField,
        )

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.create_custom_event(
                event_name="event_name",
                event_title="event_title",
                schema_fields={
                    "key": PrimitiveField(
                        json_schema={
                            "type": "string",
                            "format": "date-time",
                            "description": "ISO 8601 timestamp when reading was taken",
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


        asyncio.run(main())
        """
        _response = await self._raw_client.create_custom_event(
            event_name=event_name,
            event_title=event_title,
            schema_fields=schema_fields,
            entity_graph=entity_graph,
            event_description=event_description,
            event_tags=event_tags,
            entity_operation=entity_operation,
            automation_trigger=automation_trigger,
            api_trigger=api_trigger,
            automation_trigger_only=automation_trigger_only,
            automation_trigger_seed_node=automation_trigger_seed_node,
            mapping=mapping,
            lineage=lineage,
            example=example,
            request_options=request_options,
        )
        return _response.data

    async def get_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EventConfig:
        """
        Retrieve the configuration of a specific business event

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Event configuration object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.get_event(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event(event_name, request_options=request_options)
        return _response.data

    async def replace_custom_event_draft(
        self,
        event_name_: str,
        *,
        event_name: str,
        event_title: str,
        schema_fields: typing.Dict[str, CustomSchemaField],
        entity_graph: GraphDefinition,
        event_description: typing.Optional[str] = OMIT,
        event_tags: typing.Optional[typing.Sequence[str]] = OMIT,
        entity_operation: typing.Optional[EntityOperationTrigger] = OMIT,
        automation_trigger: typing.Optional[bool] = OMIT,
        api_trigger: typing.Optional[bool] = OMIT,
        automation_trigger_only: typing.Optional[bool] = OMIT,
        automation_trigger_seed_node: typing.Optional[str] = OMIT,
        mapping: typing.Optional[EventMapping] = OMIT,
        lineage: typing.Optional[CustomEventLineage] = OMIT,
        example: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Replace the complete v1.0 definition of an org-scoped custom event while it is still an
        unpublished draft. Drafts have no consumers, so their definition is not yet immutable;
        the event name is the identity and cannot change. Publication remains a separate action.

        Parameters
        ----------
        event_name_ : str

        event_name : str

        event_title : str

        schema_fields : typing.Dict[str, CustomSchemaField]

        entity_graph : GraphDefinition

        event_description : typing.Optional[str]

        event_tags : typing.Optional[typing.Sequence[str]]

        entity_operation : typing.Optional[EntityOperationTrigger]

        automation_trigger : typing.Optional[bool]

        api_trigger : typing.Optional[bool]
            Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.

        automation_trigger_only : typing.Optional[bool]
            Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.

        automation_trigger_seed_node : typing.Optional[str]
            Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.

        mapping : typing.Optional[EventMapping]

        lineage : typing.Optional[CustomEventLineage]

        example : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Updated draft event configuration

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            GraphDefinition,
            GraphEdge,
            GraphNode,
            PrimitiveField,
        )

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.replace_custom_event_draft(
                event_name_="event_name",
                event_name="event_name",
                event_title="event_title",
                schema_fields={
                    "key": PrimitiveField(
                        json_schema={
                            "type": "string",
                            "format": "date-time",
                            "description": "ISO 8601 timestamp when reading was taken",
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


        asyncio.run(main())
        """
        _response = await self._raw_client.replace_custom_event_draft(
            event_name_,
            event_name=event_name,
            event_title=event_title,
            schema_fields=schema_fields,
            entity_graph=entity_graph,
            event_description=event_description,
            event_tags=event_tags,
            entity_operation=entity_operation,
            automation_trigger=automation_trigger,
            api_trigger=api_trigger,
            automation_trigger_only=automation_trigger_only,
            automation_trigger_seed_node=automation_trigger_seed_node,
            mapping=mapping,
            lineage=lineage,
            example=example,
            request_options=request_options,
        )
        return _response.data

    async def deprecate_custom_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Soft-deprecate an org-scoped custom event. Definitions and v1.0 history remain readable.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.deprecate_custom_event(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deprecate_custom_event(event_name, request_options=request_options)
        return _response.data

    async def patch_event(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        success_criteria: typing.Optional[typing.Sequence[SuccessCriterion]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Update the configuration of a specific business event for the organization

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        enabled : typing.Optional[bool]

        auto_trigger : typing.Optional[bool]

        success_criteria : typing.Optional[typing.Sequence[SuccessCriterion]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Updated event configuration object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.patch_event(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_event(
            event_name,
            enabled=enabled,
            auto_trigger=auto_trigger,
            success_criteria=success_criteria,
            request_options=request_options,
        )
        return _response.data

    async def preview_custom_event(
        self,
        event_name: str,
        *,
        seed: typing.Optional[TriggerEventPayloadSeed] = OMIT,
        fields: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        skip_hydration: typing.Optional[typing.Sequence[str]] = OMIT,
        trigger_source_type: typing.Optional[str] = OMIT,
        trigger_source: typing.Optional[str] = OMIT,
        automation_chain: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PreviewEventResponse:
        """
        Assemble and fully validate a persisted custom-event draft without publishing it.

        Parameters
        ----------
        event_name : str

        seed : typing.Optional[TriggerEventPayloadSeed]
            Entity seed for graph hydration. Required for events that have an entity_graph defined.
            Specifies which entity to start graph traversal from.

        fields : typing.Optional[typing.Dict[str, typing.Any]]
            Input field values for built-in events. Keys must match the event's
            schema_fields definitions. Values are validated against each
            field's JSON Schema. Ignored for custom events, whose fields are
            always projected from the entity graph.

        skip_hydration : typing.Optional[typing.Sequence[str]]
            Optional list of node IDs to skip during entity graph hydration.
            These nodes will be null/undefined in the event payload.

        trigger_source_type : typing.Optional[str]
            The type of system that triggered the event.
            Examples: api, automation, operation, portal_user
            Defaults to "api" if not specified.

        trigger_source : typing.Optional[str]
            Identifier of the specific trigger source.
            Examples: user ID, automation execution ID, activity ID, portal user email
            Defaults to the calling user ID if not specified.
            Required for events marked `automation_trigger_only` and must remain stable across
            action retries.

        automation_chain : typing.Optional[typing.Sequence[str]]
            Ordered automation flow ids that caused this trigger (at most 100); propagated verbatim onto the published event for automation loop prevention.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewEventResponse
            Deterministic preview result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TriggerEventPayloadSeed

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.preview_custom_event(
                event_name="event_name",
                seed=TriggerEventPayloadSeed(
                    entity_id="3fa85f64-5717-4562-b3fc-2c963f66afa6",
                    node_id="ticket",
                ),
                trigger_source_type="automation",
                trigger_source="execution-id/action-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_custom_event(
            event_name,
            seed=seed,
            fields=fields,
            skip_hydration=skip_hydration,
            trigger_source_type=trigger_source_type,
            trigger_source=trigger_source,
            automation_chain=automation_chain,
            request_options=request_options,
        )
        return _response.data

    async def publish_custom_event_definition(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        base_auto_trigger_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Conditionally activate an immutable custom-event v1.0 definition.

        Parameters
        ----------
        event_name : str

        enabled : typing.Optional[bool]

        auto_trigger : typing.Optional[bool]

        base_auto_trigger_enabled : typing.Optional[bool]
            Optional publication choice. False disables only the named lineage base event's org auto-trigger overlay.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            Published event configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.publish_custom_event_definition(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_custom_event_definition(
            event_name,
            enabled=enabled,
            auto_trigger=auto_trigger,
            base_auto_trigger_enabled=base_auto_trigger_enabled,
            request_options=request_options,
        )
        return _response.data

    async def get_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomEventVersionDraft:
        """
        Read the in-progress successor of a published custom event, together with the version it
        would be published as. The live version keeps firing while the successor is authored.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEventVersionDraft
            The next-version draft and its classification

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.get_custom_event_version_draft(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_custom_event_version_draft(event_name, request_options=request_options)
        return _response.data

    async def put_custom_event_version_draft(
        self,
        event_name_: str,
        *,
        event_name: str,
        event_title: str,
        schema_fields: typing.Dict[str, CustomSchemaField],
        entity_graph: GraphDefinition,
        event_description: typing.Optional[str] = OMIT,
        event_tags: typing.Optional[typing.Sequence[str]] = OMIT,
        entity_operation: typing.Optional[EntityOperationTrigger] = OMIT,
        automation_trigger: typing.Optional[bool] = OMIT,
        api_trigger: typing.Optional[bool] = OMIT,
        automation_trigger_only: typing.Optional[bool] = OMIT,
        automation_trigger_seed_node: typing.Optional[str] = OMIT,
        mapping: typing.Optional[EventMapping] = OMIT,
        lineage: typing.Optional[CustomEventLineage] = OMIT,
        example: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomEventVersionDraft:
        """
        Create or replace the successor of a published custom event. The published definition stays
        immutable and keeps firing; only publishing the draft promotes it.

        The response classifies the change against the live version: additive changes mint a MINOR,
        a changed projection mints a MAJOR (the schema is identical, so nothing else would warn a
        pinned consumer that the values moved), and removals, retypes and loosened requiredness are
        rejected as `blocked` because no sound downgrade can be generated for them.

        Parameters
        ----------
        event_name_ : str

        event_name : str

        event_title : str

        schema_fields : typing.Dict[str, CustomSchemaField]

        entity_graph : GraphDefinition

        event_description : typing.Optional[str]

        event_tags : typing.Optional[typing.Sequence[str]]

        entity_operation : typing.Optional[EntityOperationTrigger]

        automation_trigger : typing.Optional[bool]

        api_trigger : typing.Optional[bool]
            Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.

        automation_trigger_only : typing.Optional[bool]
            Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.

        automation_trigger_seed_node : typing.Optional[str]
            Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.

        mapping : typing.Optional[EventMapping]

        lineage : typing.Optional[CustomEventLineage]

        example : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomEventVersionDraft
            The stored draft and its classification

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            GraphDefinition,
            GraphEdge,
            GraphNode,
            PrimitiveField,
        )

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.put_custom_event_version_draft(
                event_name_="event_name",
                event_name="event_name",
                event_title="event_title",
                schema_fields={
                    "key": PrimitiveField(
                        json_schema={
                            "type": "string",
                            "format": "date-time",
                            "description": "ISO 8601 timestamp when reading was taken",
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


        asyncio.run(main())
        """
        _response = await self._raw_client.put_custom_event_version_draft(
            event_name_,
            event_name=event_name,
            event_title=event_title,
            schema_fields=schema_fields,
            entity_graph=entity_graph,
            event_description=event_description,
            event_tags=event_tags,
            entity_operation=entity_operation,
            automation_trigger=automation_trigger,
            api_trigger=api_trigger,
            automation_trigger_only=automation_trigger_only,
            automation_trigger_seed_node=automation_trigger_seed_node,
            mapping=mapping,
            lineage=lineage,
            example=example,
            request_options=request_options,
        )
        return _response.data

    async def delete_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Discard the next-version draft. The published version is untouched.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.delete_custom_event_version_draft(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_custom_event_version_draft(
            event_name, request_options=request_options
        )
        return _response.data

    async def publish_custom_event_version(
        self,
        event_name: str,
        *,
        change_summary: typing.Optional[str] = OMIT,
        change_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventConfig:
        """
        Publish the next-version draft as the event's new live version.

        The version label, the declared field changes and the JSONata downgrade back to the previous
        version are all derived from the diff — never supplied by the caller — so the downgrade
        cannot disagree with the definition it accompanies. Consumers pinned to an earlier version
        keep receiving their own shape through the stamped downgrade chain.

        Parameters
        ----------
        event_name : str

        change_summary : typing.Optional[str]
            One line describing what changed, shown on the event's version timeline. Derived from the
            diff when omitted.

        change_notes : typing.Optional[str]
            Optional longer-form prose (markdown) for the version timeline.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventConfig
            The newly live event configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.publish_custom_event_version(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_custom_event_version(
            event_name, change_summary=change_summary, change_notes=change_notes, request_options=request_options
        )
        return _response.data

    async def get_event_json_schema(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventJsonSchema:
        """
        Retrieve the JSON Schema of a specific business event. Pass an optional
        `Epilot-Event-Version` header to retrieve a specific version's schema;
        when omitted, the event's latest version is returned.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        epilot_event_version : typing.Optional[str]
            Event payload version (`MAJOR.MINOR`). Defaults to the event's latest version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventJsonSchema
            Event JSON Schema object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.get_event_json_schema(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event_json_schema(
            event_name, epilot_event_version=epilot_event_version, request_options=request_options
        )
        return _response.data

    async def get_event_example(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, typing.Any]:
        """
        Generate a sample event payload based on the event's JSON Schema. Pass an
        optional `Epilot-Event-Version` header to generate the example for a
        specific version; when omitted, the event's latest version is used.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        epilot_event_version : typing.Optional[str]
            Event payload version (`MAJOR.MINOR`). Defaults to the event's latest version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Sample event payload object

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.get_event_example(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event_example(
            event_name, epilot_event_version=epilot_event_version, request_options=request_options
        )
        return _response.data

    async def list_event_versions(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EventVersionRegistrySummary:
        """
        List every known version of an event, along with the `latest`
        and the set of currently `active` versions. See §3.2 of the
        Event Payload Versioning RFC.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventVersionRegistrySummary
            Registry summary for the event.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.list_event_versions(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_event_versions(event_name, request_options=request_options)
        return _response.data

    async def search_event_history(
        self,
        event_name: str,
        *,
        limit: typing.Optional[int] = OMIT,
        cursor: typing.Optional[SearchOptionsCursor] = OMIT,
        timestamp: typing.Optional[SearchOptionsTimestamp] = OMIT,
        event_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchEventHistoryResponse:
        """
        Paginated history of events

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        limit : typing.Optional[int]
            Maximum number of results to return

        cursor : typing.Optional[SearchOptionsCursor]
            Cursor for pagination. Use the next_cursor from the previous response to get the next page.

        timestamp : typing.Optional[SearchOptionsTimestamp]
            Filter events by timestamp range

        event_id : typing.Optional[str]
            Filter by specific event ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchEventHistoryResponse
            List of events in the event history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.search_event_history(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_event_history(
            event_name,
            limit=limit,
            cursor=cursor,
            timestamp=timestamp,
            event_id=event_id,
            request_options=request_options,
        )
        return _response.data

    async def search_event_history_v2(
        self,
        event_name: str,
        *,
        fields: typing.Optional[FieldsParam] = OMIT,
        limit: typing.Optional[int] = OMIT,
        cursor: typing.Optional[SearchOptionsCursor] = OMIT,
        timestamp: typing.Optional[SearchOptionsTimestamp] = OMIT,
        event_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchEventHistoryV2Response:
        """
        Paginated history of events with projected/lightweight payload (v2).

        Returns `EventSummary` objects instead of fully hydrated `Event` objects:
        hydrated entity objects (values carrying `_schema`/`_id`) are reduced to
        reference stubs `{_schema, _id, _title}` — the full entity is recoverable
        via GET /v2/events/{event_name}/history/{event_id} or by hitting
        entity-api directly with the `_id`.

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        fields : typing.Optional[FieldsParam]

        limit : typing.Optional[int]
            Maximum number of results to return

        cursor : typing.Optional[SearchOptionsCursor]
            Cursor for pagination. Use the next_cursor from the previous response to get the next page.

        timestamp : typing.Optional[SearchOptionsTimestamp]
            Filter events by timestamp range

        event_id : typing.Optional[str]
            Filter by specific event ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchEventHistoryV2Response
            List of event summaries in the event history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.search_event_history_v2(
                event_name="event_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search_event_history_v2(
            event_name,
            fields=fields,
            limit=limit,
            cursor=cursor,
            timestamp=timestamp,
            event_id=event_id,
            request_options=request_options,
        )
        return _response.data

    async def get_historical_event(
        self, event_name: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Event:
        """
        Fetch a single historical event by id with full hydration

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        event_id : str
            Unique event identifier (ULID)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Event
            The fully hydrated historical event

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.get_historical_event(
                event_name="event_name",
                event_id="event_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_historical_event(event_name, event_id, request_options=request_options)
        return _response.data

    async def trigger_event(
        self,
        event_name: str,
        *,
        seed: typing.Optional[TriggerEventPayloadSeed] = OMIT,
        fields: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        skip_hydration: typing.Optional[typing.Sequence[str]] = OMIT,
        trigger_source_type: typing.Optional[str] = OMIT,
        trigger_source: typing.Optional[str] = OMIT,
        automation_chain: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TriggerEventResponse:
        """
        Explicitly trigger an event by providing input field values and an optional entity seed
        for graph hydration. The event must be enabled for the organization.

        - For events with an entity_graph, a seed (entity_id + node_id) is required
        - For events without an entity_graph, only fields are needed
        - Entity operation context fields (operation, trigger_entity, activity_id, activity_type)
          are not included when triggering via API
        - Events marked `automation_trigger_only` require `_trigger_source_type: automation` and a
          stable execution/action ID in `_trigger_source`; retries with that ID return the same
          logical event, including while durable delivery is pending

        Parameters
        ----------
        event_name : str
            Unique human readable name of the event

        seed : typing.Optional[TriggerEventPayloadSeed]
            Entity seed for graph hydration. Required for events that have an entity_graph defined.
            Specifies which entity to start graph traversal from.

        fields : typing.Optional[typing.Dict[str, typing.Any]]
            Input field values for built-in events. Keys must match the event's
            schema_fields definitions. Values are validated against each
            field's JSON Schema. Ignored for custom events, whose fields are
            always projected from the entity graph.

        skip_hydration : typing.Optional[typing.Sequence[str]]
            Optional list of node IDs to skip during entity graph hydration.
            These nodes will be null/undefined in the event payload.

        trigger_source_type : typing.Optional[str]
            The type of system that triggered the event.
            Examples: api, automation, operation, portal_user
            Defaults to "api" if not specified.

        trigger_source : typing.Optional[str]
            Identifier of the specific trigger source.
            Examples: user ID, automation execution ID, activity ID, portal user email
            Defaults to the calling user ID if not specified.
            Required for events marked `automation_trigger_only` and must remain stable across
            action retries.

        automation_chain : typing.Optional[typing.Sequence[str]]
            Ordered automation flow ids that caused this trigger (at most 100); propagated verbatim onto the published event for automation loop prevention.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TriggerEventResponse
            Event published successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, TriggerEventPayloadSeed

        client = AsyncFernApi(
            epilot_org_id="YOUR_EPILOT_ORG_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.event_catalog.trigger_event(
                event_name="event_name",
                seed=TriggerEventPayloadSeed(
                    entity_id="3fa85f64-5717-4562-b3fc-2c963f66afa6",
                    node_id="ticket",
                ),
                trigger_source_type="automation",
                trigger_source="execution-id/action-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.trigger_event(
            event_name,
            seed=seed,
            fields=fields,
            skip_hydration=skip_hydration,
            trigger_source_type=trigger_source_type,
            trigger_source=trigger_source,
            automation_chain=automation_chain,
            request_options=request_options,
        )
        return _response.data
