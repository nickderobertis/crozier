

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LineageEntryFidelity(enum.StrEnum):
    FULL = "full"
    PARTIAL = "partial"

    def visit(self, full: typing.Callable[[], T_Result], partial: typing.Callable[[], T_Result]) -> T_Result:
        if self is LineageEntryFidelity.FULL:
            return full()
        if self is LineageEntryFidelity.PARTIAL:
            return partial()
