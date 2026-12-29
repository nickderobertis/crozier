

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTimesheetsDirectReportsRequestStatus(enum.StrEnum):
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
        if self is GetTimesheetsDirectReportsRequestStatus.PENDING:
            return pending()
        if self is GetTimesheetsDirectReportsRequestStatus.SUBMITTED:
            return submitted()
        if self is GetTimesheetsDirectReportsRequestStatus.APPROVED:
            return approved()
        if self is GetTimesheetsDirectReportsRequestStatus.REJECTED:
            return rejected()
