

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SegmentKind(enum.StrEnum):
    FLIGHT = "flight"
    HIKE = "hike"
    WALKING = "walking"
    DRIVING = "driving"

    def visit(
        self,
        flight: typing.Callable[[], T_Result],
        hike: typing.Callable[[], T_Result],
        walking: typing.Callable[[], T_Result],
        driving: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SegmentKind.FLIGHT:
            return flight()
        if self is SegmentKind.HIKE:
            return hike()
        if self is SegmentKind.WALKING:
            return walking()
        if self is SegmentKind.DRIVING:
            return driving()
