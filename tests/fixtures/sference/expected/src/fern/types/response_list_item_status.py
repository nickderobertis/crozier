

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseListItemStatus(enum.StrEnum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    INCOMPLETE = "incomplete"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResponseListItemStatus.IN_PROGRESS:
            return in_progress()
        if self is ResponseListItemStatus.COMPLETED:
            return completed()
        if self is ResponseListItemStatus.FAILED:
            return failed()
        if self is ResponseListItemStatus.CANCELLED:
            return cancelled()
        if self is ResponseListItemStatus.INCOMPLETE:
            return incomplete()
