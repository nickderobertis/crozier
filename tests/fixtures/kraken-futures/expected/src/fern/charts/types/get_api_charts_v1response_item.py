

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiChartsV1ResponseItem(enum.StrEnum):
    SPOT = "spot"
    MARK = "mark"
    TRADE = "trade"

    def visit(
        self,
        spot: typing.Callable[[], T_Result],
        mark: typing.Callable[[], T_Result],
        trade: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiChartsV1ResponseItem.SPOT:
            return spot()
        if self is GetApiChartsV1ResponseItem.MARK:
            return mark()
        if self is GetApiChartsV1ResponseItem.TRADE:
            return trade()
