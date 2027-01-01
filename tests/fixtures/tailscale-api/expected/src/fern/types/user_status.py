

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserStatus(enum.StrEnum):
    """
    The status of the user.
    """

    ACTIVE = "active"
    IDLE = "idle"
    SUSPENDED = "suspended"
    NEEDS_APPROVAL = "needs-approval"
    OVER_BILLING_LIMIT = "over-billing-limit"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        idle: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
        needs_approval: typing.Callable[[], T_Result],
        over_billing_limit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserStatus.ACTIVE:
            return active()
        if self is UserStatus.IDLE:
            return idle()
        if self is UserStatus.SUSPENDED:
            return suspended()
        if self is UserStatus.NEEDS_APPROVAL:
            return needs_approval()
        if self is UserStatus.OVER_BILLING_LIMIT:
            return over_billing_limit()
