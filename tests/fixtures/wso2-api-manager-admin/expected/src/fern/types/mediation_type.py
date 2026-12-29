

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediationType(enum.StrEnum):
    IN = "in"
    OUT = "out"
    FAULT = "fault"

    def visit(
        self,
        in_: typing.Callable[[], T_Result],
        out: typing.Callable[[], T_Result],
        fault: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediationType.IN:
            return in_()
        if self is MediationType.OUT:
            return out()
        if self is MediationType.FAULT:
            return fault()
