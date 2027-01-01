

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationdeniedDescription(enum.StrEnum):
    AN_DENIED_AUTHORIZATION_CANNOT_BE_CAPTURED = "An denied authorization cannot be captured."

    def visit(self, an_denied_authorization_cannot_be_captured: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationdeniedDescription.AN_DENIED_AUTHORIZATION_CANNOT_BE_CAPTURED:
            return an_denied_authorization_cannot_be_captured()
