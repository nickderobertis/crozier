

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_conversation_item_truncate_type import RealtimeClientEventConversationItemTruncateType


class RealtimeClientEventConversationItemTruncate(UniversalBaseModel):
    """
    Send this event to truncate a previous assistant message’s audio. The server
    will produce audio faster than realtime, so this event is useful when the user
    interrupts to truncate audio that has already been sent to the client but not
    yet played. This will synchronize the server's understanding of the audio with
    the client's playback.

    Truncating audio will delete the server-side text transcript to ensure there
    is not text in the context that hasn't been heard by the user.

    If successful, the server will respond with a `conversation.item.truncated`
    event.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventConversationItemTruncateType = pydantic.Field()
    """
    The event type, must be `conversation.item.truncate`.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the assistant message item to truncate. Only assistant message 
    items can be truncated.
    """

    content_index: int = pydantic.Field()
    """
    The index of the content part to truncate. Set this to 0.
    """

    audio_end_ms: int = pydantic.Field()
    """
    Inclusive duration up to which audio is truncated, in milliseconds. If 
    the audio_end_ms is greater than the actual audio duration, the server 
    will respond with an error.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
