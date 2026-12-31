

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CheckoutRequestInterval(enum.StrEnum):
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
        if self is CheckoutRequestInterval.ONE_DAY:
            return one_day()
        if self is CheckoutRequestInterval.SEVEN_DAY:
            return seven_day()
        if self is CheckoutRequestInterval.MONTHLY:
            return monthly()
        if self is CheckoutRequestInterval.ANNUAL:
            return annual()
