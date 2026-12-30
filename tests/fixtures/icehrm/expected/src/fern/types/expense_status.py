

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExpenseStatus(enum.StrEnum):
    """
    Approval status of the expense
    """

    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"
    CANCELLED = "Cancelled"
    PROCESSING = "Processing"
    CANCELLATION_REQUESTED = "Cancellation Requested"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        cancellation_requested: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExpenseStatus.PENDING:
            return pending()
        if self is ExpenseStatus.APPROVED:
            return approved()
        if self is ExpenseStatus.REJECTED:
            return rejected()
        if self is ExpenseStatus.CANCELLED:
            return cancelled()
        if self is ExpenseStatus.PROCESSING:
            return processing()
        if self is ExpenseStatus.CANCELLATION_REQUESTED:
            return cancellation_requested()
