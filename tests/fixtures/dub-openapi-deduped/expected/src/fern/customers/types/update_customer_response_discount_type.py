

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateCustomerResponseDiscountType(enum.StrEnum):
    PERCENTAGE = "percentage"
    FLAT = "flat"

    def visit(self, percentage: typing.Callable[[], T_Result], flat: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateCustomerResponseDiscountType.PERCENTAGE:
            return percentage()
        if self is UpdateCustomerResponseDiscountType.FLAT:
            return flat()
