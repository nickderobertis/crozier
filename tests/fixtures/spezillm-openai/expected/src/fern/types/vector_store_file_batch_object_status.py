

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreFileBatchObjectStatus(enum.StrEnum):
    """
    The status of the vector store files batch, which can be either `in_progress`, `completed`, `cancelled` or `failed`.
    """

    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    FAILED = "failed"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VectorStoreFileBatchObjectStatus.IN_PROGRESS:
            return in_progress()
        if self is VectorStoreFileBatchObjectStatus.COMPLETED:
            return completed()
        if self is VectorStoreFileBatchObjectStatus.CANCELLED:
            return cancelled()
        if self is VectorStoreFileBatchObjectStatus.FAILED:
            return failed()
