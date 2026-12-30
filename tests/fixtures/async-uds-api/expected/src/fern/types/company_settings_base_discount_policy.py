

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompanySettingsBaseDiscountPolicy(enum.StrEnum):
    """
    Defines loyalty program type:
    * `APPLY_DISCOUNT` — apply a discount to an order;
    * `CHARGE_SCORES` — customer will receive points award (cashback).
    """

    APPLY_DISCOUNT = "APPLY_DISCOUNT"
    CHARGE_SCORES = "CHARGE_SCORES"

    def visit(
        self, apply_discount: typing.Callable[[], T_Result], charge_scores: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CompanySettingsBaseDiscountPolicy.APPLY_DISCOUNT:
            return apply_discount()
        if self is CompanySettingsBaseDiscountPolicy.CHARGE_SCORES:
            return charge_scores()
