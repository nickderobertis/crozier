

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1TickTypeSymbolRequestTickType(enum.StrEnum):
    SPOT = "spot"
    TRADE = "trade"
    MARK = "mark"

    def visit(
        self,
        spot: typing.Callable[[], T_Result],
        trade: typing.Callable[[], T_Result],
        mark: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiChartsV1TickTypeSymbolRequestTickType.SPOT:
            return spot()
        if self is GetApiChartsV1TickTypeSymbolRequestTickType.TRADE:
            return trade()
        if self is GetApiChartsV1TickTypeSymbolRequestTickType.MARK:
            return mark()
