

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedTag(enum.StrEnum):
    AUTHORIZATION_FAILED = "AuthorizationFailed"

    def visit(self, authorization_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedTag.AUTHORIZATION_FAILED:
            return authorization_failed()
