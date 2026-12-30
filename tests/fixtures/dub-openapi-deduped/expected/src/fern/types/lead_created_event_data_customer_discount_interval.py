

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeadCreatedEventDataCustomerDiscountInterval(enum.StrEnum):
    MONTH = "month"
    YEAR = "year"

    def visit(self, month: typing.Callable[[], T_Result], year: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeadCreatedEventDataCustomerDiscountInterval.MONTH:
            return month()
        if self is LeadCreatedEventDataCustomerDiscountInterval.YEAR:
            return year()
