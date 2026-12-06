

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_conversation_item_input_audio_transcription_completed_type import (
    RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType,
)


class RealtimeServerEventConversationItemInputAudioTranscriptionCompleted(UniversalBaseModel):
    """
    This event is the output of audio transcription for user audio written to the
    user audio buffer. Transcription begins when the input audio buffer is
    committed by the client or server (in `server_vad` mode). Transcription runs
    asynchronously with Response creation, so this event may come before or after
    the Response events.

    Realtime API models accept audio natively, and thus input transcription is a
    separate process run on a separate ASR (Automatic Speech Recognition) model,
    currently always `whisper-1`. Thus the transcript may diverge somewhat from
    the model's interpretation, and should be treated as a rough guide.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventConversationItemInputAudioTranscriptionCompletedType = pydantic.Field()
    """
    The event type, must be
    `conversation.item.input_audio_transcription.completed`.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the user message item containing the audio.
    """

    content_index: int = pydantic.Field()
    """
    The index of the content part containing the audio.
    """

    transcript: str = pydantic.Field()
    """
    The transcribed text.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
