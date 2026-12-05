

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetarSkyCoverage(enum.StrEnum):
    OVC = "OVC"
    BKN = "BKN"
    SCT = "SCT"
    FEW = "FEW"
    SKC = "SKC"
    CLR = "CLR"
    VV = "VV"

    def visit(
        self,
        ovc: typing.Callable[[], T_Result],
        bkn: typing.Callable[[], T_Result],
        sct: typing.Callable[[], T_Result],
        few: typing.Callable[[], T_Result],
        skc: typing.Callable[[], T_Result],
        clr: typing.Callable[[], T_Result],
        vv: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetarSkyCoverage.OVC:
            return ovc()
        if self is MetarSkyCoverage.BKN:
            return bkn()
        if self is MetarSkyCoverage.SCT:
            return sct()
        if self is MetarSkyCoverage.FEW:
            return few()
        if self is MetarSkyCoverage.SKC:
            return skc()
        if self is MetarSkyCoverage.CLR:
            return clr()
        if self is MetarSkyCoverage.VV:
            return vv()
