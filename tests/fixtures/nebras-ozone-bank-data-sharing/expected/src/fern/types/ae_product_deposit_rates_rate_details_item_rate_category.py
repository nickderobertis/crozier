

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductDepositRatesRateDetailsItemRateCategory(enum.StrEnum):
    """
    Confirmation what the rate relates to.
    """

    APPLIED = "Applied"
    STANDARD = "Standard"
    BONUS = "Bonus"
    INTRODUCTORY = "Introductory"
    OTHER = "Other"

    def visit(
        self,
        applied: typing.Callable[[], T_Result],
        standard: typing.Callable[[], T_Result],
        bonus: typing.Callable[[], T_Result],
        introductory: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductDepositRatesRateDetailsItemRateCategory.APPLIED:
            return applied()
        if self is AeProductDepositRatesRateDetailsItemRateCategory.STANDARD:
            return standard()
        if self is AeProductDepositRatesRateDetailsItemRateCategory.BONUS:
            return bonus()
        if self is AeProductDepositRatesRateDetailsItemRateCategory.INTRODUCTORY:
            return introductory()
        if self is AeProductDepositRatesRateDetailsItemRateCategory.OTHER:
            return other()
