

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SessionsListSortedByCreationDateRequestStatus(enum.StrEnum):
    ABANDONED = "abandoned"
    ACTIVE = "active"
    ENDED = "ended"
    EXPIRED = "expired"
    REMOVED = "removed"
    REPLACED = "replaced"
    REVOKED = "revoked"

    def visit(
        self,
        abandoned: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        ended: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
        replaced: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionsListSortedByCreationDateRequestStatus.ABANDONED:
            return abandoned()
        if self is SessionsListSortedByCreationDateRequestStatus.ACTIVE:
            return active()
        if self is SessionsListSortedByCreationDateRequestStatus.ENDED:
            return ended()
        if self is SessionsListSortedByCreationDateRequestStatus.EXPIRED:
            return expired()
        if self is SessionsListSortedByCreationDateRequestStatus.REMOVED:
            return removed()
        if self is SessionsListSortedByCreationDateRequestStatus.REPLACED:
            return replaced()
        if self is SessionsListSortedByCreationDateRequestStatus.REVOKED:
            return revoked()
