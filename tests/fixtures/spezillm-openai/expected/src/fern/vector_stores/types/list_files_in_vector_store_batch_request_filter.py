

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListFilesInVectorStoreBatchRequestFilter(enum.StrEnum):
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListFilesInVectorStoreBatchRequestFilter.IN_PROGRESS:
            return in_progress()
        if self is ListFilesInVectorStoreBatchRequestFilter.COMPLETED:
            return completed()
        if self is ListFilesInVectorStoreBatchRequestFilter.FAILED:
            return failed()
        if self is ListFilesInVectorStoreBatchRequestFilter.CANCELLED:
            return cancelled()
