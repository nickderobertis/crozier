

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreExistenceProtoCloseReason(enum.StrEnum):
    """
    Structured reason for the permanent closure (if any).
    """

    CLOSED = "CLOSED"
    MOVED = "MOVED"
    REBRANDED = "REBRANDED"

    def visit(
        self,
        closed: typing.Callable[[], T_Result],
        moved: typing.Callable[[], T_Result],
        rebranded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreExistenceProtoCloseReason.CLOSED:
            return closed()
        if self is GeostoreExistenceProtoCloseReason.MOVED:
            return moved()
        if self is GeostoreExistenceProtoCloseReason.REBRANDED:
            return rebranded()
