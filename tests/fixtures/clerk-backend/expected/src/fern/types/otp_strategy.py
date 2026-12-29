

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OtpStrategy(enum.StrEnum):
    PHONE_CODE = "phone_code"
    EMAIL_CODE = "email_code"
    RESET_PASSWORD_EMAIL_CODE = "reset_password_email_code"

    def visit(
        self,
        phone_code: typing.Callable[[], T_Result],
        email_code: typing.Callable[[], T_Result],
        reset_password_email_code: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OtpStrategy.PHONE_CODE:
            return phone_code()
        if self is OtpStrategy.EMAIL_CODE:
            return email_code()
        if self is OtpStrategy.RESET_PASSWORD_EMAIL_CODE:
            return reset_password_email_code()
