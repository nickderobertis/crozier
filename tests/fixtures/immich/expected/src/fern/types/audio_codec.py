

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AudioCodec(enum.StrEnum):
    """
    Target audio codec
    """

    MP3 = "mp3"
    AAC = "aac"
    OPUS = "opus"
    PCM_S16LE = "pcm_s16le"

    def visit(
        self,
        mp3: typing.Callable[[], T_Result],
        aac: typing.Callable[[], T_Result],
        opus: typing.Callable[[], T_Result],
        pcm_s16le: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AudioCodec.MP3:
            return mp3()
        if self is AudioCodec.AAC:
            return aac()
        if self is AudioCodec.OPUS:
            return opus()
        if self is AudioCodec.PCM_S16LE:
            return pcm_s16le()
