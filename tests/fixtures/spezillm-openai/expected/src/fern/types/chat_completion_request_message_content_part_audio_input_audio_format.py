

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionRequestMessageContentPartAudioInputAudioFormat(enum.StrEnum):
    """
    The format of the encoded audio data. Currently supports "wav" and "mp3".
    """

    WAV = "wav"
    MP3 = "mp3"

    def visit(self, wav: typing.Callable[[], T_Result], mp3: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatCompletionRequestMessageContentPartAudioInputAudioFormat.WAV:
            return wav()
        if self is ChatCompletionRequestMessageContentPartAudioInputAudioFormat.MP3:
            return mp3()
