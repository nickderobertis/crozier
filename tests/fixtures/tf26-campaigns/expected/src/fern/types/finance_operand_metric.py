

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinanceOperandMetric(enum.StrEnum):
    MONTHLY_INSTALLMENT = "monthly_installment"
    TOTAL_REPAYMENT = "total_repayment"
    PROFIT_RATE = "profit_rate"
    ANNUAL_COST_RATE = "annual_cost_rate"

    def visit(
        self,
        monthly_installment: typing.Callable[[], T_Result],
        total_repayment: typing.Callable[[], T_Result],
        profit_rate: typing.Callable[[], T_Result],
        annual_cost_rate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinanceOperandMetric.MONTHLY_INSTALLMENT:
            return monthly_installment()
        if self is FinanceOperandMetric.TOTAL_REPAYMENT:
            return total_repayment()
        if self is FinanceOperandMetric.PROFIT_RATE:
            return profit_rate()
        if self is FinanceOperandMetric.ANNUAL_COST_RATE:
            return annual_cost_rate()
