

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchStatus(enum.StrEnum):
    """
    The current status of the batch.
    """

    VALIDATING = "validating"
    FAILED = "failed"
    IN_PROGRESS = "in_progress"
    FINALIZING = "finalizing"
    COMPLETED = "completed"
    EXPIRED = "expired"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"

    def visit(
        self,
        validating: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        finalizing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        cancelling: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchStatus.VALIDATING:
            return validating()
        if self is BatchStatus.FAILED:
            return failed()
        if self is BatchStatus.IN_PROGRESS:
            return in_progress()
        if self is BatchStatus.FINALIZING:
            return finalizing()
        if self is BatchStatus.COMPLETED:
            return completed()
        if self is BatchStatus.EXPIRED:
            return expired()
        if self is BatchStatus.CANCELLING:
            return cancelling()
        if self is BatchStatus.CANCELLED:
            return cancelled()
