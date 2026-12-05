

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventInputAudioBufferClearedType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.cleared`.
    """

    INPUT_AUDIO_BUFFER_CLEARED = "input_audio_buffer.cleared"

    def visit(self, input_audio_buffer_cleared: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventInputAudioBufferClearedType.INPUT_AUDIO_BUFFER_CLEARED:
            return input_audio_buffer_cleared()
