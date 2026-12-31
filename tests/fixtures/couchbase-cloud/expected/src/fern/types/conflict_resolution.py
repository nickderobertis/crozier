

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConflictResolution(enum.StrEnum):
    LWW = "lww"
    SEQNO = "seqno"

    def visit(self, lww: typing.Callable[[], T_Result], seqno: typing.Callable[[], T_Result]) -> T_Result:
        if self is ConflictResolution.LWW:
            return lww()
        if self is ConflictResolution.SEQNO:
            return seqno()
