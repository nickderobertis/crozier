

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActorTokenStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"
    REVOKED = "revoked"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActorTokenStatus.PENDING:
            return pending()
        if self is ActorTokenStatus.ACCEPTED:
            return accepted()
        if self is ActorTokenStatus.REVOKED:
            return revoked()
