

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BankRateOperandSide(enum.StrEnum):
    BUY = "buy"
    SELL = "sell"

    def visit(self, buy: typing.Callable[[], T_Result], sell: typing.Callable[[], T_Result]) -> T_Result:
        if self is BankRateOperandSide.BUY:
            return buy()
        if self is BankRateOperandSide.SELL:
            return sell()
