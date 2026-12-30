

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1TickTypeSymbolResolutionRequestTickType(enum.StrEnum):
    SPOT = "spot"
    TRADE = "trade"
    MARK = "mark"

    def visit(
        self,
        spot: typing.Callable[[], T_Result],
        trade: typing.Callable[[], T_Result],
        mark: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestTickType.SPOT:
            return spot()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestTickType.TRADE:
            return trade()
        if self is GetApiChartsV1TickTypeSymbolResolutionRequestTickType.MARK:
            return mark()
