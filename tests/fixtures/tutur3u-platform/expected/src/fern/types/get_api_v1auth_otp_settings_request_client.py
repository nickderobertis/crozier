

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1AuthOtpSettingsRequestClient(enum.StrEnum):
    WEB = "web"
    MOBILE = "mobile"
    TULEARN = "tulearn"

    def visit(
        self,
        web: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        tulearn: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV1AuthOtpSettingsRequestClient.WEB:
            return web()
        if self is GetApiV1AuthOtpSettingsRequestClient.MOBILE:
            return mobile()
        if self is GetApiV1AuthOtpSettingsRequestClient.TULEARN:
            return tulearn()
