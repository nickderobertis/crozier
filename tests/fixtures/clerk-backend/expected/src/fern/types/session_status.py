

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionStatus(enum.StrEnum):
    ACTIVE = "active"
    REVOKED = "revoked"
    ENDED = "ended"
    EXPIRED = "expired"
    REMOVED = "removed"
    ABANDONED = "abandoned"
    REPLACED = "replaced"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        ended: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
        replaced: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionStatus.ACTIVE:
            return active()
        if self is SessionStatus.REVOKED:
            return revoked()
        if self is SessionStatus.ENDED:
            return ended()
        if self is SessionStatus.EXPIRED:
            return expired()
        if self is SessionStatus.REMOVED:
            return removed()
        if self is SessionStatus.ABANDONED:
            return abandoned()
        if self is SessionStatus.REPLACED:
            return replaced()
