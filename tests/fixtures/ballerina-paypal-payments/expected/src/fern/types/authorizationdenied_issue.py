

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationdeniedIssue(enum.StrEnum):
    AUTHORIZATION_DENIED = "AUTHORIZATION_DENIED"

    def visit(self, authorization_denied: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationdeniedIssue.AUTHORIZATION_DENIED:
            return authorization_denied()
