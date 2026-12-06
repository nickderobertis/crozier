

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_conversation_item_deleted_type import RealtimeServerEventConversationItemDeletedType


class RealtimeServerEventConversationItemDeleted(UniversalBaseModel):
    """
    Returned when an item in the conversation is deleted by the client with a
    `conversation.item.delete` event. This event is used to synchronize the
    server's understanding of the conversation history with the client's view.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventConversationItemDeletedType = pydantic.Field()
    """
    The event type, must be `conversation.item.deleted`.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the item that was deleted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
