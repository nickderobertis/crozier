

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationType(enum.StrEnum):
    """
    Notification types.
    """

    SUCCESS = "success"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationType.SUCCESS:
            return success()
        if self is NotificationType.INFO:
            return info()
        if self is NotificationType.WARNING:
            return warning()
        if self is NotificationType.ERROR:
            return error()
