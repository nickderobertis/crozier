

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AchFailureReturnCode(enum.StrEnum):
    """
    NACHA return reason code (e.g., R01, R02, R03)
    """

    R01 = "R01"
    R02 = "R02"
    R03 = "R03"
    R04 = "R04"
    R05 = "R05"
    R06 = "R06"
    R07 = "R07"
    R08 = "R08"
    R09 = "R09"
    R10 = "R10"
    R16 = "R16"
    R20 = "R20"
    R29 = "R29"

    def visit(
        self,
        r01: typing.Callable[[], T_Result],
        r02: typing.Callable[[], T_Result],
        r03: typing.Callable[[], T_Result],
        r04: typing.Callable[[], T_Result],
        r05: typing.Callable[[], T_Result],
        r06: typing.Callable[[], T_Result],
        r07: typing.Callable[[], T_Result],
        r08: typing.Callable[[], T_Result],
        r09: typing.Callable[[], T_Result],
        r10: typing.Callable[[], T_Result],
        r16: typing.Callable[[], T_Result],
        r20: typing.Callable[[], T_Result],
        r29: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AchFailureReturnCode.R01:
            return r01()
        if self is AchFailureReturnCode.R02:
            return r02()
        if self is AchFailureReturnCode.R03:
            return r03()
        if self is AchFailureReturnCode.R04:
            return r04()
        if self is AchFailureReturnCode.R05:
            return r05()
        if self is AchFailureReturnCode.R06:
            return r06()
        if self is AchFailureReturnCode.R07:
            return r07()
        if self is AchFailureReturnCode.R08:
            return r08()
        if self is AchFailureReturnCode.R09:
            return r09()
        if self is AchFailureReturnCode.R10:
            return r10()
        if self is AchFailureReturnCode.R16:
            return r16()
        if self is AchFailureReturnCode.R20:
            return r20()
        if self is AchFailureReturnCode.R29:
            return r29()
