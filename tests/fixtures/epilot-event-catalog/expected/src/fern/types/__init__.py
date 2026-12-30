



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .attachment_field import AttachmentField
    from .common_event_metadata import CommonEventMetadata
    from .context_entity import ContextEntity
    from .create_custom_event_payload import CreateCustomEventPayload
    from .custom_event_lineage import CustomEventLineage
    from .custom_event_version_draft import CustomEventVersionDraft
    from .custom_event_version_draft_change_class import CustomEventVersionDraftChangeClass
    from .custom_schema_field import CustomSchemaField
    from .entity_operation_trigger import EntityOperationTrigger
    from .entity_operation_trigger_operation_item import EntityOperationTriggerOperationItem
    from .event import Event
    from .event_attachment import EventAttachment
    from .event_attachment_s3ref import EventAttachmentS3Ref
    from .event_config import EventConfig
    from .event_config_base import EventConfigBase
    from .event_config_base_entity_graph import EventConfigBaseEntityGraph
    from .event_config_base_entity_operation import EventConfigBaseEntityOperation
    from .event_config_base_entity_operation_operation_item import EventConfigBaseEntityOperationOperationItem
    from .event_config_base_event_origin import EventConfigBaseEventOrigin
    from .event_config_base_event_status import EventConfigBaseEventStatus
    from .event_json_schema import EventJsonSchema
    from .event_mapping import EventMapping
    from .event_mapping_mode import EventMappingMode
    from .event_summary import EventSummary
    from .event_version_registry_summary import EventVersionRegistrySummary
    from .field_change import FieldChange
    from .field_change_op import FieldChangeOp
    from .fields_param import FieldsParam
    from .graph_definition import GraphDefinition
    from .graph_edge import GraphEdge
    from .graph_node import GraphNode
    from .graph_node_cardinality import GraphNodeCardinality
    from .inline_downgrade_step import InlineDowngradeStep
    from .preview_event_response import PreviewEventResponse
    from .primitive_field import PrimitiveField
    from .purpose_filter_snapshot import PurposeFilterSnapshot
    from .schema_field import SchemaField
    from .search_options import SearchOptions
    from .search_options_cursor import SearchOptionsCursor
    from .search_options_timestamp import SearchOptionsTimestamp
    from .success_criterion import SuccessCriterion
    from .trigger_event_payload import TriggerEventPayload
    from .trigger_event_payload_seed import TriggerEventPayloadSeed
    from .trigger_event_response import TriggerEventResponse
    from .validation_issue import ValidationIssue
    from .version_meta import VersionMeta
_dynamic_imports: typing.Dict[str, str] = {
    "AttachmentField": ".attachment_field",
    "CommonEventMetadata": ".common_event_metadata",
    "ContextEntity": ".context_entity",
    "CreateCustomEventPayload": ".create_custom_event_payload",
    "CustomEventLineage": ".custom_event_lineage",
    "CustomEventVersionDraft": ".custom_event_version_draft",
    "CustomEventVersionDraftChangeClass": ".custom_event_version_draft_change_class",
    "CustomSchemaField": ".custom_schema_field",
    "EntityOperationTrigger": ".entity_operation_trigger",
    "EntityOperationTriggerOperationItem": ".entity_operation_trigger_operation_item",
    "Event": ".event",
    "EventAttachment": ".event_attachment",
    "EventAttachmentS3Ref": ".event_attachment_s3ref",
    "EventConfig": ".event_config",
    "EventConfigBase": ".event_config_base",
    "EventConfigBaseEntityGraph": ".event_config_base_entity_graph",
    "EventConfigBaseEntityOperation": ".event_config_base_entity_operation",
    "EventConfigBaseEntityOperationOperationItem": ".event_config_base_entity_operation_operation_item",
    "EventConfigBaseEventOrigin": ".event_config_base_event_origin",
    "EventConfigBaseEventStatus": ".event_config_base_event_status",
    "EventJsonSchema": ".event_json_schema",
    "EventMapping": ".event_mapping",
    "EventMappingMode": ".event_mapping_mode",
    "EventSummary": ".event_summary",
    "EventVersionRegistrySummary": ".event_version_registry_summary",
    "FieldChange": ".field_change",
    "FieldChangeOp": ".field_change_op",
    "FieldsParam": ".fields_param",
    "GraphDefinition": ".graph_definition",
    "GraphEdge": ".graph_edge",
    "GraphNode": ".graph_node",
    "GraphNodeCardinality": ".graph_node_cardinality",
    "InlineDowngradeStep": ".inline_downgrade_step",
    "PreviewEventResponse": ".preview_event_response",
    "PrimitiveField": ".primitive_field",
    "PurposeFilterSnapshot": ".purpose_filter_snapshot",
    "SchemaField": ".schema_field",
    "SearchOptions": ".search_options",
    "SearchOptionsCursor": ".search_options_cursor",
    "SearchOptionsTimestamp": ".search_options_timestamp",
    "SuccessCriterion": ".success_criterion",
    "TriggerEventPayload": ".trigger_event_payload",
    "TriggerEventPayloadSeed": ".trigger_event_payload_seed",
    "TriggerEventResponse": ".trigger_event_response",
    "ValidationIssue": ".validation_issue",
    "VersionMeta": ".version_meta",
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
    "AttachmentField",
    "CommonEventMetadata",
    "ContextEntity",
    "CreateCustomEventPayload",
    "CustomEventLineage",
    "CustomEventVersionDraft",
    "CustomEventVersionDraftChangeClass",
    "CustomSchemaField",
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
    "FieldChange",
    "FieldChangeOp",
    "FieldsParam",
    "GraphDefinition",
    "GraphEdge",
    "GraphNode",
    "GraphNodeCardinality",
    "InlineDowngradeStep",
    "PreviewEventResponse",
    "PrimitiveField",
    "PurposeFilterSnapshot",
    "SchemaField",
    "SearchOptions",
    "SearchOptionsCursor",
    "SearchOptionsTimestamp",
    "SuccessCriterion",
    "TriggerEventPayload",
    "TriggerEventPayloadSeed",
    "TriggerEventResponse",
    "ValidationIssue",
    "VersionMeta",
]
