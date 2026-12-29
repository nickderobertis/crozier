

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionStatus(enum.StrEnum):
    """
    Credit transaction statuses.
    """

    COMPLETED = "completed"
    PENDING = "pending"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionStatus.COMPLETED:
            return completed()
        if self is TransactionStatus.PENDING:
            return pending()
        if self is TransactionStatus.FAILED:
            return failed()
        if self is TransactionStatus.CANCELLED:
            return cancelled()
