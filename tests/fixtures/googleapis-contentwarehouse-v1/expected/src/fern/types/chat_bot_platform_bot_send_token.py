

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChatBotPlatformBotSendToken(UniversalBaseModel):
    """
    Token to be exposed and stored by the bot
    """

    expiry_time_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiryTimeMicros"),
        pydantic.Field(alias="expiryTimeMicros", description="Time since epoch (micros) that this will expire"),
    ] = None
    """
    Time since epoch (micros) that this will expire
    """

    send_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sendToken"),
        pydantic.Field(alias="sendToken", description="Encrypted InternalSendToken"),
    ] = None
    """
    Encrypted InternalSendToken
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
