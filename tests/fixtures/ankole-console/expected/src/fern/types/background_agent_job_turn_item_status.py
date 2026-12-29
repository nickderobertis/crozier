

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BackgroundAgentJobTurnItemStatus(enum.StrEnum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    INTERRUPTED = "interrupted"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BackgroundAgentJobTurnItemStatus.IN_PROGRESS:
            return in_progress()
        if self is BackgroundAgentJobTurnItemStatus.COMPLETED:
            return completed()
        if self is BackgroundAgentJobTurnItemStatus.FAILED:
            return failed()
        if self is BackgroundAgentJobTurnItemStatus.INTERRUPTED:
            return interrupted()
