

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FlatPriceType(enum.StrEnum):
    FLAT = "flat"

    def visit(self, flat: typing.Callable[[], T_Result]) -> T_Result:
        if self is FlatPriceType.FLAT:
            return flat()
