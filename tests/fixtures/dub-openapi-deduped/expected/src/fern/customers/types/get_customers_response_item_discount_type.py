

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCustomersResponseItemDiscountType(enum.StrEnum):
    PERCENTAGE = "percentage"
    FLAT = "flat"

    def visit(self, percentage: typing.Callable[[], T_Result], flat: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetCustomersResponseItemDiscountType.PERCENTAGE:
            return percentage()
        if self is GetCustomersResponseItemDiscountType.FLAT:
            return flat()
