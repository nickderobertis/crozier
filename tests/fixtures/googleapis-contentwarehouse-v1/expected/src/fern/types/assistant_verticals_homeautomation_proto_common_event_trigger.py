

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_common_event_trigger_event_trigger_type import (
    AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType,
)


class AssistantVerticalsHomeautomationProtoCommonEventTrigger(UniversalBaseModel):
    """
    LINT.IfChange(proto_event_trigger) Next id: 5
    """

    enabled: typing.Optional[bool] = None
    event_trigger_payload: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="eventTriggerPayload"),
        pydantic.Field(
            alias="eventTriggerPayload", description="Detailed settings for the event trigger; unset if not applicable."
        ),
    ] = None
    """
    Detailed settings for the event trigger; unset if not applicable.
    """

    event_trigger_type: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType],
        FieldMetadata(alias="eventTriggerType"),
        pydantic.Field(
            alias="eventTriggerType",
            description="Different event type may have different settings. For example: * SCHEDULED will have event_trigger_payload of cs/symbol:assistant.verticals.voice_shortcut.proto.Schedule * LOCATION will have event_trigger_payload of cs/symbol:assistant.verticals.voice_shortcut.proto.LocationTriggerEvent",
        ),
    ] = None
    """
    Different event type may have different settings. For example: * SCHEDULED will have event_trigger_payload of cs/symbol:assistant.verticals.voice_shortcut.proto.Schedule * LOCATION will have event_trigger_payload of cs/symbol:assistant.verticals.voice_shortcut.proto.LocationTriggerEvent
    """

    trigger_source: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="triggerSource"),
        pydantic.Field(
            alias="triggerSource",
            description="Unique identifier for the EventTrigger, e.g. SCHEDULED_ROUTINES. See the enum values of cs/symbol:WorkflowTriggerInput.TriggerSource",
        ),
    ] = None
    """
    Unique identifier for the EventTrigger, e.g. SCHEDULED_ROUTINES. See the enum values of cs/symbol:WorkflowTriggerInput.TriggerSource
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
