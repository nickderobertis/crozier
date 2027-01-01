

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConfigChangeRequestStatus(enum.StrEnum):
    WAITING_FOR_APPROVAL = "WAITING_FOR_APPROVAL"
    APPROVED = "APPROVED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"
    FAILED = "FAILED"

    def visit(
        self,
        waiting_for_approval: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConfigChangeRequestStatus.WAITING_FOR_APPROVAL:
            return waiting_for_approval()
        if self is ConfigChangeRequestStatus.APPROVED:
            return approved()
        if self is ConfigChangeRequestStatus.CANCELLED:
            return cancelled()
        if self is ConfigChangeRequestStatus.REJECTED:
            return rejected()
        if self is ConfigChangeRequestStatus.FAILED:
            return failed()
