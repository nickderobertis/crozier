

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_system_notification_restrictions_notification_capabilities import (
    AssistantApiSystemNotificationRestrictionsNotificationCapabilities,
)
from .assistant_api_system_notification_restrictions_notification_category_state import (
    AssistantApiSystemNotificationRestrictionsNotificationCategoryState,
)
from .assistant_api_system_notification_restrictions_notification_channel_state import (
    AssistantApiSystemNotificationRestrictionsNotificationChannelState,
)


class AssistantApiSystemNotificationRestrictions(UniversalBaseModel):
    """
    Restrictions related to system-level notifications.
    """

    category_state: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSystemNotificationRestrictionsNotificationCategoryState]],
        FieldMetadata(alias="categoryState"),
        pydantic.Field(alias="categoryState"),
    ] = None
    channel_state: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSystemNotificationRestrictionsNotificationChannelState]],
        FieldMetadata(alias="channelState"),
        pydantic.Field(alias="channelState"),
    ] = None
    notification_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiSystemNotificationRestrictionsNotificationCapabilities],
        FieldMetadata(alias="notificationCapabilities"),
        pydantic.Field(
            alias="notificationCapabilities",
            description="Specifies whether the surface is able to display notifications.",
        ),
    ] = None
    """
    Specifies whether the surface is able to display notifications.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
