

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .chat_bot_platform_bot_send_token import ChatBotPlatformBotSendToken
from .chat_bot_platform_fireball_id import ChatBotPlatformFireballId


class AssistantApiSettingsNotificationProfileAlloNotificationProfile(UniversalBaseModel):
    bot_send_token: typing_extensions.Annotated[
        typing.Optional[ChatBotPlatformBotSendToken],
        FieldMetadata(alias="botSendToken"),
        pydantic.Field(alias="botSendToken", description="The send token of the conversation with the user."),
    ] = None
    """
    The send token of the conversation with the user.
    """

    id: typing.Optional[ChatBotPlatformFireballId] = pydantic.Field(default=None)
    """
    The fireball id of this user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
