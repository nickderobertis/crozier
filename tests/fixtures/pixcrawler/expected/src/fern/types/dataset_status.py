

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetStatus(enum.StrEnum):
    """
    Dataset processing status enumeration.

    Defines all possible states of a dataset during its lifecycle
    from creation to completion or failure.

    Values:
        PENDING: Dataset created but not yet started
        PROCESSING: Dataset generation in progress
        COMPLETED: Dataset generation completed successfully
        FAILED: Dataset generation failed with errors
        CANCELLED: Dataset generation cancelled by user
    """

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatasetStatus.PENDING:
            return pending()
        if self is DatasetStatus.PROCESSING:
            return processing()
        if self is DatasetStatus.COMPLETED:
            return completed()
        if self is DatasetStatus.FAILED:
            return failed()
        if self is DatasetStatus.CANCELLED:
            return cancelled()
