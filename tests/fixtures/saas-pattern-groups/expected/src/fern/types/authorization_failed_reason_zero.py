

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonZero(enum.StrEnum):
    NO_AUTHENTICATION_TOKEN_PROVIDED = "No authentication token provided"

    def visit(self, no_authentication_token_provided: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonZero.NO_AUTHENTICATION_TOKEN_PROVIDED:
            return no_authentication_token_provided()
