

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignUpObject(enum.StrEnum):
    SIGN_UP_ATTEMPT = "sign_up_attempt"

    def visit(self, sign_up_attempt: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignUpObject.SIGN_UP_ATTEMPT:
            return sign_up_attempt()
