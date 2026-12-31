

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowStatus(enum.StrEnum):
    DRAFT = "draft"
    ACTIVE = "active"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    CANCELED = "canceled"
    FAILED = "failed"

    def visit(
        self,
        draft: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowStatus.DRAFT:
            return draft()
        if self is WorkflowStatus.ACTIVE:
            return active()
        if self is WorkflowStatus.BLOCKED:
            return blocked()
        if self is WorkflowStatus.COMPLETED:
            return completed()
        if self is WorkflowStatus.CANCELED:
            return canceled()
        if self is WorkflowStatus.FAILED:
            return failed()
