

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignInTokenObject(enum.StrEnum):
    SIGN_IN_TOKEN = "sign_in_token"

    def visit(self, sign_in_token: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignInTokenObject.SIGN_IN_TOKEN:
            return sign_in_token()
