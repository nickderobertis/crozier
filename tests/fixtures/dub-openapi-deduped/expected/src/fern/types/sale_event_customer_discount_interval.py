

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SaleEventCustomerDiscountInterval(enum.StrEnum):
    MONTH = "month"
    YEAR = "year"

    def visit(self, month: typing.Callable[[], T_Result], year: typing.Callable[[], T_Result]) -> T_Result:
        if self is SaleEventCustomerDiscountInterval.MONTH:
            return month()
        if self is SaleEventCustomerDiscountInterval.YEAR:
            return year()
