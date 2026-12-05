

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FineTuningJobEventType(enum.StrEnum):
    """
    The type of event.
    """

    MESSAGE = "message"
    METRICS = "metrics"

    def visit(self, message: typing.Callable[[], T_Result], metrics: typing.Callable[[], T_Result]) -> T_Result:
        if self is FineTuningJobEventType.MESSAGE:
            return message()
        if self is FineTuningJobEventType.METRICS:
            return metrics()
