

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventInputAudioBufferSpeechStartedType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.speech_started`.
    """

    INPUT_AUDIO_BUFFER_SPEECH_STARTED = "input_audio_buffer.speech_started"

    def visit(self, input_audio_buffer_speech_started: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventInputAudioBufferSpeechStartedType.INPUT_AUDIO_BUFFER_SPEECH_STARTED:
            return input_audio_buffer_speech_started()
