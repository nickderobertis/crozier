

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_conversation_item import RealtimeConversationItem
from .realtime_server_event_conversation_item_created_type import RealtimeServerEventConversationItemCreatedType


class RealtimeServerEventConversationItemCreated(UniversalBaseModel):
    """
    Returned when a conversation item is created. There are several scenarios that
    produce this event:
      - The server is generating a Response, which if successful will produce
        either one or two Items, which will be of type `message`
        (role `assistant`) or type `function_call`.
      - The input audio buffer has been committed, either by the client or the
        server (in `server_vad` mode). The server will take the content of the
        input audio buffer and add it to a new user message Item.
      - The client has sent a `conversation.item.create` event to add a new Item
        to the Conversation.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventConversationItemCreatedType = pydantic.Field()
    """
    The event type, must be `conversation.item.created`.
    """

    previous_item_id: str = pydantic.Field()
    """
    The ID of the preceding item in the Conversation context, allows the 
    client to understand the order of the conversation.
    """

    item: RealtimeConversationItem

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
