

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTimesheetsRequestStatus(enum.StrEnum):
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
        if self is GetTimesheetsRequestStatus.PENDING:
            return pending()
        if self is GetTimesheetsRequestStatus.SUBMITTED:
            return submitted()
        if self is GetTimesheetsRequestStatus.APPROVED:
            return approved()
        if self is GetTimesheetsRequestStatus.REJECTED:
            return rejected()
