

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthenticationState(enum.StrEnum):
    """
    Authentication evidence, separate from configuration presence.
    """

    AUTHENTICATED = "authenticated"
    UNAUTHENTICATED = "unauthenticated"
    UNKNOWN = "unknown"
    NOT_APPLICABLE = "not_applicable"

    def visit(
        self,
        authenticated: typing.Callable[[], T_Result],
        unauthenticated: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthenticationState.AUTHENTICATED:
            return authenticated()
        if self is AuthenticationState.UNAUTHENTICATED:
            return unauthenticated()
        if self is AuthenticationState.UNKNOWN:
            return unknown()
        if self is AuthenticationState.NOT_APPLICABLE:
            return not_applicable()
