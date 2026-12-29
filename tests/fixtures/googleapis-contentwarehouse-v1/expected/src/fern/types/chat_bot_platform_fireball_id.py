

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_internal_communications_instantmessaging_v1id import GoogleInternalCommunicationsInstantmessagingV1Id


class ChatBotPlatformFireballId(UniversalBaseModel):
    id: typing.Optional[GoogleInternalCommunicationsInstantmessagingV1Id] = pydantic.Field(default=None)
    """
    When used as a user ID, it's the phone number of the sender. When used as a session ID: For group conversation, it is the group ID. For 1 to 1, it is the receiver or sender phone number. For 1 to bot, it is the receiver phone number or empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
