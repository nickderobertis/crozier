

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowResult(enum.StrEnum):
    """
    Workflow run result
    """

    COMPLETED = "completed"
    HALTED = "halted"
    ERROR = "error"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        halted: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowResult.COMPLETED:
            return completed()
        if self is WorkflowResult.HALTED:
            return halted()
        if self is WorkflowResult.ERROR:
            return error()
