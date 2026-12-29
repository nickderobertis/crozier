

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PropertyKeyTagTag(enum.StrEnum):
    SYMBOL = "symbol"

    def visit(self, symbol: typing.Callable[[], T_Result]) -> T_Result:
        if self is PropertyKeyTagTag.SYMBOL:
            return symbol()
