

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_input_audio_buffer_speech_stopped_type import (
    RealtimeServerEventInputAudioBufferSpeechStoppedType,
)


class RealtimeServerEventInputAudioBufferSpeechStopped(UniversalBaseModel):
    """
    Returned in `server_vad` mode when the server detects the end of speech in
    the audio buffer. The server will also send an `conversation.item.created`
    event with the user message item that is created from the audio buffer.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventInputAudioBufferSpeechStoppedType = pydantic.Field()
    """
    The event type, must be `input_audio_buffer.speech_stopped`.
    """

    audio_end_ms: int = pydantic.Field()
    """
    Milliseconds since the session started when speech stopped. This will 
    correspond to the end of audio sent to the model, and thus includes the 
    `min_silence_duration_ms` configured in the Session.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the user message item that will be created.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
