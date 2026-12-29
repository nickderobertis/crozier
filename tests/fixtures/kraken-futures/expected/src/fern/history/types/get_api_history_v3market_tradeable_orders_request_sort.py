

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiHistoryV3MarketTradeableOrdersRequestSort(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiHistoryV3MarketTradeableOrdersRequestSort.ASC:
            return asc()
        if self is GetApiHistoryV3MarketTradeableOrdersRequestSort.DESC:
            return desc()
