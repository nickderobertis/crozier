

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignInTokenStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REVOKED = "revoked"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignInTokenStatus.PENDING:
            return pending()
        if self is SignInTokenStatus.ACCEPTED:
            return accepted()
        if self is SignInTokenStatus.REVOKED:
            return revoked()
