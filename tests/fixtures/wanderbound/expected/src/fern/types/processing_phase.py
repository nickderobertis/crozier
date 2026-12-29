

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessingPhase(enum.StrEnum):
    ELEVATIONS = "elevations"
    WEATHER = "weather"
    LAYOUTS = "layouts"
    SEGMENTS = "segments"

    def visit(
        self,
        elevations: typing.Callable[[], T_Result],
        weather: typing.Callable[[], T_Result],
        layouts: typing.Callable[[], T_Result],
        segments: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProcessingPhase.ELEVATIONS:
            return elevations()
        if self is ProcessingPhase.WEATHER:
            return weather()
        if self is ProcessingPhase.LAYOUTS:
            return layouts()
        if self is ProcessingPhase.SEGMENTS:
            return segments()
