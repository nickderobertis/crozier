

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1TickTypeRequestTickType(enum.StrEnum):
    SPOT = "spot"
    TRADE = "trade"
    MARK = "mark"

    def visit(
        self,
        spot: typing.Callable[[], T_Result],
        trade: typing.Callable[[], T_Result],
        mark: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiChartsV1TickTypeRequestTickType.SPOT:
            return spot()
        if self is GetApiChartsV1TickTypeRequestTickType.TRADE:
            return trade()
        if self is GetApiChartsV1TickTypeRequestTickType.MARK:
            return mark()
