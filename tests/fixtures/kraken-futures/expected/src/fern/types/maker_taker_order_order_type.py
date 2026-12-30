

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MakerTakerOrderOrderType(enum.StrEnum):
    """
    The type of order.
    """

    LIMIT = "Limit"
    IO_C = "IoC"
    POST = "Post"
    MARKET = "Market"
    LIQUIDATION = "Liquidation"
    ASSIGNMENT = "Assignment"
    UNWIND = "Unwind"

    def visit(
        self,
        limit: typing.Callable[[], T_Result],
        io_c: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        market: typing.Callable[[], T_Result],
        liquidation: typing.Callable[[], T_Result],
        assignment: typing.Callable[[], T_Result],
        unwind: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MakerTakerOrderOrderType.LIMIT:
            return limit()
        if self is MakerTakerOrderOrderType.IO_C:
            return io_c()
        if self is MakerTakerOrderOrderType.POST:
            return post()
        if self is MakerTakerOrderOrderType.MARKET:
            return market()
        if self is MakerTakerOrderOrderType.LIQUIDATION:
            return liquidation()
        if self is MakerTakerOrderOrderType.ASSIGNMENT:
            return assignment()
        if self is MakerTakerOrderOrderType.UNWIND:
            return unwind()
