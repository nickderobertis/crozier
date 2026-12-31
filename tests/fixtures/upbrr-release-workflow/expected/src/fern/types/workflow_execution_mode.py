

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowExecutionMode(enum.StrEnum):
    NORMAL = "normal"
    DEBUG = "debug"

    def visit(self, normal: typing.Callable[[], T_Result], debug: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkflowExecutionMode.NORMAL:
            return normal()
        if self is WorkflowExecutionMode.DEBUG:
            return debug()
