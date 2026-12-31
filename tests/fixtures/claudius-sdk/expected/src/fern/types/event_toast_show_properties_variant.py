

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventToastShowPropertiesVariant(enum.StrEnum):
    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    ERROR = "error"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventToastShowPropertiesVariant.INFO:
            return info()
        if self is EventToastShowPropertiesVariant.SUCCESS:
            return success()
        if self is EventToastShowPropertiesVariant.WARNING:
            return warning()
        if self is EventToastShowPropertiesVariant.ERROR:
            return error()
