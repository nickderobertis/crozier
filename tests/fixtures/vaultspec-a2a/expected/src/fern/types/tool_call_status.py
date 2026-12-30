

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ToolCallStatus(enum.StrEnum):
    """
    Lifecycle states for a single tool invocation.
    """

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ToolCallStatus.PENDING:
            return pending()
        if self is ToolCallStatus.IN_PROGRESS:
            return in_progress()
        if self is ToolCallStatus.COMPLETED:
            return completed()
        if self is ToolCallStatus.FAILED:
            return failed()
