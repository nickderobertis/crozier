

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductFinancialCalculationMeasureInterestCalculationMethod(enum.StrEnum):
    """
    Method used to calculate interest or profit, such as based on principal or drawdown, including  Islamic calculation methods
    """

    PRINCIPAL_BALANCE = "PrincipalBalance"
    OUTSTANDING_BALANCE = "OutstandingBalance"
    INITIAL_DRAWDOWN_AMOUNT = "InitialDrawdownAmount"

    def visit(
        self,
        principal_balance: typing.Callable[[], T_Result],
        outstanding_balance: typing.Callable[[], T_Result],
        initial_drawdown_amount: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductFinancialCalculationMeasureInterestCalculationMethod.PRINCIPAL_BALANCE:
            return principal_balance()
        if self is AeProductFinancialCalculationMeasureInterestCalculationMethod.OUTSTANDING_BALANCE:
            return outstanding_balance()
        if self is AeProductFinancialCalculationMeasureInterestCalculationMethod.INITIAL_DRAWDOWN_AMOUNT:
            return initial_drawdown_amount()
