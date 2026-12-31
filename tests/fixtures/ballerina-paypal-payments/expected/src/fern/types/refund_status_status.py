

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundStatusStatus(enum.StrEnum):
    """
    The status of the refund.
    """

    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"

    def visit(
        self,
        cancelled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RefundStatusStatus.CANCELLED:
            return cancelled()
        if self is RefundStatusStatus.FAILED:
            return failed()
        if self is RefundStatusStatus.PENDING:
            return pending()
        if self is RefundStatusStatus.COMPLETED:
            return completed()
