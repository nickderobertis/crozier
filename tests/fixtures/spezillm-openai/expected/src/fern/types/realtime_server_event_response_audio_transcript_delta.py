

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .realtime_server_event_response_audio_transcript_delta_type import (
    RealtimeServerEventResponseAudioTranscriptDeltaType,
)


class RealtimeServerEventResponseAudioTranscriptDelta(UniversalBaseModel):
    """
    Returned when the model-generated transcription of audio output is updated.
    """

    event_id: str = pydantic.Field()
    """
    The unique ID of the server event.
    """

    type: RealtimeServerEventResponseAudioTranscriptDeltaType = pydantic.Field()
    """
    The event type, must be `response.audio_transcript.delta`.
    """

    response_id: str = pydantic.Field()
    """
    The ID of the response.
    """

    item_id: str = pydantic.Field()
    """
    The ID of the item.
    """

    output_index: int = pydantic.Field()
    """
    The index of the output item in the response.
    """

    content_index: int = pydantic.Field()
    """
    The index of the content part in the item's content array.
    """

    delta: str = pydantic.Field()
    """
    The transcript delta.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
