

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthStateState(enum.StrEnum):
    AUTHENTICATED = "authenticated"
    PENDING_SIGNUP = "pending_signup"
    ANONYMOUS = "anonymous"

    def visit(
        self,
        authenticated: typing.Callable[[], T_Result],
        pending_signup: typing.Callable[[], T_Result],
        anonymous: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthStateState.AUTHENTICATED:
            return authenticated()
        if self is AuthStateState.PENDING_SIGNUP:
            return pending_signup()
        if self is AuthStateState.ANONYMOUS:
            return anonymous()
