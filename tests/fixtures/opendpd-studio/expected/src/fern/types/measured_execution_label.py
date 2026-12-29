

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasuredExecutionLabel(enum.StrEnum):
    MEASURED_EXECUTION_TIME = "measured_execution_time"

    def visit(self, measured_execution_time: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasuredExecutionLabel.MEASURED_EXECUTION_TIME:
            return measured_execution_time()
