

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationInvitationsListRequestStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REVOKED = "revoked"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrganizationInvitationsListRequestStatus.PENDING:
            return pending()
        if self is OrganizationInvitationsListRequestStatus.ACCEPTED:
            return accepted()
        if self is OrganizationInvitationsListRequestStatus.REVOKED:
            return revoked()
