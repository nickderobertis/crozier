

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_conversation_item_delete_type import RealtimeClientEventConversationItemDeleteType


class RealtimeClientEventConversationItemDelete(UniversalBaseModel):
    """
    Send this event when you want to remove any item from the conversation
    history. The server will respond with a `conversation.item.deleted` event,
    unless the item does not exist in the conversation history, in which case the
    server will respond with an error.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventConversationItemDeleteType = pydantic.Field()
    """
    The event type, must be `conversation.item.delete`.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the item to delete.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
