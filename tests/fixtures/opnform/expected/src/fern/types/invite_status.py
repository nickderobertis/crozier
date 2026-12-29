

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteStatus(enum.StrEnum):
    PENDING = "pending"
    ACCEPTED = "accepted"

    def visit(self, pending: typing.Callable[[], T_Result], accepted: typing.Callable[[], T_Result]) -> T_Result:
        if self is InviteStatus.PENDING:
            return pending()
        if self is InviteStatus.ACCEPTED:
            return accepted()
