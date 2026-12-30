

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextSurfaceItem(enum.StrEnum):
    UNKNOWN_SURFACE = "UNKNOWN_SURFACE"
    DESKTOP = "DESKTOP"
    ANDROID = "ANDROID"
    IOS = "IOS"
    MOBILE = "MOBILE"
    ANY = "ANY"

    def visit(
        self,
        unknown_surface: typing.Callable[[], T_Result],
        desktop: typing.Callable[[], T_Result],
        android: typing.Callable[[], T_Result],
        ios: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        any: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextSurfaceItem.UNKNOWN_SURFACE:
            return unknown_surface()
        if self is ContextSurfaceItem.DESKTOP:
            return desktop()
        if self is ContextSurfaceItem.ANDROID:
            return android()
        if self is ContextSurfaceItem.IOS:
            return ios()
        if self is ContextSurfaceItem.MOBILE:
            return mobile()
        if self is ContextSurfaceItem.ANY:
            return any()
