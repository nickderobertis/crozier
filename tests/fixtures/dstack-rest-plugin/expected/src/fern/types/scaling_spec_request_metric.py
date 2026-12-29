

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScalingSpecRequestMetric(enum.StrEnum):
    """
    The target metric to track. Currently, the only supported value is `rps` (meaning requests per second)
    """

    RPS = "rps"

    def visit(self, rps: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScalingSpecRequestMetric.RPS:
            return rps()
