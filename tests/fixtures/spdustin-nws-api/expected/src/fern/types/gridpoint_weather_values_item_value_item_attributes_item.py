

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointWeatherValuesItemValueItemAttributesItem(enum.StrEnum):
    DAMAGING_WIND = "damaging_wind"
    DRY_THUNDERSTORMS = "dry_thunderstorms"
    FLOODING = "flooding"
    GUSTY_WIND = "gusty_wind"
    HEAVY_RAIN = "heavy_rain"
    LARGE_HAIL = "large_hail"
    SMALL_HAIL = "small_hail"
    TORNADOES = "tornadoes"

    def visit(
        self,
        damaging_wind: typing.Callable[[], T_Result],
        dry_thunderstorms: typing.Callable[[], T_Result],
        flooding: typing.Callable[[], T_Result],
        gusty_wind: typing.Callable[[], T_Result],
        heavy_rain: typing.Callable[[], T_Result],
        large_hail: typing.Callable[[], T_Result],
        small_hail: typing.Callable[[], T_Result],
        tornadoes: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GridpointWeatherValuesItemValueItemAttributesItem.DAMAGING_WIND:
            return damaging_wind()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.DRY_THUNDERSTORMS:
            return dry_thunderstorms()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.FLOODING:
            return flooding()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.GUSTY_WIND:
            return gusty_wind()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.HEAVY_RAIN:
            return heavy_rain()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.LARGE_HAIL:
            return large_hail()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.SMALL_HAIL:
            return small_hail()
        if self is GridpointWeatherValuesItemValueItemAttributesItem.TORNADOES:
            return tornadoes()
