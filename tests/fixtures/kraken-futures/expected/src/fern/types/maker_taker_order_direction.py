

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MakerTakerOrderDirection(enum.StrEnum):
    """
    The trade direction.
    """

    BUY = "Buy"
    SELL = "Sell"

    def visit(self, buy: typing.Callable[[], T_Result], sell: typing.Callable[[], T_Result]) -> T_Result:
        if self is MakerTakerOrderDirection.BUY:
            return buy()
        if self is MakerTakerOrderDirection.SELL:
            return sell()
