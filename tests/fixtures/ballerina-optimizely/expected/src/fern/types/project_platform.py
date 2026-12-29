

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectPlatform(enum.StrEnum):
    """
    The platform of the Project
    """

    WEB = "web"
    IOS = "ios"
    ANDROID = "android"
    CUSTOM = "custom"

    def visit(
        self,
        web: typing.Callable[[], T_Result],
        ios: typing.Callable[[], T_Result],
        android: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProjectPlatform.WEB:
            return web()
        if self is ProjectPlatform.IOS:
            return ios()
        if self is ProjectPlatform.ANDROID:
            return android()
        if self is ProjectPlatform.CUSTOM:
            return custom()
