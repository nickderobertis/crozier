

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_event_lineage import CustomEventLineage
from .custom_schema_field import CustomSchemaField
from .entity_operation_trigger import EntityOperationTrigger
from .event_mapping import EventMapping
from .graph_definition import GraphDefinition


class CreateCustomEventPayload(UniversalBaseModel):
    """
    Complete immutable custom-event v1.0 definition projected from a required entity graph. Publication is a separate conditional action.
    """

    event_name: str
    event_title: str
    event_description: typing.Optional[str] = None
    event_tags: typing.Optional[typing.List[str]] = None
    schema_fields: typing.Dict[str, CustomSchemaField]
    entity_graph: GraphDefinition
    entity_operation: typing.Optional[EntityOperationTrigger] = None
    automation_trigger: typing.Optional[bool] = None
    api_trigger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allows API-source triggering independently of Automation (which also uses HTTP). Must be false for Automation-only events.
    """

    automation_trigger_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Restricts triggering to Automation with durable delivery and strict readiness. Requires automation_trigger true, api_trigger false, and no entity_operation.
    """

    automation_trigger_seed_node: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required cardinality-one graph seed for an Automation-only event. Inherited restrictions cannot be changed.
    """

    mapping: typing.Optional[EventMapping] = None
    lineage: typing.Optional[CustomEventLineage] = None
    example: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
