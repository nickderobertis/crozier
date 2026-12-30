

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ToolCallStatusErrorClass(enum.StrEnum):
    INVALID_INPUT = "invalid_input"
    INVALID_PARAMETERS = "invalid_parameters"
    CONVERSION_FAILED = "conversion_failed"
    RUNTIME_UNAVAILABLE = "runtime_unavailable"
    TIMEOUT = "timeout"
    RESOURCE_LIMIT = "resource_limit"
    INTERNAL_ERROR = "internal_error"

    def visit(
        self,
        invalid_input: typing.Callable[[], T_Result],
        invalid_parameters: typing.Callable[[], T_Result],
        conversion_failed: typing.Callable[[], T_Result],
        runtime_unavailable: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
        resource_limit: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ToolCallStatusErrorClass.INVALID_INPUT:
            return invalid_input()
        if self is ToolCallStatusErrorClass.INVALID_PARAMETERS:
            return invalid_parameters()
        if self is ToolCallStatusErrorClass.CONVERSION_FAILED:
            return conversion_failed()
        if self is ToolCallStatusErrorClass.RUNTIME_UNAVAILABLE:
            return runtime_unavailable()
        if self is ToolCallStatusErrorClass.TIMEOUT:
            return timeout()
        if self is ToolCallStatusErrorClass.RESOURCE_LIMIT:
            return resource_limit()
        if self is ToolCallStatusErrorClass.INTERNAL_ERROR:
            return internal_error()
