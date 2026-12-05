

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_conversation_item import RealtimeConversationItem
from .realtime_server_event_response_output_item_done_type import RealtimeServerEventResponseOutputItemDoneType


class RealtimeServerEventResponseOutputItemDone(UniversalBaseModel):
    """
    Returned when an Item is done streaming. Also emitted when a Response is
    interrupted, incomplete, or cancelled.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventResponseOutputItemDoneType = pydantic.Field()
    """
    The event type, must be `response.output_item.done`.
    """

    response_id: str = pydantic.Field()
    """
    The ID of the Response to which the item belongs.
    """

    output_index: int = pydantic.Field()
    """
    The index of the output item in the Response.
    """

    item: RealtimeConversationItem

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
