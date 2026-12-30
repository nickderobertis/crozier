

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InterruptResponseInterruptType(enum.StrEnum):
    BEFORE = "before"
    AFTER = "after"

    def visit(self, before: typing.Callable[[], T_Result], after: typing.Callable[[], T_Result]) -> T_Result:
        if self is InterruptResponseInterruptType.BEFORE:
            return before()
        if self is InterruptResponseInterruptType.AFTER:
            return after()
