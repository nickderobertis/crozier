

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountStatus(enum.StrEnum):
    """
    ~
    """

    ACTIVE = "ACTIVE"
    PENDING_CANCELLED = "PENDING_CANCELLED"
    CANCELLED = "CANCELLED"
    ARCHIVING = "ARCHIVING"
    ARCHIVED = "ARCHIVED"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        pending_cancelled: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        archiving: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AccountStatus.ACTIVE:
            return active()
        if self is AccountStatus.PENDING_CANCELLED:
            return pending_cancelled()
        if self is AccountStatus.CANCELLED:
            return cancelled()
        if self is AccountStatus.ARCHIVING:
            return archiving()
        if self is AccountStatus.ARCHIVED:
            return archived()
