

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_event_lineage import CustomEventLineage
from .event_config_base_entity_graph import EventConfigBaseEntityGraph
from .event_config_base_entity_operation import EventConfigBaseEntityOperation
from .event_config_base_event_origin import EventConfigBaseEventOrigin
from .event_config_base_event_status import EventConfigBaseEventStatus
from .event_mapping import EventMapping
from .schema_field import SchemaField
from .success_criterion import SuccessCriterion


class EventConfigBase(UniversalBaseModel):
    """
    Base properties shared between EventConfig and UpdateEventPayload
    """

    event_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique human readable name of the event
    """

    event_title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-friendly title for the event
    """

    event_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of when the event is triggered
    """

    event_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Event payload version (MAJOR.MINOR)
    """

    event_status: typing.Optional[EventConfigBaseEventStatus] = pydantic.Field(default=None)
    """
    Status of the event
    """

    event_tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tags associated with the event for categorization and filtering
    
    The "builtin" tag indicates events that are built into the epilot system.
    """

    schema_fields: typing.Optional[typing.Dict[str, SchemaField]] = pydantic.Field(default=None)
    """
    Fields that define the event schema
    """

    entity_graph: typing.Optional[EventConfigBaseEntityGraph] = pydantic.Field(default=None)
    """
    Optional entity graph definition for resolving related entities
    """

    entity_operation: typing.Optional[EventConfigBaseEntityOperation] = pydantic.Field(default=None)
    """
    Optional configuration for triggering this event based on entity operations
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this event is enabled for the organization.
    When disabled, the event will not be triggered by any means
    (automatic, API, or automation).
    Defaults to true if not specified.
    """

    auto_trigger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the event should be triggered automatically by built-in logic
    (e.g., portal submissions, entity mutations, EventBridge rules).
    When false, the event can still be triggered manually via API or automations.
    Only meaningful for builtin events that have automatic trigger sources.
    Defaults to true if not specified.
    """

    automation_trigger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this event can be explicitly triggered by automations.
    When true, the event will appear in the automation builder as a
    "Trigger Event" action option.
    Defaults to false if not specified.
    """

    api_trigger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allows explicit API-source triggering, not HTTP transport. Automation also uses HTTP. Automation-only events always disable this source.
    """

    automation_trigger_only: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether explicit triggering is restricted to Automation. When true, callers must pass
    `_trigger_source_type: automation` and a stable `_trigger_source`. The trigger uses
    strict entity readiness validation and the durable Automation outbox.
    Requires `automation_trigger: true` and cannot be combined with `entity_operation`.
    """

    automation_trigger_seed_node: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required entity-graph seed node for an Automation-only trigger. When configured, an
    explicit trigger using any other node is rejected before hydration.
    """

    event_origin: typing.Optional[EventConfigBaseEventOrigin] = pydantic.Field(default=None)
    """
    Definition ownership. Built-ins always win a name collision.
    """

    mapping: typing.Optional[EventMapping] = None
    lineage: typing.Optional[CustomEventLineage] = None
    success_criteria: typing.Optional[typing.List[SuccessCriterion]] = pydantic.Field(default=None)
    """
    Org-defined success criteria for this event: the entity attributes that an
    organization considers must be captured for an event change request to be
    treated as complete (e.g. for telephony / self-service flows).
    
    Advisory metadata — event-catalog does NOT require an org to define any and
    does NOT enforce them when an event is triggered or published. The org may
    define none (empty array or omitted). When provided, each entry is validated
    for well-formedness on write (see SuccessCriterion).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
