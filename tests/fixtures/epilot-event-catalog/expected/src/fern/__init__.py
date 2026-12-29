



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AttachmentField,
        CommonEventMetadata,
        ContextEntity,
        CreateCustomEventPayload,
        CustomEventLineage,
        CustomEventVersionDraft,
        CustomEventVersionDraftChangeClass,
        CustomSchemaField,
        EntityOperationTrigger,
        EntityOperationTriggerOperationItem,
        Event,
        EventAttachment,
        EventAttachmentS3Ref,
        EventConfig,
        EventConfigBase,
        EventConfigBaseEntityGraph,
        EventConfigBaseEntityOperation,
        EventConfigBaseEntityOperationOperationItem,
        EventConfigBaseEventOrigin,
        EventConfigBaseEventStatus,
        EventJsonSchema,
        EventMapping,
        EventMappingMode,
        EventSummary,
        EventVersionRegistrySummary,
        FieldChange,
        FieldChangeOp,
        FieldsParam,
        GraphDefinition,
        GraphEdge,
        GraphNode,
        GraphNodeCardinality,
        InlineDowngradeStep,
        PreviewEventResponse,
        PrimitiveField,
        PurposeFilterSnapshot,
        SchemaField,
        SearchOptions,
        SearchOptionsCursor,
        SearchOptionsTimestamp,
        SuccessCriterion,
        TriggerEventPayload,
        TriggerEventPayloadSeed,
        TriggerEventResponse,
        ValidationIssue,
        VersionMeta,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ForbiddenError,
        NotFoundError,
        ServiceUnavailableError,
        TooEarlyError,
        UnprocessableEntityError,
    )
    from . import event_catalog
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .event_catalog import (
        ListEventsResponse,
        SearchEventHistoryResponse,
        SearchEventHistoryResponseNextCursor,
        SearchEventHistoryV2Response,
        SearchEventHistoryV2ResponseNextCursor,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "AttachmentField": ".types",
    "BadRequestError": ".errors",
    "CommonEventMetadata": ".types",
    "ConflictError": ".errors",
    "ContextEntity": ".types",
    "CreateCustomEventPayload": ".types",
    "CustomEventLineage": ".types",
    "CustomEventVersionDraft": ".types",
    "CustomEventVersionDraftChangeClass": ".types",
    "CustomSchemaField": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EntityOperationTrigger": ".types",
    "EntityOperationTriggerOperationItem": ".types",
    "Event": ".types",
    "EventAttachment": ".types",
    "EventAttachmentS3Ref": ".types",
    "EventConfig": ".types",
    "EventConfigBase": ".types",
    "EventConfigBaseEntityGraph": ".types",
    "EventConfigBaseEntityOperation": ".types",
    "EventConfigBaseEntityOperationOperationItem": ".types",
    "EventConfigBaseEventOrigin": ".types",
    "EventConfigBaseEventStatus": ".types",
    "EventJsonSchema": ".types",
    "EventMapping": ".types",
    "EventMappingMode": ".types",
    "EventSummary": ".types",
    "EventVersionRegistrySummary": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "FieldChange": ".types",
    "FieldChangeOp": ".types",
    "FieldsParam": ".types",
    "ForbiddenError": ".errors",
    "GraphDefinition": ".types",
    "GraphEdge": ".types",
    "GraphNode": ".types",
    "GraphNodeCardinality": ".types",
    "InlineDowngradeStep": ".types",
    "ListEventsResponse": ".event_catalog",
    "NotFoundError": ".errors",
    "PreviewEventResponse": ".types",
    "PrimitiveField": ".types",
    "PurposeFilterSnapshot": ".types",
    "SchemaField": ".types",
    "SearchEventHistoryResponse": ".event_catalog",
    "SearchEventHistoryResponseNextCursor": ".event_catalog",
    "SearchEventHistoryV2Response": ".event_catalog",
    "SearchEventHistoryV2ResponseNextCursor": ".event_catalog",
    "SearchOptions": ".types",
    "SearchOptionsCursor": ".types",
    "SearchOptionsTimestamp": ".types",
    "ServiceUnavailableError": ".errors",
    "SuccessCriterion": ".types",
    "TooEarlyError": ".errors",
    "TriggerEventPayload": ".types",
    "TriggerEventPayloadSeed": ".types",
    "TriggerEventResponse": ".types",
    "UnprocessableEntityError": ".errors",
    "ValidationIssue": ".types",
    "VersionMeta": ".types",
    "__version__": ".version",
    "event_catalog": ".event_catalog",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AsyncFernApi",
    "AttachmentField",
    "BadRequestError",
    "CommonEventMetadata",
    "ConflictError",
    "ContextEntity",
    "CreateCustomEventPayload",
    "CustomEventLineage",
    "CustomEventVersionDraft",
    "CustomEventVersionDraftChangeClass",
    "CustomSchemaField",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EntityOperationTrigger",
    "EntityOperationTriggerOperationItem",
    "Event",
    "EventAttachment",
    "EventAttachmentS3Ref",
    "EventConfig",
    "EventConfigBase",
    "EventConfigBaseEntityGraph",
    "EventConfigBaseEntityOperation",
    "EventConfigBaseEntityOperationOperationItem",
    "EventConfigBaseEventOrigin",
    "EventConfigBaseEventStatus",
    "EventJsonSchema",
    "EventMapping",
    "EventMappingMode",
    "EventSummary",
    "EventVersionRegistrySummary",
    "FernApi",
    "FernApiEnvironment",
    "FieldChange",
    "FieldChangeOp",
    "FieldsParam",
    "ForbiddenError",
    "GraphDefinition",
    "GraphEdge",
    "GraphNode",
    "GraphNodeCardinality",
    "InlineDowngradeStep",
    "ListEventsResponse",
    "NotFoundError",
    "PreviewEventResponse",
    "PrimitiveField",
    "PurposeFilterSnapshot",
    "SchemaField",
    "SearchEventHistoryResponse",
    "SearchEventHistoryResponseNextCursor",
    "SearchEventHistoryV2Response",
    "SearchEventHistoryV2ResponseNextCursor",
    "SearchOptions",
    "SearchOptionsCursor",
    "SearchOptionsTimestamp",
    "ServiceUnavailableError",
    "SuccessCriterion",
    "TooEarlyError",
    "TriggerEventPayload",
    "TriggerEventPayloadSeed",
    "TriggerEventResponse",
    "UnprocessableEntityError",
    "ValidationIssue",
    "VersionMeta",
    "__version__",
    "event_catalog",
]
