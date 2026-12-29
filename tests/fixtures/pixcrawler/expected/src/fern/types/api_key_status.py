

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApiKeyStatus(enum.StrEnum):
    """
    API key statuses.
    """

    ACTIVE = "active"
    REVOKED = "revoked"
    EXPIRED = "expired"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApiKeyStatus.ACTIVE:
            return active()
        if self is ApiKeyStatus.REVOKED:
            return revoked()
        if self is ApiKeyStatus.EXPIRED:
            return expired()
