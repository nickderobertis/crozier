

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EarlyMediaLegRequestCodec(enum.StrEnum):
    """
    Explicit codec for the 183 Session Progress SDP. Must appear in the remote offer's offered_codecs list. Omit to use the server's default preference order.
    """

    PCMU = "PCMU"
    PCMA = "PCMA"
    G722 = "G722"
    OPUS = "opus"
    AMR_WB = "AMR-WB"
    AMR_NB = "AMR-NB"

    def visit(
        self,
        pcmu: typing.Callable[[], T_Result],
        pcma: typing.Callable[[], T_Result],
        g722: typing.Callable[[], T_Result],
        opus: typing.Callable[[], T_Result],
        amr_wb: typing.Callable[[], T_Result],
        amr_nb: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EarlyMediaLegRequestCodec.PCMU:
            return pcmu()
        if self is EarlyMediaLegRequestCodec.PCMA:
            return pcma()
        if self is EarlyMediaLegRequestCodec.G722:
            return g722()
        if self is EarlyMediaLegRequestCodec.OPUS:
            return opus()
        if self is EarlyMediaLegRequestCodec.AMR_WB:
            return amr_wb()
        if self is EarlyMediaLegRequestCodec.AMR_NB:
            return amr_nb()
