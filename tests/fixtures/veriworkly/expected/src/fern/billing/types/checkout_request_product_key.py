

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CheckoutRequestProductKey(enum.StrEnum):
    """
    Validated against a fixed product/interval whitelist before being handed off to the Dodo Payments checkout API.
    """

    AI_CREDITS = "ai_credits"
    PORTFOLIO_PRO = "portfolio_pro"
    BUNDLE = "bundle"

    def visit(
        self,
        ai_credits: typing.Callable[[], T_Result],
        portfolio_pro: typing.Callable[[], T_Result],
        bundle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckoutRequestProductKey.AI_CREDITS:
            return ai_credits()
        if self is CheckoutRequestProductKey.PORTFOLIO_PRO:
            return portfolio_pro()
        if self is CheckoutRequestProductKey.BUNDLE:
            return bundle()
