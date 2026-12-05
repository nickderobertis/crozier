

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointWeatherValuesItemValueItemIntensity(enum.StrEnum):
    VERY_LIGHT = "very_light"
    LIGHT = "light"
    MODERATE = "moderate"
    HEAVY = "heavy"

    def visit(
        self,
        very_light: typing.Callable[[], T_Result],
        light: typing.Callable[[], T_Result],
        moderate: typing.Callable[[], T_Result],
        heavy: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GridpointWeatherValuesItemValueItemIntensity.VERY_LIGHT:
            return very_light()
        if self is GridpointWeatherValuesItemValueItemIntensity.LIGHT:
            return light()
        if self is GridpointWeatherValuesItemValueItemIntensity.MODERATE:
            return moderate()
        if self is GridpointWeatherValuesItemValueItemIntensity.HEAVY:
            return heavy()
