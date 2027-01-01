

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SealedBidState(enum.StrEnum):
    SEALED = "sealed"

    def visit(self, sealed: typing.Callable[[], T_Result]) -> T_Result:
        if self is SealedBidState.SEALED:
            return sealed()
