

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiffingStatusDetailsStatus(enum.StrEnum):
    """
    Status of the diffing process
    """

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiffingStatusDetailsStatus.PENDING:
            return pending()
        if self is DiffingStatusDetailsStatus.PROCESSING:
            return processing()
        if self is DiffingStatusDetailsStatus.COMPLETED:
            return completed()
        if self is DiffingStatusDetailsStatus.FAILED:
            return failed()
