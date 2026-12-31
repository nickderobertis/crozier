

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancialAssistanceDataPeriodChoice(enum.StrEnum):
    """
    Choice of application period
    """

    CURRENT_MONTH = "CURRENT_MONTH"
    NEXT_MONTH = "NEXT_MONTH"
    OTHER_BENEFIT = "OTHER_BENEFIT"

    def visit(
        self,
        current_month: typing.Callable[[], T_Result],
        next_month: typing.Callable[[], T_Result],
        other_benefit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancialAssistanceDataPeriodChoice.CURRENT_MONTH:
            return current_month()
        if self is FinancialAssistanceDataPeriodChoice.NEXT_MONTH:
            return next_month()
        if self is FinancialAssistanceDataPeriodChoice.OTHER_BENEFIT:
            return other_benefit()
