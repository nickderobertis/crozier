

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThreadStatus(enum.StrEnum):
    """
    Durable lifecycle states for orchestration threads.
    """

    SUBMITTED = "submitted"
    RUNNING = "running"
    INPUT_REQUIRED = "input_required"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    FAILED = "failed"
    ARCHIVED = "archived"
    REPAIR_NEEDED = "repair_needed"
    RECONCILING = "reconciling"
    DELETING = "deleting"

    def visit(
        self,
        submitted: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        input_required: typing.Callable[[], T_Result],
        cancelling: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        repair_needed: typing.Callable[[], T_Result],
        reconciling: typing.Callable[[], T_Result],
        deleting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ThreadStatus.SUBMITTED:
            return submitted()
        if self is ThreadStatus.RUNNING:
            return running()
        if self is ThreadStatus.INPUT_REQUIRED:
            return input_required()
        if self is ThreadStatus.CANCELLING:
            return cancelling()
        if self is ThreadStatus.CANCELLED:
            return cancelled()
        if self is ThreadStatus.COMPLETED:
            return completed()
        if self is ThreadStatus.FAILED:
            return failed()
        if self is ThreadStatus.ARCHIVED:
            return archived()
        if self is ThreadStatus.REPAIR_NEEDED:
            return repair_needed()
        if self is ThreadStatus.RECONCILING:
            return reconciling()
        if self is ThreadStatus.DELETING:
            return deleting()
