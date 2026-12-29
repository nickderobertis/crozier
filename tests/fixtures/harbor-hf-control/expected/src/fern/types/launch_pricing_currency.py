

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LaunchPricingCurrency(enum.StrEnum):
    USD = "USD"

    def visit(self, usd: typing.Callable[[], T_Result]) -> T_Result:
        if self is LaunchPricingCurrency.USD:
            return usd()
