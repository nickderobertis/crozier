

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1AuthOtpSettingsRequestPlatform(enum.StrEnum):
    IOS = "ios"
    ANDROID = "android"

    def visit(self, ios: typing.Callable[[], T_Result], android: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApiV1AuthOtpSettingsRequestPlatform.IOS:
            return ios()
        if self is GetApiV1AuthOtpSettingsRequestPlatform.ANDROID:
            return android()
