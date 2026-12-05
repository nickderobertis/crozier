

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LandRegionCode(enum.StrEnum):
    """
    Land region code. These correspond to the six NWS regional headquarters:
    * AR: Alaska Region
    * CR: Central Region
    * ER: Eastern Region
    * PR: Pacific Region
    * SR: Southern Region
    * WR: Western Region
    """

    AR = "AR"
    CR = "CR"
    ER = "ER"
    PR = "PR"
    SR = "SR"
    WR = "WR"

    def visit(
        self,
        ar: typing.Callable[[], T_Result],
        cr: typing.Callable[[], T_Result],
        er: typing.Callable[[], T_Result],
        pr: typing.Callable[[], T_Result],
        sr: typing.Callable[[], T_Result],
        wr: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LandRegionCode.AR:
            return ar()
        if self is LandRegionCode.CR:
            return cr()
        if self is LandRegionCode.ER:
            return er()
        if self is LandRegionCode.PR:
            return pr()
        if self is LandRegionCode.SR:
            return sr()
        if self is LandRegionCode.WR:
            return wr()
