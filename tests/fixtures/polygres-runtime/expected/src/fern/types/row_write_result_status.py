

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RowWriteResultStatus(enum.StrEnum):
    COMPLETED = "completed"
    PENDING = "pending"
    PARTIAL_FAILED = "partial_failed"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        partial_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RowWriteResultStatus.COMPLETED:
            return completed()
        if self is RowWriteResultStatus.PENDING:
            return pending()
        if self is RowWriteResultStatus.PARTIAL_FAILED:
            return partial_failed()
