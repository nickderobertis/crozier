

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvitationsRevokeInvitationResponseStatus(enum.StrEnum):
    REVOKED = "revoked"

    def visit(self, revoked: typing.Callable[[], T_Result]) -> T_Result:
        if self is InvitationsRevokeInvitationResponseStatus.REVOKED:
            return revoked()
