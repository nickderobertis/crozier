

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RealtimeServerEventConversationCreatedConversation(UniversalBaseModel):
    """
    The conversation resource.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique ID of the conversation.
    """

    object: typing.Optional[str] = pydantic.Field(default=None)
    """
    The object type, must be `realtime.conversation`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
