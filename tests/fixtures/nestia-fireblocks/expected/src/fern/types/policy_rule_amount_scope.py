

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleAmountScope(enum.StrEnum):
    """
    * SINGLE_TX - limit applies to a single transaction
    * TIMEFRAME - limit applies to all transactions within the defined time period
    """

    SINGLE_TX = "SINGLE_TX"
    TIMEFRAME = "TIMEFRAME"

    def visit(self, single_tx: typing.Callable[[], T_Result], timeframe: typing.Callable[[], T_Result]) -> T_Result:
        if self is PolicyRuleAmountScope.SINGLE_TX:
            return single_tx()
        if self is PolicyRuleAmountScope.TIMEFRAME:
            return timeframe()
