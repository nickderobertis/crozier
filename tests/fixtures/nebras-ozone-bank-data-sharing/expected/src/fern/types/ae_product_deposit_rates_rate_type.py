

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeProductDepositRatesRateType(enum.StrEnum):
    """
    The deposit rate type
    """

    FIXED_INTEREST = "FixedInterest"
    FIXED_PROFIT = "FixedProfit"
    VARIABLE_INTEREST = "VariableInterest"
    VARIABLE_PROFIT = "VariableProfit"

    def visit(
        self,
        fixed_interest: typing.Callable[[], T_Result],
        fixed_profit: typing.Callable[[], T_Result],
        variable_interest: typing.Callable[[], T_Result],
        variable_profit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeProductDepositRatesRateType.FIXED_INTEREST:
            return fixed_interest()
        if self is AeProductDepositRatesRateType.FIXED_PROFIT:
            return fixed_profit()
        if self is AeProductDepositRatesRateType.VARIABLE_INTEREST:
            return variable_interest()
        if self is AeProductDepositRatesRateType.VARIABLE_PROFIT:
            return variable_profit()
