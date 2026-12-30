

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskConditionOptionElse(enum.StrEnum):
    SKIP = "SKIP"
    STOP = "STOP"

    def visit(self, skip: typing.Callable[[], T_Result], stop: typing.Callable[[], T_Result]) -> T_Result:
        if self is TaskConditionOptionElse.SKIP:
            return skip()
        if self is TaskConditionOptionElse.STOP:
            return stop()
