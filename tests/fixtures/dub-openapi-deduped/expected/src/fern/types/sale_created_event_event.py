

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SaleCreatedEventEvent(enum.StrEnum):
    SALE_CREATED = "sale.created"

    def visit(self, sale_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is SaleCreatedEventEvent.SALE_CREATED:
            return sale_created()
