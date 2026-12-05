

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_client_event_input_audio_buffer_clear_type import RealtimeClientEventInputAudioBufferClearType


class RealtimeClientEventInputAudioBufferClear(UniversalBaseModel):
    """
    Send this event to clear the audio bytes in the buffer. The server will
    respond with an `input_audio_buffer.cleared` event.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional client-generated ID used to identify this event.
    """

    type: RealtimeClientEventInputAudioBufferClearType = pydantic.Field()
    """
    The event type, must be `input_audio_buffer.clear`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
