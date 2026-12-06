

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventInputAudioBufferAppendType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.append`.
    """

    INPUT_AUDIO_BUFFER_APPEND = "input_audio_buffer.append"

    def visit(self, input_audio_buffer_append: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventInputAudioBufferAppendType.INPUT_AUDIO_BUFFER_APPEND:
            return input_audio_buffer_append()
