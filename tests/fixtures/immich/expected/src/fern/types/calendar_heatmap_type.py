

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CalendarHeatmapType(enum.StrEnum):
    """
    Type of calendar heatmap
    """

    UPLOAD = "Upload"
    TAKEN = "Taken"

    def visit(self, upload: typing.Callable[[], T_Result], taken: typing.Callable[[], T_Result]) -> T_Result:
        if self is CalendarHeatmapType.UPLOAD:
            return upload()
        if self is CalendarHeatmapType.TAKEN:
            return taken()
