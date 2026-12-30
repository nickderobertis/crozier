

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LeadCreatedEventDataCustomerDiscountType(enum.StrEnum):
    PERCENTAGE = "percentage"
    FLAT = "flat"

    def visit(self, percentage: typing.Callable[[], T_Result], flat: typing.Callable[[], T_Result]) -> T_Result:
        if self is LeadCreatedEventDataCustomerDiscountType.PERCENTAGE:
            return percentage()
        if self is LeadCreatedEventDataCustomerDiscountType.FLAT:
            return flat()
