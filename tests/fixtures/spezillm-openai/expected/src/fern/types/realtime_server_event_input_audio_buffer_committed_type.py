

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventInputAudioBufferCommittedType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.committed`.
    """

    INPUT_AUDIO_BUFFER_COMMITTED = "input_audio_buffer.committed"

    def visit(self, input_audio_buffer_committed: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventInputAudioBufferCommittedType.INPUT_AUDIO_BUFFER_COMMITTED:
            return input_audio_buffer_committed()
