

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MobileOperatingSystem(enum.StrEnum):
    """
    The operating system for the asset.
    """

    IOS = "ios"
    ANDROID = "android"

    def visit(self, ios: typing.Callable[[], T_Result], android: typing.Callable[[], T_Result]) -> T_Result:
        if self is MobileOperatingSystem.IOS:
            return ios()
        if self is MobileOperatingSystem.ANDROID:
            return android()
