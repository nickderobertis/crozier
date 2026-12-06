

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InviteStatus(enum.StrEnum):
    """
    `accepted`,`expired`, or `pending`
    """

    ACCEPTED = "accepted"
    EXPIRED = "expired"
    PENDING = "pending"

    def visit(
        self,
        accepted: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InviteStatus.ACCEPTED:
            return accepted()
        if self is InviteStatus.EXPIRED:
            return expired()
        if self is InviteStatus.PENDING:
            return pending()
