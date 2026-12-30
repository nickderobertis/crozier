

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonTwelve(enum.StrEnum):
    USER_SESSION_HAS_EXPIRED = "User session has expired"

    def visit(self, user_session_has_expired: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonTwelve.USER_SESSION_HAS_EXPIRED:
            return user_session_has_expired()
