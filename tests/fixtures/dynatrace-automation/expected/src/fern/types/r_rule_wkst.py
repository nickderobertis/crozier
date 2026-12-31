

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RRuleWkst(enum.StrEnum):
    """
    The week start day.
    """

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
        if self is RRuleWkst.MO:
            return mo()
        if self is RRuleWkst.TU:
            return tu()
        if self is RRuleWkst.WE:
            return we()
        if self is RRuleWkst.TH:
            return th()
        if self is RRuleWkst.FR:
            return fr()
        if self is RRuleWkst.SA:
            return sa()
        if self is RRuleWkst.SU:
            return su()
