

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.too_early_error import TooEarlyError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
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
from .types.list_events_response import ListEventsResponse
from .types.search_event_history_response import SearchEventHistoryResponse
from .types.search_event_history_v2response import SearchEventHistoryV2Response
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventCatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListEventsResponse]:
        """
        Retrieve list of available business events

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListEventsResponse]
            A JSON array of event objects
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListEventsResponse,
                    parse_obj_as(
                        type_=ListEventsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[EventConfig]:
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
        HttpResponse[EventConfig]
            Custom event draft created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/events",
            method="POST",
            json={
                "event_name": event_name,
                "event_title": event_title,
                "event_description": event_description,
                "event_tags": event_tags,
                "schema_fields": convert_and_respect_annotation_metadata(
                    object_=schema_fields, annotation=typing.Dict[str, CustomSchemaField], direction="write"
                ),
                "entity_graph": convert_and_respect_annotation_metadata(
                    object_=entity_graph, annotation=GraphDefinition, direction="write"
                ),
                "entity_operation": convert_and_respect_annotation_metadata(
                    object_=entity_operation, annotation=EntityOperationTrigger, direction="write"
                ),
                "automation_trigger": automation_trigger,
                "api_trigger": api_trigger,
                "automation_trigger_only": automation_trigger_only,
                "automation_trigger_seed_node": automation_trigger_seed_node,
                "mapping": convert_and_respect_annotation_metadata(
                    object_=mapping, annotation=EventMapping, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=CustomEventLineage, direction="write"
                ),
                "example": example,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EventConfig]:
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
        HttpResponse[EventConfig]
            Event configuration object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[EventConfig]:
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
        HttpResponse[EventConfig]
            Updated draft event configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name_)}",
            method="PUT",
            json={
                "event_name": event_name,
                "event_title": event_title,
                "event_description": event_description,
                "event_tags": event_tags,
                "schema_fields": convert_and_respect_annotation_metadata(
                    object_=schema_fields, annotation=typing.Dict[str, CustomSchemaField], direction="write"
                ),
                "entity_graph": convert_and_respect_annotation_metadata(
                    object_=entity_graph, annotation=GraphDefinition, direction="write"
                ),
                "entity_operation": convert_and_respect_annotation_metadata(
                    object_=entity_operation, annotation=EntityOperationTrigger, direction="write"
                ),
                "automation_trigger": automation_trigger,
                "api_trigger": api_trigger,
                "automation_trigger_only": automation_trigger_only,
                "automation_trigger_seed_node": automation_trigger_seed_node,
                "mapping": convert_and_respect_annotation_metadata(
                    object_=mapping, annotation=EventMapping, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=CustomEventLineage, direction="write"
                ),
                "example": example,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deprecate_custom_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Soft-deprecate an org-scoped custom event. Definitions and v1.0 history remain readable.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def patch_event(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        success_criteria: typing.Optional[typing.Sequence[SuccessCriterion]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventConfig]:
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
        HttpResponse[EventConfig]
            Updated event configuration object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}",
            method="PATCH",
            json={
                "enabled": enabled,
                "auto_trigger": auto_trigger,
                "success_criteria": convert_and_respect_annotation_metadata(
                    object_=success_criteria, annotation=typing.Sequence[SuccessCriterion], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PreviewEventResponse]:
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
        HttpResponse[PreviewEventResponse]
            Deterministic preview result
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:preview",
            method="POST",
            json={
                "seed": convert_and_respect_annotation_metadata(
                    object_=seed, annotation=TriggerEventPayloadSeed, direction="write"
                ),
                "fields": fields,
                "skip_hydration": skip_hydration,
                "_trigger_source_type": trigger_source_type,
                "_trigger_source": trigger_source,
                "_automation_chain": automation_chain,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PreviewEventResponse,
                    parse_obj_as(
                        type_=PreviewEventResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def publish_custom_event_definition(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        base_auto_trigger_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventConfig]:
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
        HttpResponse[EventConfig]
            Published event configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:publish",
            method="POST",
            json={
                "enabled": enabled,
                "auto_trigger": auto_trigger,
                "base_auto_trigger_enabled": base_auto_trigger_enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomEventVersionDraft]:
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
        HttpResponse[CustomEventVersionDraft]
            The next-version draft and its classification
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/version_draft",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomEventVersionDraft,
                    parse_obj_as(
                        type_=CustomEventVersionDraft,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[CustomEventVersionDraft]:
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
        HttpResponse[CustomEventVersionDraft]
            The stored draft and its classification
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name_)}/version_draft",
            method="PUT",
            json={
                "event_name": event_name,
                "event_title": event_title,
                "event_description": event_description,
                "event_tags": event_tags,
                "schema_fields": convert_and_respect_annotation_metadata(
                    object_=schema_fields, annotation=typing.Dict[str, CustomSchemaField], direction="write"
                ),
                "entity_graph": convert_and_respect_annotation_metadata(
                    object_=entity_graph, annotation=GraphDefinition, direction="write"
                ),
                "entity_operation": convert_and_respect_annotation_metadata(
                    object_=entity_operation, annotation=EntityOperationTrigger, direction="write"
                ),
                "automation_trigger": automation_trigger,
                "api_trigger": api_trigger,
                "automation_trigger_only": automation_trigger_only,
                "automation_trigger_seed_node": automation_trigger_seed_node,
                "mapping": convert_and_respect_annotation_metadata(
                    object_=mapping, annotation=EventMapping, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=CustomEventLineage, direction="write"
                ),
                "example": example,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomEventVersionDraft,
                    parse_obj_as(
                        type_=CustomEventVersionDraft,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Discard the next-version draft. The published version is untouched.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/version_draft",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def publish_custom_event_version(
        self,
        event_name: str,
        *,
        change_summary: typing.Optional[str] = OMIT,
        change_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventConfig]:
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
        HttpResponse[EventConfig]
            The newly live event configuration
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/version_draft:publish",
            method="POST",
            json={
                "change_summary": change_summary,
                "change_notes": change_notes,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_event_json_schema(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventJsonSchema]:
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
        HttpResponse[EventJsonSchema]
            Event JSON Schema object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/json_schema",
            method="GET",
            headers={
                "Epilot-Event-Version": str(epilot_event_version) if epilot_event_version is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventJsonSchema,
                    parse_obj_as(
                        type_=EventJsonSchema,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_event_example(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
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
        HttpResponse[typing.Dict[str, typing.Any]]
            Sample event payload object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/example",
            method="GET",
            headers={
                "Epilot-Event-Version": str(epilot_event_version) if epilot_event_version is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def list_event_versions(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EventVersionRegistrySummary]:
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
        HttpResponse[EventVersionRegistrySummary]
            Registry summary for the event.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventVersionRegistrySummary,
                    parse_obj_as(
                        type_=EventVersionRegistrySummary,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def search_event_history(
        self,
        event_name: str,
        *,
        limit: typing.Optional[int] = OMIT,
        cursor: typing.Optional[SearchOptionsCursor] = OMIT,
        timestamp: typing.Optional[SearchOptionsTimestamp] = OMIT,
        event_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchEventHistoryResponse]:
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
        HttpResponse[SearchEventHistoryResponse]
            List of events in the event history
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:history",
            method="POST",
            json={
                "limit": limit,
                "cursor": convert_and_respect_annotation_metadata(
                    object_=cursor, annotation=SearchOptionsCursor, direction="write"
                ),
                "timestamp": convert_and_respect_annotation_metadata(
                    object_=timestamp, annotation=SearchOptionsTimestamp, direction="write"
                ),
                "event_id": event_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchEventHistoryResponse,
                    parse_obj_as(
                        type_=SearchEventHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[SearchEventHistoryV2Response]:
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
        HttpResponse[SearchEventHistoryV2Response]
            List of event summaries in the event history
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/events/{encode_path_param(event_name)}:history",
            method="POST",
            json={
                "fields": fields,
                "limit": limit,
                "cursor": convert_and_respect_annotation_metadata(
                    object_=cursor, annotation=SearchOptionsCursor, direction="write"
                ),
                "timestamp": convert_and_respect_annotation_metadata(
                    object_=timestamp, annotation=SearchOptionsTimestamp, direction="write"
                ),
                "event_id": event_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchEventHistoryV2Response,
                    parse_obj_as(
                        type_=SearchEventHistoryV2Response,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_historical_event(
        self, event_name: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Event]:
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
        HttpResponse[Event]
            The fully hydrated historical event
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/events/{encode_path_param(event_name)}/history/{encode_path_param(event_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[TriggerEventResponse]:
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
        HttpResponse[TriggerEventResponse]
            Event published successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:trigger",
            method="POST",
            json={
                "seed": convert_and_respect_annotation_metadata(
                    object_=seed, annotation=TriggerEventPayloadSeed, direction="write"
                ),
                "fields": fields,
                "skip_hydration": skip_hydration,
                "_trigger_source_type": trigger_source_type,
                "_trigger_source": trigger_source,
                "_automation_chain": automation_chain,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TriggerEventResponse,
                    parse_obj_as(
                        type_=TriggerEventResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 425:
                raise TooEarlyError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEventCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListEventsResponse]:
        """
        Retrieve list of available business events

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListEventsResponse]
            A JSON array of event objects
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/events",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListEventsResponse,
                    parse_obj_as(
                        type_=ListEventsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[EventConfig]:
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
        AsyncHttpResponse[EventConfig]
            Custom event draft created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/events",
            method="POST",
            json={
                "event_name": event_name,
                "event_title": event_title,
                "event_description": event_description,
                "event_tags": event_tags,
                "schema_fields": convert_and_respect_annotation_metadata(
                    object_=schema_fields, annotation=typing.Dict[str, CustomSchemaField], direction="write"
                ),
                "entity_graph": convert_and_respect_annotation_metadata(
                    object_=entity_graph, annotation=GraphDefinition, direction="write"
                ),
                "entity_operation": convert_and_respect_annotation_metadata(
                    object_=entity_operation, annotation=EntityOperationTrigger, direction="write"
                ),
                "automation_trigger": automation_trigger,
                "api_trigger": api_trigger,
                "automation_trigger_only": automation_trigger_only,
                "automation_trigger_seed_node": automation_trigger_seed_node,
                "mapping": convert_and_respect_annotation_metadata(
                    object_=mapping, annotation=EventMapping, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=CustomEventLineage, direction="write"
                ),
                "example": example,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EventConfig]:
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
        AsyncHttpResponse[EventConfig]
            Event configuration object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[EventConfig]:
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
        AsyncHttpResponse[EventConfig]
            Updated draft event configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name_)}",
            method="PUT",
            json={
                "event_name": event_name,
                "event_title": event_title,
                "event_description": event_description,
                "event_tags": event_tags,
                "schema_fields": convert_and_respect_annotation_metadata(
                    object_=schema_fields, annotation=typing.Dict[str, CustomSchemaField], direction="write"
                ),
                "entity_graph": convert_and_respect_annotation_metadata(
                    object_=entity_graph, annotation=GraphDefinition, direction="write"
                ),
                "entity_operation": convert_and_respect_annotation_metadata(
                    object_=entity_operation, annotation=EntityOperationTrigger, direction="write"
                ),
                "automation_trigger": automation_trigger,
                "api_trigger": api_trigger,
                "automation_trigger_only": automation_trigger_only,
                "automation_trigger_seed_node": automation_trigger_seed_node,
                "mapping": convert_and_respect_annotation_metadata(
                    object_=mapping, annotation=EventMapping, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=CustomEventLineage, direction="write"
                ),
                "example": example,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deprecate_custom_event(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Soft-deprecate an org-scoped custom event. Definitions and v1.0 history remain readable.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def patch_event(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        success_criteria: typing.Optional[typing.Sequence[SuccessCriterion]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventConfig]:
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
        AsyncHttpResponse[EventConfig]
            Updated event configuration object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}",
            method="PATCH",
            json={
                "enabled": enabled,
                "auto_trigger": auto_trigger,
                "success_criteria": convert_and_respect_annotation_metadata(
                    object_=success_criteria, annotation=typing.Sequence[SuccessCriterion], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PreviewEventResponse]:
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
        AsyncHttpResponse[PreviewEventResponse]
            Deterministic preview result
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:preview",
            method="POST",
            json={
                "seed": convert_and_respect_annotation_metadata(
                    object_=seed, annotation=TriggerEventPayloadSeed, direction="write"
                ),
                "fields": fields,
                "skip_hydration": skip_hydration,
                "_trigger_source_type": trigger_source_type,
                "_trigger_source": trigger_source,
                "_automation_chain": automation_chain,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PreviewEventResponse,
                    parse_obj_as(
                        type_=PreviewEventResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def publish_custom_event_definition(
        self,
        event_name: str,
        *,
        enabled: typing.Optional[bool] = OMIT,
        auto_trigger: typing.Optional[bool] = OMIT,
        base_auto_trigger_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventConfig]:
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
        AsyncHttpResponse[EventConfig]
            Published event configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:publish",
            method="POST",
            json={
                "enabled": enabled,
                "auto_trigger": auto_trigger,
                "base_auto_trigger_enabled": base_auto_trigger_enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomEventVersionDraft]:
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
        AsyncHttpResponse[CustomEventVersionDraft]
            The next-version draft and its classification
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/version_draft",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomEventVersionDraft,
                    parse_obj_as(
                        type_=CustomEventVersionDraft,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[CustomEventVersionDraft]:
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
        AsyncHttpResponse[CustomEventVersionDraft]
            The stored draft and its classification
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name_)}/version_draft",
            method="PUT",
            json={
                "event_name": event_name,
                "event_title": event_title,
                "event_description": event_description,
                "event_tags": event_tags,
                "schema_fields": convert_and_respect_annotation_metadata(
                    object_=schema_fields, annotation=typing.Dict[str, CustomSchemaField], direction="write"
                ),
                "entity_graph": convert_and_respect_annotation_metadata(
                    object_=entity_graph, annotation=GraphDefinition, direction="write"
                ),
                "entity_operation": convert_and_respect_annotation_metadata(
                    object_=entity_operation, annotation=EntityOperationTrigger, direction="write"
                ),
                "automation_trigger": automation_trigger,
                "api_trigger": api_trigger,
                "automation_trigger_only": automation_trigger_only,
                "automation_trigger_seed_node": automation_trigger_seed_node,
                "mapping": convert_and_respect_annotation_metadata(
                    object_=mapping, annotation=EventMapping, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=CustomEventLineage, direction="write"
                ),
                "example": example,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomEventVersionDraft,
                    parse_obj_as(
                        type_=CustomEventVersionDraft,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_custom_event_version_draft(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Discard the next-version draft. The published version is untouched.

        Parameters
        ----------
        event_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/version_draft",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def publish_custom_event_version(
        self,
        event_name: str,
        *,
        change_summary: typing.Optional[str] = OMIT,
        change_notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventConfig]:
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
        AsyncHttpResponse[EventConfig]
            The newly live event configuration
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/version_draft:publish",
            method="POST",
            json={
                "change_summary": change_summary,
                "change_notes": change_notes,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventConfig,
                    parse_obj_as(
                        type_=EventConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_event_json_schema(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventJsonSchema]:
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
        AsyncHttpResponse[EventJsonSchema]
            Event JSON Schema object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/json_schema",
            method="GET",
            headers={
                "Epilot-Event-Version": str(epilot_event_version) if epilot_event_version is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventJsonSchema,
                    parse_obj_as(
                        type_=EventJsonSchema,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_event_example(
        self,
        event_name: str,
        *,
        epilot_event_version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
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
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
            Sample event payload object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/example",
            method="GET",
            headers={
                "Epilot-Event-Version": str(epilot_event_version) if epilot_event_version is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def list_event_versions(
        self, event_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EventVersionRegistrySummary]:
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
        AsyncHttpResponse[EventVersionRegistrySummary]
            Registry summary for the event.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}/versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventVersionRegistrySummary,
                    parse_obj_as(
                        type_=EventVersionRegistrySummary,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def search_event_history(
        self,
        event_name: str,
        *,
        limit: typing.Optional[int] = OMIT,
        cursor: typing.Optional[SearchOptionsCursor] = OMIT,
        timestamp: typing.Optional[SearchOptionsTimestamp] = OMIT,
        event_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchEventHistoryResponse]:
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
        AsyncHttpResponse[SearchEventHistoryResponse]
            List of events in the event history
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:history",
            method="POST",
            json={
                "limit": limit,
                "cursor": convert_and_respect_annotation_metadata(
                    object_=cursor, annotation=SearchOptionsCursor, direction="write"
                ),
                "timestamp": convert_and_respect_annotation_metadata(
                    object_=timestamp, annotation=SearchOptionsTimestamp, direction="write"
                ),
                "event_id": event_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchEventHistoryResponse,
                    parse_obj_as(
                        type_=SearchEventHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[SearchEventHistoryV2Response]:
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
        AsyncHttpResponse[SearchEventHistoryV2Response]
            List of event summaries in the event history
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/events/{encode_path_param(event_name)}:history",
            method="POST",
            json={
                "fields": fields,
                "limit": limit,
                "cursor": convert_and_respect_annotation_metadata(
                    object_=cursor, annotation=SearchOptionsCursor, direction="write"
                ),
                "timestamp": convert_and_respect_annotation_metadata(
                    object_=timestamp, annotation=SearchOptionsTimestamp, direction="write"
                ),
                "event_id": event_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchEventHistoryV2Response,
                    parse_obj_as(
                        type_=SearchEventHistoryV2Response,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_historical_event(
        self, event_name: str, event_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Event]:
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
        AsyncHttpResponse[Event]
            The fully hydrated historical event
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/events/{encode_path_param(event_name)}/history/{encode_path_param(event_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[TriggerEventResponse]:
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
        AsyncHttpResponse[TriggerEventResponse]
            Event published successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/events/{encode_path_param(event_name)}:trigger",
            method="POST",
            json={
                "seed": convert_and_respect_annotation_metadata(
                    object_=seed, annotation=TriggerEventPayloadSeed, direction="write"
                ),
                "fields": fields,
                "skip_hydration": skip_hydration,
                "_trigger_source_type": trigger_source_type,
                "_trigger_source": trigger_source,
                "_automation_chain": automation_chain,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TriggerEventResponse,
                    parse_obj_as(
                        type_=TriggerEventResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 425:
                raise TooEarlyError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
