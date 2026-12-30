

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MintActivityType(enum.StrEnum):
    MINT = "MINT"

    def visit(self, mint: typing.Callable[[], T_Result]) -> T_Result:
        if self is MintActivityType.MINT:
            return mint()
