

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbedsPackagingServiceClientType(enum.StrEnum):
    """
    Type of Google API Console client.
    """

    ANDROID = "ANDROID"
    IOS = "IOS"

    def visit(self, android: typing.Callable[[], T_Result], ios: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmbedsPackagingServiceClientType.ANDROID:
            return android()
        if self is EmbedsPackagingServiceClientType.IOS:
            return ios()
