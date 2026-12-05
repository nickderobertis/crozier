

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateChatCompletionRequestAudioFormat(enum.StrEnum):
    """
    Specifies the output audio format. Must be one of `wav`, `mp3`, `flac`,
    `opus`, or `pcm16`.
    """

    WAV = "wav"
    MP3 = "mp3"
    FLAC = "flac"
    OPUS = "opus"
    PCM16 = "pcm16"

    def visit(
        self,
        wav: typing.Callable[[], T_Result],
        mp3: typing.Callable[[], T_Result],
        flac: typing.Callable[[], T_Result],
        opus: typing.Callable[[], T_Result],
        pcm16: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateChatCompletionRequestAudioFormat.WAV:
            return wav()
        if self is CreateChatCompletionRequestAudioFormat.MP3:
            return mp3()
        if self is CreateChatCompletionRequestAudioFormat.FLAC:
            return flac()
        if self is CreateChatCompletionRequestAudioFormat.OPUS:
            return opus()
        if self is CreateChatCompletionRequestAudioFormat.PCM16:
            return pcm16()
