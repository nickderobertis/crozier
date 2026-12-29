

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmployeeLeaveStatus(enum.StrEnum):
    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"
    CANCELLED = "Cancelled"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmployeeLeaveStatus.PENDING:
            return pending()
        if self is EmployeeLeaveStatus.APPROVED:
            return approved()
        if self is EmployeeLeaveStatus.REJECTED:
            return rejected()
        if self is EmployeeLeaveStatus.CANCELLED:
            return cancelled()
