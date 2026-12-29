

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventHookExecutedPropertiesOutcome(enum.StrEnum):
    SUCCESS = "success"
    ERROR = "error"
    SKIPPED = "skipped"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventHookExecutedPropertiesOutcome.SUCCESS:
            return success()
        if self is EventHookExecutedPropertiesOutcome.ERROR:
            return error()
        if self is EventHookExecutedPropertiesOutcome.SKIPPED:
            return skipped()
