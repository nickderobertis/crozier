

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionInputAudioFormat(enum.StrEnum):
    """
    The format of input audio. Options are `pcm16`, `g711_ulaw`, or `g711_alaw`.
    For `pcm16`, input audio must be 16-bit PCM at a 24kHz sample rate,
    single channel (mono), and little-endian byte order.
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
        if self is RealtimeSessionInputAudioFormat.PCM16:
            return pcm16()
        if self is RealtimeSessionInputAudioFormat.G711ULAW:
            return g711ulaw()
        if self is RealtimeSessionInputAudioFormat.G711ALAW:
            return g711alaw()
