

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceHostInfoApprovalLevel(enum.StrEnum):
    """
    The approval level of the device hosting the Service.
    """

    NOT_APPROVED = "not-approved"
    APPROVED_AUTO = "approved:auto"
    APPROVED_MANUAL = "approved:manual"

    def visit(
        self,
        not_approved: typing.Callable[[], T_Result],
        approved_auto: typing.Callable[[], T_Result],
        approved_manual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServiceHostInfoApprovalLevel.NOT_APPROVED:
            return not_approved()
        if self is ServiceHostInfoApprovalLevel.APPROVED_AUTO:
            return approved_auto()
        if self is ServiceHostInfoApprovalLevel.APPROVED_MANUAL:
            return approved_manual()
