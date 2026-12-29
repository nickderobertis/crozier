

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignupMode(enum.StrEnum):
    """
    Signup Mode to be used for sellers for third party integration.
    """

    VERIFY_WITH_PAYPAL = "VERIFY_WITH_PAYPAL"

    def visit(self, verify_with_paypal: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignupMode.VERIFY_WITH_PAYPAL:
            return verify_with_paypal()
