

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RRuleBydayItem(enum.StrEnum):
    MO = "MO"
    TU = "TU"
    WE = "WE"
    TH = "TH"
    FR = "FR"
    SA = "SA"
    SU = "SU"

    def visit(
        self,
        mo: typing.Callable[[], T_Result],
        tu: typing.Callable[[], T_Result],
        we: typing.Callable[[], T_Result],
        th: typing.Callable[[], T_Result],
        fr: typing.Callable[[], T_Result],
        sa: typing.Callable[[], T_Result],
        su: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RRuleBydayItem.MO:
            return mo()
        if self is RRuleBydayItem.TU:
            return tu()
        if self is RRuleBydayItem.WE:
            return we()
        if self is RRuleBydayItem.TH:
            return th()
        if self is RRuleBydayItem.FR:
            return fr()
        if self is RRuleBydayItem.SA:
            return sa()
        if self is RRuleBydayItem.SU:
            return su()
