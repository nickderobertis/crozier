

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeBalanceCategory(enum.StrEnum):
    PRINCIPAL = "Principal"
    INTEREST = "Interest"
    FEES_AND_CHARGES = "FeesAndCharges"
    PAST_DUE = "PastDue"
    PROFIT = "Profit"
    RENTAL = "Rental"

    def visit(
        self,
        principal: typing.Callable[[], T_Result],
        interest: typing.Callable[[], T_Result],
        fees_and_charges: typing.Callable[[], T_Result],
        past_due: typing.Callable[[], T_Result],
        profit: typing.Callable[[], T_Result],
        rental: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeBalanceCategory.PRINCIPAL:
            return principal()
        if self is AeBalanceCategory.INTEREST:
            return interest()
        if self is AeBalanceCategory.FEES_AND_CHARGES:
            return fees_and_charges()
        if self is AeBalanceCategory.PAST_DUE:
            return past_due()
        if self is AeBalanceCategory.PROFIT:
            return profit()
        if self is AeBalanceCategory.RENTAL:
            return rental()
