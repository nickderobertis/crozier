

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Audio2Format(enum.StrEnum):
    """
    Specifies the output audio format. Must be one of `wav`, `mp3`, `flac`,
    `opus`, or `pcm16`.
    """

    WAV = "wav"
    AAC = "aac"
    MP3 = "mp3"
    FLAC = "flac"
    OPUS = "opus"
    PCM16 = "pcm16"

    def visit(
        self,
        wav: typing.Callable[[], T_Result],
        aac: typing.Callable[[], T_Result],
        mp3: typing.Callable[[], T_Result],
        flac: typing.Callable[[], T_Result],
        opus: typing.Callable[[], T_Result],
        pcm16: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Audio2Format.WAV:
            return wav()
        if self is Audio2Format.AAC:
            return aac()
        if self is Audio2Format.MP3:
            return mp3()
        if self is Audio2Format.FLAC:
            return flac()
        if self is Audio2Format.OPUS:
            return opus()
        if self is Audio2Format.PCM16:
            return pcm16()
