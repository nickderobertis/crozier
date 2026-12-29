

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HistoryItemsType(enum.StrEnum):
    """
    The classification of the matched trade in an orderbook.
    """

    FILL = "fill"
    LIQUIDATION = "liquidation"
    ASSIGNMENT = "assignment"
    TERMINATION = "termination"
    BLOCK = "block"

    def visit(
        self,
        fill: typing.Callable[[], T_Result],
        liquidation: typing.Callable[[], T_Result],
        assignment: typing.Callable[[], T_Result],
        termination: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HistoryItemsType.FILL:
            return fill()
        if self is HistoryItemsType.LIQUIDATION:
            return liquidation()
        if self is HistoryItemsType.ASSIGNMENT:
            return assignment()
        if self is HistoryItemsType.TERMINATION:
            return termination()
        if self is HistoryItemsType.BLOCK:
            return block()
