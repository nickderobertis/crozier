

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_system_notification_restrictions_notification_channel_state_channel_type import (
    AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType,
)


class AssistantApiSystemNotificationRestrictionsNotificationChannelState(UniversalBaseModel):
    """
    Notification channels state.
    """

    channel_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiSystemNotificationRestrictionsNotificationChannelStateChannelType],
        FieldMetadata(alias="channelType"),
        pydantic.Field(alias="channelType", description="Notification channel type."),
    ] = None
    """
    Notification channel type.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the notifications on this channel are enabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
