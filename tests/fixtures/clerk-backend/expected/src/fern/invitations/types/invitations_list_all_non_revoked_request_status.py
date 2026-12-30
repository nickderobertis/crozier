

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class InvitationsListAllNonRevokedRequestStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REVOKED = "revoked"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InvitationsListAllNonRevokedRequestStatus.PENDING:
            return pending()
        if self is InvitationsListAllNonRevokedRequestStatus.ACCEPTED:
            return accepted()
        if self is InvitationsListAllNonRevokedRequestStatus.REVOKED:
            return revoked()
