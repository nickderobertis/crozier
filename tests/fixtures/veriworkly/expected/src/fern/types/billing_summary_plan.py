

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BillingSummaryPlan(enum.StrEnum):
    FREE = "FREE"
    AI_CREDITS = "AI_CREDITS"
    PORTFOLIO_PRO = "PORTFOLIO_PRO"
    BUNDLE = "BUNDLE"

    def visit(
        self,
        free: typing.Callable[[], T_Result],
        ai_credits: typing.Callable[[], T_Result],
        portfolio_pro: typing.Callable[[], T_Result],
        bundle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BillingSummaryPlan.FREE:
            return free()
        if self is BillingSummaryPlan.AI_CREDITS:
            return ai_credits()
        if self is BillingSummaryPlan.PORTFOLIO_PRO:
            return portfolio_pro()
        if self is BillingSummaryPlan.BUNDLE:
            return bundle()
