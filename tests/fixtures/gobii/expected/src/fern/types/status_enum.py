

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusEnum(enum.StrEnum):
    """
    * `pending` - Pending
    * `in_progress` - In Progress
    * `completed` - Completed
    * `failed` - Failed
    * `cancelled` - Cancelled
    """

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusEnum.PENDING:
            return pending()
        if self is StatusEnum.IN_PROGRESS:
            return in_progress()
        if self is StatusEnum.COMPLETED:
            return completed()
        if self is StatusEnum.FAILED:
            return failed()
        if self is StatusEnum.CANCELLED:
            return cancelled()
