

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_common_event_trigger import (
    AssistantVerticalsHomeautomationProtoCommonEventTrigger,
)
from .assistant_verticals_homeautomation_proto_common_voice_trigger import (
    AssistantVerticalsHomeautomationProtoCommonVoiceTrigger,
)


class AssistantVerticalsHomeautomationProtoCommonStructureBasedRoutineTrigger(UniversalBaseModel):
    """
    Next id: 3
    """

    event_trigger: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoCommonEventTrigger],
        FieldMetadata(alias="eventTrigger"),
        pydantic.Field(alias="eventTrigger"),
    ] = None
    voice_trigger: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoCommonVoiceTrigger],
        FieldMetadata(alias="voiceTrigger"),
        pydantic.Field(alias="voiceTrigger"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
