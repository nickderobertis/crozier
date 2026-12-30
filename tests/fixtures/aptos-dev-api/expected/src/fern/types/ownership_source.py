

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OwnershipSource(enum.StrEnum):
    MINT = "MINT"
    TRANSFER = "TRANSFER"

    def visit(self, mint: typing.Callable[[], T_Result], transfer: typing.Callable[[], T_Result]) -> T_Result:
        if self is OwnershipSource.MINT:
            return mint()
        if self is OwnershipSource.TRANSFER:
            return transfer()
