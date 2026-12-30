

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobExecutionStatus(enum.StrEnum):
    STARTED = "Started"
    COMPLETED = "Completed"
    FAILED = "Failed"
    TIMED_OUT = "TimedOut"
    CANCELLED = "Cancelled"
    INTERRUPTED = "Interrupted"
    RETRIED = "Retried"

    def visit(
        self,
        started: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        timed_out: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
        retried: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobExecutionStatus.STARTED:
            return started()
        if self is JobExecutionStatus.COMPLETED:
            return completed()
        if self is JobExecutionStatus.FAILED:
            return failed()
        if self is JobExecutionStatus.TIMED_OUT:
            return timed_out()
        if self is JobExecutionStatus.CANCELLED:
            return cancelled()
        if self is JobExecutionStatus.INTERRUPTED:
            return interrupted()
        if self is JobExecutionStatus.RETRIED:
            return retried()
