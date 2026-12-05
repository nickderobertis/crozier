

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeServerEventInputAudioBufferSpeechStoppedType(enum.StrEnum):
    """
    The event type, must be `input_audio_buffer.speech_stopped`.
    """

    INPUT_AUDIO_BUFFER_SPEECH_STOPPED = "input_audio_buffer.speech_stopped"

    def visit(self, input_audio_buffer_speech_stopped: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeServerEventInputAudioBufferSpeechStoppedType.INPUT_AUDIO_BUFFER_SPEECH_STOPPED:
            return input_audio_buffer_speech_stopped()
