

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OtpSettingsServerErrorError(enum.StrEnum):
    FAILED_TO_LOAD_OTP_SETTINGS = "Failed to load OTP settings"

    def visit(self, failed_to_load_otp_settings: typing.Callable[[], T_Result]) -> T_Result:
        if self is OtpSettingsServerErrorError.FAILED_TO_LOAD_OTP_SETTINGS:
            return failed_to_load_otp_settings()
