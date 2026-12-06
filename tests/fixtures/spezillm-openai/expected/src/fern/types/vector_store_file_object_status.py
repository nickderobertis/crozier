

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreFileObjectStatus(enum.StrEnum):
    """
    The status of the vector store file, which can be either `in_progress`, `completed`, `cancelled`, or `failed`. The status `completed` indicates that the vector store file is ready for use.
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
        if self is VectorStoreFileObjectStatus.IN_PROGRESS:
            return in_progress()
        if self is VectorStoreFileObjectStatus.COMPLETED:
            return completed()
        if self is VectorStoreFileObjectStatus.CANCELLED:
            return cancelled()
        if self is VectorStoreFileObjectStatus.FAILED:
            return failed()
