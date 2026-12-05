

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_conversation_item_input_audio_transcription_failed_error import (
    RealtimeServerEventConversationItemInputAudioTranscriptionFailedError,
)
from .realtime_server_event_conversation_item_input_audio_transcription_failed_type import (
    RealtimeServerEventConversationItemInputAudioTranscriptionFailedType,
)


class RealtimeServerEventConversationItemInputAudioTranscriptionFailed(UniversalBaseModel):
    """
    Returned when input audio transcription is configured, and a transcription
    request for a user message failed. These events are separate from other
    `error` events so that the client can identify the related Item.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventConversationItemInputAudioTranscriptionFailedType = pydantic.Field()
    """
    The event type, must be
    `conversation.item.input_audio_transcription.failed`.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the user message item.
    """

    content_index: int = pydantic.Field()
    """
    The index of the content part containing the audio.
    """

    error: RealtimeServerEventConversationItemInputAudioTranscriptionFailedError = pydantic.Field()
    """
    Details of the transcription error.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
