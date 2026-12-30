

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_app_control_support_enabled import AssistantApiAppControlSupportEnabled


class AssistantApiAppControlSupport(UniversalBaseModel):
    enabled: typing.Optional[AssistantApiAppControlSupportEnabled] = None
    send_message_suppressed: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sendMessageSuppressed"),
        pydantic.Field(
            alias="sendMessageSuppressed",
            description="If true, disable send message AppControl/SD flow. This is needed to suppress the feature for specific device. If we decide to turn down this feature for all devices, then this field will become obsolete and should be removed. See context in b/275727627.",
        ),
    ] = None
    """
    If true, disable send message AppControl/SD flow. This is needed to suppress the feature for specific device. If we decide to turn down this feature for all devices, then this field will become obsolete and should be removed. See context in b/275727627.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
