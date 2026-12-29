

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IdentityServiceV1UserStatus(enum.StrEnum):
    """
    状态
    """

    DISABLED = "DISABLED"
    NORMAL = "NORMAL"
    PENDING = "PENDING"
    LOCKED = "LOCKED"
    EXPIRED = "EXPIRED"
    CLOSED = "CLOSED"

    def visit(
        self,
        disabled: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        locked: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IdentityServiceV1UserStatus.DISABLED:
            return disabled()
        if self is IdentityServiceV1UserStatus.NORMAL:
            return normal()
        if self is IdentityServiceV1UserStatus.PENDING:
            return pending()
        if self is IdentityServiceV1UserStatus.LOCKED:
            return locked()
        if self is IdentityServiceV1UserStatus.EXPIRED:
            return expired()
        if self is IdentityServiceV1UserStatus.CLOSED:
            return closed()
