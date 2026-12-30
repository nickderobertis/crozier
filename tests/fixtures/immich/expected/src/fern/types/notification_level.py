

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationLevel(enum.StrEnum):
    """
    Notification level
    """

    SUCCESS = "success"
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationLevel.SUCCESS:
            return success()
        if self is NotificationLevel.ERROR:
            return error()
        if self is NotificationLevel.WARNING:
            return warning()
        if self is NotificationLevel.INFO:
            return info()
