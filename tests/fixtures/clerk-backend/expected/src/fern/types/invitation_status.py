

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvitationStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REVOKED = "revoked"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InvitationStatus.PENDING:
            return pending()
        if self is InvitationStatus.ACCEPTED:
            return accepted()
        if self is InvitationStatus.REVOKED:
            return revoked()
