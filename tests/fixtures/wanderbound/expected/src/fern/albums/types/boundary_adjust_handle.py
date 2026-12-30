

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BoundaryAdjustHandle(enum.StrEnum):
    START = "start"
    END = "end"

    def visit(self, start: typing.Callable[[], T_Result], end: typing.Callable[[], T_Result]) -> T_Result:
        if self is BoundaryAdjustHandle.START:
            return start()
        if self is BoundaryAdjustHandle.END:
            return end()
