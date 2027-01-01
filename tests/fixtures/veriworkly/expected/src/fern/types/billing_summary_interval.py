

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BillingSummaryInterval(enum.StrEnum):
    ONE_DAY = "one_day"
    SEVEN_DAY = "seven_day"
    MONTHLY = "monthly"
    ANNUAL = "annual"

    def visit(
        self,
        one_day: typing.Callable[[], T_Result],
        seven_day: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        annual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BillingSummaryInterval.ONE_DAY:
            return one_day()
        if self is BillingSummaryInterval.SEVEN_DAY:
            return seven_day()
        if self is BillingSummaryInterval.MONTHLY:
            return monthly()
        if self is BillingSummaryInterval.ANNUAL:
            return annual()
