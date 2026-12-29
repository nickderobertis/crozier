

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DomainStatus(enum.StrEnum):
    """
    Domain status
    """

    ACTIVE = "active"
    EXPIRED = "expired"
    DEACTIVATED = "deactivated"
    PENDING_DELETE_RESTORABLE = "pendingDeleteRestorable"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        deactivated: typing.Callable[[], T_Result],
        pending_delete_restorable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DomainStatus.ACTIVE:
            return active()
        if self is DomainStatus.EXPIRED:
            return expired()
        if self is DomainStatus.DEACTIVATED:
            return deactivated()
        if self is DomainStatus.PENDING_DELETE_RESTORABLE:
            return pending_delete_restorable()
