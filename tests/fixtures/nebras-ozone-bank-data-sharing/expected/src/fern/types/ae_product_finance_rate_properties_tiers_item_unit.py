

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductFinanceRatePropertiesTiersItemUnit(enum.StrEnum):
    """
    The unit of the tier.
    """

    BALANCE = "Balance"
    LTV = "LTV"
    RATE = "Rate"

    def visit(
        self,
        balance: typing.Callable[[], T_Result],
        ltv: typing.Callable[[], T_Result],
        rate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductFinanceRatePropertiesTiersItemUnit.BALANCE:
            return balance()
        if self is AeProductFinanceRatePropertiesTiersItemUnit.LTV:
            return ltv()
        if self is AeProductFinanceRatePropertiesTiersItemUnit.RATE:
            return rate()
