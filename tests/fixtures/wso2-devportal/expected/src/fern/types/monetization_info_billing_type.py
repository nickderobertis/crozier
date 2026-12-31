

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MonetizationInfoBillingType(enum.StrEnum):
    FIXED_PRICE = "fixedPrice"
    DYNAMIC_RATE = "dynamicRate"

    def visit(
        self, fixed_price: typing.Callable[[], T_Result], dynamic_rate: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is MonetizationInfoBillingType.FIXED_PRICE:
            return fixed_price()
        if self is MonetizationInfoBillingType.DYNAMIC_RATE:
            return dynamic_rate()
