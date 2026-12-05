

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventInputAudioBufferClearType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.clear`.
    """

    INPUT_AUDIO_BUFFER_CLEAR = "input_audio_buffer.clear"

    def visit(self, input_audio_buffer_clear: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventInputAudioBufferClearType.INPUT_AUDIO_BUFFER_CLEAR:
            return input_audio_buffer_clear()
