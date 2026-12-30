

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseStatus(enum.StrEnum):
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    FAILED = "failed"
    IN_PROGRESS = "in_progress"
    INCOMPLETE = "incomplete"
    QUEUED = "queued"

    def visit(
        self,
        cancelled: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResponseStatus.CANCELLED:
            return cancelled()
        if self is ResponseStatus.COMPLETED:
            return completed()
        if self is ResponseStatus.FAILED:
            return failed()
        if self is ResponseStatus.IN_PROGRESS:
            return in_progress()
        if self is ResponseStatus.INCOMPLETE:
            return incomplete()
        if self is ResponseStatus.QUEUED:
            return queued()
