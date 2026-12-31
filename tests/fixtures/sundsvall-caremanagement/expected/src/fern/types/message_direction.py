

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageDirection(enum.StrEnum):
    """
    Direction
    """

    INBOUND = "INBOUND"
    OUTBOUND = "OUTBOUND"

    def visit(self, inbound: typing.Callable[[], T_Result], outbound: typing.Callable[[], T_Result]) -> T_Result:
        if self is MessageDirection.INBOUND:
            return inbound()
        if self is MessageDirection.OUTBOUND:
            return outbound()
