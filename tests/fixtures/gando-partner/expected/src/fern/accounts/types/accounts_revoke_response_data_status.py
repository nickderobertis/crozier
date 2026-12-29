

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AccountsRevokeResponseDataStatus(enum.StrEnum):
    """
    Link status after revocation
    """

    REVOKED = "revoked"

    def visit(self, revoked: typing.Callable[[], T_Result]) -> T_Result:
        if self is AccountsRevokeResponseDataStatus.REVOKED:
            return revoked()
