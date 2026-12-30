

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WeekdaysItem(enum.StrEnum):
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
        if self is WeekdaysItem.MO:
            return mo()
        if self is WeekdaysItem.TU:
            return tu()
        if self is WeekdaysItem.WE:
            return we()
        if self is WeekdaysItem.TH:
            return th()
        if self is WeekdaysItem.FR:
            return fr()
        if self is WeekdaysItem.SA:
            return sa()
        if self is WeekdaysItem.SU:
            return su()
