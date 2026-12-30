

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeviceLimitsColorizationModeItem(enum.StrEnum):
    LINEAR = "linear"
    HISTOGRAM = "histogram"

    def visit(self, linear: typing.Callable[[], T_Result], histogram: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeviceLimitsColorizationModeItem.LINEAR:
            return linear()
        if self is DeviceLimitsColorizationModeItem.HISTOGRAM:
            return histogram()
