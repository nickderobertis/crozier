

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_conversation_item_truncated_type import RealtimeServerEventConversationItemTruncatedType


class RealtimeServerEventConversationItemTruncated(UniversalBaseModel):
    """
    Returned when an earlier assistant audio message item is truncated by the
    client with a `conversation.item.truncate` event. This event is used to
    synchronize the server's understanding of the audio with the client's playback.

    This action will truncate the audio and remove the server-side text transcript
    to ensure there is no text in the context that hasn't been heard by the user.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventConversationItemTruncatedType = pydantic.Field()
    """
    The event type, must be `conversation.item.truncated`.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the assistant message item that was truncated.
    """

    content_index: int = pydantic.Field()
    """
    The index of the content part that was truncated.
    """

    audio_end_ms: int = pydantic.Field()
    """
    The duration up to which the audio was truncated, in milliseconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
