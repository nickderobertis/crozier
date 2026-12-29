

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryEntryRangeQueryType(enum.StrEnum):
    BLOCK = "block"

    def visit(self, block: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryEntryRangeQueryType.BLOCK:
            return block()
