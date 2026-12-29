

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonOne(enum.StrEnum):
    AUTHENTICATION_TOKEN_HAS_EXPIRED = "Authentication token has expired"

    def visit(self, authentication_token_has_expired: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonOne.AUTHENTICATION_TOKEN_HAS_EXPIRED:
            return authentication_token_has_expired()
