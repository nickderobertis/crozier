

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonTwo(enum.StrEnum):
    TOKEN_FORMAT_IS_INVALID = "Token format is invalid"

    def visit(self, token_format_is_invalid: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonTwo.TOKEN_FORMAT_IS_INVALID:
            return token_format_is_invalid()
