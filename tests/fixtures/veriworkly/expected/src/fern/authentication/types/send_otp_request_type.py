

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SendOtpRequestType(enum.StrEnum):
    """
    Required. Use `sign-in` for the login flow — that is what the VeriWorkly
    dashboard sends.
    """

    SIGN_IN = "sign-in"
    EMAIL_VERIFICATION = "email-verification"
    FORGET_PASSWORD = "forget-password"

    def visit(
        self,
        sign_in: typing.Callable[[], T_Result],
        email_verification: typing.Callable[[], T_Result],
        forget_password: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SendOtpRequestType.SIGN_IN:
            return sign_in()
        if self is SendOtpRequestType.EMAIL_VERIFICATION:
            return email_verification()
        if self is SendOtpRequestType.FORGET_PASSWORD:
            return forget_password()
