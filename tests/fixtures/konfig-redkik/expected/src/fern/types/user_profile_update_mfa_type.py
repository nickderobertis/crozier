

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserProfileUpdateMfaType(enum.StrEnum):
    OTP = "OTP"
    EMAIL = "EMAIL"
    SMS = "SMS"

    def visit(
        self,
        otp: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        sms: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserProfileUpdateMfaType.OTP:
            return otp()
        if self is UserProfileUpdateMfaType.EMAIL:
            return email()
        if self is UserProfileUpdateMfaType.SMS:
            return sms()
