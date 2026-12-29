

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWorkflowFinishedPropertiesStatus(enum.StrEnum):
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventWorkflowFinishedPropertiesStatus.COMPLETED:
            return completed()
        if self is EventWorkflowFinishedPropertiesStatus.FAILED:
            return failed()
        if self is EventWorkflowFinishedPropertiesStatus.CANCELLED:
            return cancelled()
