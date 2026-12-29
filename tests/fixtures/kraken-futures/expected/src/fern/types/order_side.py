

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderSide(enum.StrEnum):
    """
    The side associated with the order.
    """

    BUY = "buy"
    SELL = "sell"

    def visit(self, buy: typing.Callable[[], T_Result], sell: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrderSide.BUY:
            return buy()
        if self is OrderSide.SELL:
            return sell()
