

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NwsRegionalHqId(enum.StrEnum):
    """
    Three-letter identifier for a NWS Regional HQ.
    """

    ARH = "ARH"
    CRH = "CRH"
    ERH = "ERH"
    PRH = "PRH"
    SRH = "SRH"
    WRH = "WRH"

    def visit(
        self,
        arh: typing.Callable[[], T_Result],
        crh: typing.Callable[[], T_Result],
        erh: typing.Callable[[], T_Result],
        prh: typing.Callable[[], T_Result],
        srh: typing.Callable[[], T_Result],
        wrh: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NwsRegionalHqId.ARH:
            return arh()
        if self is NwsRegionalHqId.CRH:
            return crh()
        if self is NwsRegionalHqId.ERH:
            return erh()
        if self is NwsRegionalHqId.PRH:
            return prh()
        if self is NwsRegionalHqId.SRH:
            return srh()
        if self is NwsRegionalHqId.WRH:
            return wrh()
