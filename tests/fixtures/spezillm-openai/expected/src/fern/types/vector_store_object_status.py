

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorStoreObjectStatus(enum.StrEnum):
    """
    The status of the vector store, which can be either `expired`, `in_progress`, or `completed`. A status of `completed` indicates that the vector store is ready for use.
    """

    EXPIRED = "expired"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

    def visit(
        self,
        expired: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VectorStoreObjectStatus.EXPIRED:
            return expired()
        if self is VectorStoreObjectStatus.IN_PROGRESS:
            return in_progress()
        if self is VectorStoreObjectStatus.COMPLETED:
            return completed()
