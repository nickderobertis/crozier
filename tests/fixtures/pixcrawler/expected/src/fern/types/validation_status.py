

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValidationStatus(enum.StrEnum):
    """
    Validation statuses.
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
        if self is ValidationStatus.PENDING:
            return pending()
        if self is ValidationStatus.PROCESSING:
            return processing()
        if self is ValidationStatus.COMPLETED:
            return completed()
        if self is ValidationStatus.FAILED:
            return failed()
