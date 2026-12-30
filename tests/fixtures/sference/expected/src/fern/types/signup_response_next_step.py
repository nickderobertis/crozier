

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignupResponseNextStep(enum.StrEnum):
    VERIFY_EMAIL = "verify_email"
    LOGIN = "login"

    def visit(self, verify_email: typing.Callable[[], T_Result], login: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignupResponseNextStep.VERIFY_EMAIL:
            return verify_email()
        if self is SignupResponseNextStep.LOGIN:
            return login()
