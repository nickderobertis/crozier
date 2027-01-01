

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationKind(enum.StrEnum):
    INSTALL = "install"
    ENABLE = "enable"
    DISABLE = "disable"
    DELETE = "delete"
    UNKNOWN = "unknown"

    def visit(
        self,
        install: typing.Callable[[], T_Result],
        enable: typing.Callable[[], T_Result],
        disable: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationKind.INSTALL:
            return install()
        if self is NotificationKind.ENABLE:
            return enable()
        if self is NotificationKind.DISABLE:
            return disable()
        if self is NotificationKind.DELETE:
            return delete()
        if self is NotificationKind.UNKNOWN:
            return unknown()
