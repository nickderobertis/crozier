

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_input_audio_buffer_append_type import RealtimeClientEventInputAudioBufferAppendType


class RealtimeClientEventInputAudioBufferAppend(UniversalBaseModel):
    """
    Send this event to append audio bytes to the input audio buffer. The audio
    buffer is temporary storage you can write to and later commit. In Server VAD
    mode, the audio buffer is used to detect speech and the server will decide
    when to commit. When Server VAD is disabled, you must commit the audio buffer
    manually.

    The client may choose how much audio to place in each event up to a maximum
    of 15 MiB, for example streaming smaller chunks from the client may allow the
    VAD to be more responsive. Unlike made other client events, the server will
    not send a confirmation response to this event.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventInputAudioBufferAppendType = pydantic.Field()
    """
    The event type, must be `input_audio_buffer.append`.
    """

    audio: str = pydantic.Field()
    """
    Base64-encoded audio bytes. This must be in the format specified by the 
    `input_audio_format` field in the session configuration.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
