

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventMetricsToolCallPropertiesToolCallStatus(enum.StrEnum):
    SUCCESS = "success"
    ERROR = "error"
    CANCELLED = "cancelled"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventMetricsToolCallPropertiesToolCallStatus.SUCCESS:
            return success()
        if self is EventMetricsToolCallPropertiesToolCallStatus.ERROR:
            return error()
        if self is EventMetricsToolCallPropertiesToolCallStatus.CANCELLED:
            return cancelled()
