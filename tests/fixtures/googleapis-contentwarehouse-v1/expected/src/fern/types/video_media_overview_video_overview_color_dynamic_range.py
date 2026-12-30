

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewVideoOverviewColorDynamicRange(enum.StrEnum):
    COLOR_DYNAMIC_RANGE_UNKNOWN = "COLOR_DYNAMIC_RANGE_UNKNOWN"
    COLOR_DYNAMIC_RANGE_STANDARD = "COLOR_DYNAMIC_RANGE_STANDARD"
    COLOR_DYNAMIC_RANGE_HIGH = "COLOR_DYNAMIC_RANGE_HIGH"

    def visit(
        self,
        color_dynamic_range_unknown: typing.Callable[[], T_Result],
        color_dynamic_range_standard: typing.Callable[[], T_Result],
        color_dynamic_range_high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewVideoOverviewColorDynamicRange.COLOR_DYNAMIC_RANGE_UNKNOWN:
            return color_dynamic_range_unknown()
        if self is VideoMediaOverviewVideoOverviewColorDynamicRange.COLOR_DYNAMIC_RANGE_STANDARD:
            return color_dynamic_range_standard()
        if self is VideoMediaOverviewVideoOverviewColorDynamicRange.COLOR_DYNAMIC_RANGE_HIGH:
            return color_dynamic_range_high()
