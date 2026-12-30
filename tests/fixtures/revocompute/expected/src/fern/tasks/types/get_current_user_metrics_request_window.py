

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetCurrentUserMetricsRequestWindow(enum.StrEnum):
    SEVEN_D = "7d"
    THIRTY_D = "30d"
    NINETY_D = "90d"
    QUARTER = "quarter"

    def visit(
        self,
        seven_d: typing.Callable[[], T_Result],
        thirty_d: typing.Callable[[], T_Result],
        ninety_d: typing.Callable[[], T_Result],
        quarter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetCurrentUserMetricsRequestWindow.SEVEN_D:
            return seven_d()
        if self is GetCurrentUserMetricsRequestWindow.THIRTY_D:
            return thirty_d()
        if self is GetCurrentUserMetricsRequestWindow.NINETY_D:
            return ninety_d()
        if self is GetCurrentUserMetricsRequestWindow.QUARTER:
            return quarter()
