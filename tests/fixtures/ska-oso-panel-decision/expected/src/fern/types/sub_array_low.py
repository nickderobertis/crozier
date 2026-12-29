

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubArrayLow(enum.StrEnum):
    AA05 = "AA0.5"
    AA1 = "AA1"
    AA2 = "AA2"
    AA2CORE_ONLY = "AA2 (core only)"
    AA = "AA*"
    AA_CORE_ONLY = "AA* (core only)"
    AA4 = "AA4"
    AA4CORE_ONLY = "AA4 (core only)"
    LOW_ITF = "Low ITF"
    CUSTOM = "Custom"

    def visit(
        self,
        aa05: typing.Callable[[], T_Result],
        aa1: typing.Callable[[], T_Result],
        aa2: typing.Callable[[], T_Result],
        aa2core_only: typing.Callable[[], T_Result],
        aa: typing.Callable[[], T_Result],
        aa_core_only: typing.Callable[[], T_Result],
        aa4: typing.Callable[[], T_Result],
        aa4core_only: typing.Callable[[], T_Result],
        low_itf: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubArrayLow.AA05:
            return aa05()
        if self is SubArrayLow.AA1:
            return aa1()
        if self is SubArrayLow.AA2:
            return aa2()
        if self is SubArrayLow.AA2CORE_ONLY:
            return aa2core_only()
        if self is SubArrayLow.AA:
            return aa()
        if self is SubArrayLow.AA_CORE_ONLY:
            return aa_core_only()
        if self is SubArrayLow.AA4:
            return aa4()
        if self is SubArrayLow.AA4CORE_ONLY:
            return aa4core_only()
        if self is SubArrayLow.LOW_ITF:
            return low_itf()
        if self is SubArrayLow.CUSTOM:
            return custom()
