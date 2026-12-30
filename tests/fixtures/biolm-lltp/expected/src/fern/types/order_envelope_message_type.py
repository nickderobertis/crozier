

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderEnvelopeMessageType(enum.StrEnum):
    ORDER = "ORDER"

    def visit(self, order: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrderEnvelopeMessageType.ORDER:
            return order()
