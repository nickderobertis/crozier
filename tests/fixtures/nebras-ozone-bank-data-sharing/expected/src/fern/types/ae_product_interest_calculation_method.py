

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductInterestCalculationMethod(enum.StrEnum):
    """
    Method used to calculate interest or profit, depending on the product type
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
        if self is AeProductInterestCalculationMethod.PRINCIPAL_BALANCE:
            return principal_balance()
        if self is AeProductInterestCalculationMethod.OUTSTANDING_BALANCE:
            return outstanding_balance()
        if self is AeProductInterestCalculationMethod.INITIAL_DRAWDOWN_AMOUNT:
            return initial_drawdown_amount()
