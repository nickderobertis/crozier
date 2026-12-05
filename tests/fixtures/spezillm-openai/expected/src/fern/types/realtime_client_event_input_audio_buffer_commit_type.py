

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeClientEventInputAudioBufferCommitType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.commit`.
    """

    INPUT_AUDIO_BUFFER_COMMIT = "input_audio_buffer.commit"

    def visit(self, input_audio_buffer_commit: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeClientEventInputAudioBufferCommitType.INPUT_AUDIO_BUFFER_COMMIT:
            return input_audio_buffer_commit()
