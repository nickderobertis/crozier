

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiHistoryV3MarketTradeableExecutionsRequestSort(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiHistoryV3MarketTradeableExecutionsRequestSort.ASC:
            return asc()
        if self is GetApiHistoryV3MarketTradeableExecutionsRequestSort.DESC:
            return desc()
