

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FillsSide(enum.StrEnum):
    """
    The direction of the order.
    """

    BUY = "buy"
    SELL = "sell"

    def visit(self, buy: typing.Callable[[], T_Result], sell: typing.Callable[[], T_Result]) -> T_Result:
        if self is FillsSide.BUY:
            return buy()
        if self is FillsSide.SELL:
            return sell()
