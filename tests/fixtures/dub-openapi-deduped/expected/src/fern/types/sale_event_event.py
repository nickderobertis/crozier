

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SaleEventEvent(enum.StrEnum):
    SALE = "sale"

    def visit(self, sale: typing.Callable[[], T_Result]) -> T_Result:
        if self is SaleEventEvent.SALE:
            return sale()
