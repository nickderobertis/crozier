

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BillingSummaryProductKey(enum.StrEnum):
    AI_CREDITS = "ai_credits"
    PORTFOLIO_PRO = "portfolio_pro"
    BUNDLE = "bundle"

    def visit(
        self,
        ai_credits: typing.Callable[[], T_Result],
        portfolio_pro: typing.Callable[[], T_Result],
        bundle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BillingSummaryProductKey.AI_CREDITS:
            return ai_credits()
        if self is BillingSummaryProductKey.PORTFOLIO_PRO:
            return portfolio_pro()
        if self is BillingSummaryProductKey.BUNDLE:
            return bundle()
