

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventResponseAudioDeltaType(enum.StrEnum):
    """
    The event type, must be `response.audio.delta`.
    """

    RESPONSE_AUDIO_DELTA = "response.audio.delta"

    def visit(self, response_audio_delta: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventResponseAudioDeltaType.RESPONSE_AUDIO_DELTA:
            return response_audio_delta()
