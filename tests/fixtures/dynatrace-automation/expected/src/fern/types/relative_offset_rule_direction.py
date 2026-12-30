

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RelativeOffsetRuleDirection(enum.StrEnum):
    NEXT = "next"
    PREVIOUS = "previous"

    def visit(self, next: typing.Callable[[], T_Result], previous: typing.Callable[[], T_Result]) -> T_Result:
        if self is RelativeOffsetRuleDirection.NEXT:
            return next()
        if self is RelativeOffsetRuleDirection.PREVIOUS:
            return previous()
