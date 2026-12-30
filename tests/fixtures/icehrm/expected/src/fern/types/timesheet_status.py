

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TimesheetStatus(enum.StrEnum):
    """
    Current status of the timesheet
    """

    PENDING = "Pending"
    SUBMITTED = "Submitted"
    APPROVED = "Approved"
    REJECTED = "Rejected"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TimesheetStatus.PENDING:
            return pending()
        if self is TimesheetStatus.SUBMITTED:
            return submitted()
        if self is TimesheetStatus.APPROVED:
            return approved()
        if self is TimesheetStatus.REJECTED:
            return rejected()
