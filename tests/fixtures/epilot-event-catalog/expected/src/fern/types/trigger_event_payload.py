

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trigger_event_payload_seed import TriggerEventPayloadSeed


class TriggerEventPayload(UniversalBaseModel):
    """
    Payload for explicitly triggering an event via API
    """

    seed: typing.Optional[TriggerEventPayloadSeed] = pydantic.Field(default=None)
    """
    Entity seed for graph hydration. Required for events that have an entity_graph defined.
    Specifies which entity to start graph traversal from.
    """

    fields: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Input field values for built-in events. Keys must match the event's
    schema_fields definitions. Values are validated against each
    field's JSON Schema. Ignored for custom events, whose fields are
    always projected from the entity graph.
    """

    skip_hydration: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional list of node IDs to skip during entity graph hydration.
    These nodes will be null/undefined in the event payload.
    """

    trigger_source_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_trigger_source_type"),
        pydantic.Field(
            alias="_trigger_source_type",
            description='The type of system that triggered the event.\nExamples: api, automation, operation, portal_user\nDefaults to "api" if not specified.',
        ),
    ] = None
    """
    The type of system that triggered the event.
    Examples: api, automation, operation, portal_user
    Defaults to "api" if not specified.
    """

    trigger_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="_trigger_source"),
        pydantic.Field(
            alias="_trigger_source",
            description="Identifier of the specific trigger source.\nExamples: user ID, automation execution ID, activity ID, portal user email\nDefaults to the calling user ID if not specified.\nRequired for events marked `automation_trigger_only` and must remain stable across\naction retries.",
        ),
    ] = None
    """
    Identifier of the specific trigger source.
    Examples: user ID, automation execution ID, activity ID, portal user email
    Defaults to the calling user ID if not specified.
    Required for events marked `automation_trigger_only` and must remain stable across
    action retries.
    """

    automation_chain: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="_automation_chain"),
        pydantic.Field(
            alias="_automation_chain",
            description="Ordered automation flow ids that caused this trigger (at most 100); propagated verbatim onto the published event for automation loop prevention.",
        ),
    ] = None
    """
    Ordered automation flow ids that caused this trigger (at most 100); propagated verbatim onto the published event for automation loop prevention.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
