

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseAudioTranscriptDeltaType(enum.StrEnum):
    """
    The event type, must be `response.audio_transcript.delta`.
    """

    RESPONSE_AUDIO_TRANSCRIPT_DELTA = "response.audio_transcript.delta"

    def visit(self, response_audio_transcript_delta: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseAudioTranscriptDeltaType.RESPONSE_AUDIO_TRANSCRIPT_DELTA:
            return response_audio_transcript_delta()
