

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_conversation_created_conversation import RealtimeServerEventConversationCreatedConversation
from .realtime_server_event_conversation_created_type import RealtimeServerEventConversationCreatedType


class RealtimeServerEventConversationCreated(UniversalBaseModel):
    """
    Returned when a conversation is created. Emitted right after session creation.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventConversationCreatedType = pydantic.Field()
    """
    The event type, must be `conversation.created`.
    """

    conversation: RealtimeServerEventConversationCreatedConversation = pydantic.Field()
    """
    The conversation resource.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
