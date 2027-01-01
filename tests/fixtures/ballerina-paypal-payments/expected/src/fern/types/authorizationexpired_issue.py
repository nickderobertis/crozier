

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationexpiredIssue(enum.StrEnum):
    AUTHORIZATION_EXPIRED = "AUTHORIZATION_EXPIRED"

    def visit(self, authorization_expired: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationexpiredIssue.AUTHORIZATION_EXPIRED:
            return authorization_expired()
