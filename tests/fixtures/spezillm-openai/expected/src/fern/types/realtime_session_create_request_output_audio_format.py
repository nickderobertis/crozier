

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionCreateRequestOutputAudioFormat(enum.StrEnum):
    """
    The format of output audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
    For `pcm16`, output audio is sampled at a rate of 24kHz.
    """

    PCM16 = "pcm16"
    G711ULAW = "g711_ulaw"
    G711ALAW = "g711_alaw"

    def visit(
        self,
        pcm16: typing.Callable[[], T_Result],
        g711ulaw: typing.Callable[[], T_Result],
        g711alaw: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeSessionCreateRequestOutputAudioFormat.PCM16:
            return pcm16()
        if self is RealtimeSessionCreateRequestOutputAudioFormat.G711ULAW:
            return g711ulaw()
        if self is RealtimeSessionCreateRequestOutputAudioFormat.G711ALAW:
            return g711alaw()
