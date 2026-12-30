

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SaleCreatedEventDataCustomerDiscountType(enum.StrEnum):
    PERCENTAGE = "percentage"
    FLAT = "flat"

    def visit(self, percentage: typing.Callable[[], T_Result], flat: typing.Callable[[], T_Result]) -> T_Result:
        if self is SaleCreatedEventDataCustomerDiscountType.PERCENTAGE:
            return percentage()
        if self is SaleCreatedEventDataCustomerDiscountType.FLAT:
            return flat()
