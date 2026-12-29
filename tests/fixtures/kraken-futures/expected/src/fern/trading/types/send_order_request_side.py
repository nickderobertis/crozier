

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SendOrderRequestSide(enum.StrEnum):
    """
    The direction of the order.
    """

    BUY = "buy"
    SELL = "sell"

    def visit(self, buy: typing.Callable[[], T_Result], sell: typing.Callable[[], T_Result]) -> T_Result:
        if self is SendOrderRequestSide.BUY:
            return buy()
        if self is SendOrderRequestSide.SELL:
            return sell()
