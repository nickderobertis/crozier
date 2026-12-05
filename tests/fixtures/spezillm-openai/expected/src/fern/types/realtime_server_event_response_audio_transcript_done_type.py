

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseAudioTranscriptDoneType(enum.StrEnum):
    """
    The event type, must be `response.audio_transcript.done`.
    """

    RESPONSE_AUDIO_TRANSCRIPT_DONE = "response.audio_transcript.done"

    def visit(self, response_audio_transcript_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseAudioTranscriptDoneType.RESPONSE_AUDIO_TRANSCRIPT_DONE:
            return response_audio_transcript_done()
