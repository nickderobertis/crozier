

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationexpiredDescription(enum.StrEnum):
    AN_EXPIRED_AUTHORIZATION_CANNOT_BE_CAPTURED = "An expired authorization cannot be captured."

    def visit(self, an_expired_authorization_cannot_be_captured: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationexpiredDescription.AN_EXPIRED_AUTHORIZATION_CANNOT_BE_CAPTURED:
            return an_expired_authorization_cannot_be_captured()
