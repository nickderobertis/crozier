

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseAudioDoneType(enum.StrEnum):
    """
    The event type, must be `response.audio.done`.
    """

    RESPONSE_AUDIO_DONE = "response.audio.done"

    def visit(self, response_audio_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseAudioDoneType.RESPONSE_AUDIO_DONE:
            return response_audio_done()
