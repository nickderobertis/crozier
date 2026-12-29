

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteItemStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REVOKED = "revoked"
    EXPIRED = "expired"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InviteItemStatus.PENDING:
            return pending()
        if self is InviteItemStatus.ACCEPTED:
            return accepted()
        if self is InviteItemStatus.REVOKED:
            return revoked()
        if self is InviteItemStatus.EXPIRED:
            return expired()
