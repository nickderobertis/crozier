

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GridpointWeatherValuesItemValueItemWeather(enum.StrEnum):
    BLOWING_DUST = "blowing_dust"
    BLOWING_SAND = "blowing_sand"
    BLOWING_SNOW = "blowing_snow"
    DRIZZLE = "drizzle"
    FOG = "fog"
    FREEZING_FOG = "freezing_fog"
    FREEZING_DRIZZLE = "freezing_drizzle"
    FREEZING_RAIN = "freezing_rain"
    FREEZING_SPRAY = "freezing_spray"
    FROST = "frost"
    HAIL = "hail"
    HAZE = "haze"
    ICE_CRYSTALS = "ice_crystals"
    ICE_FOG = "ice_fog"
    RAIN = "rain"
    RAIN_SHOWERS = "rain_showers"
    SLEET = "sleet"
    SMOKE = "smoke"
    SNOW = "snow"
    SNOW_SHOWERS = "snow_showers"
    THUNDERSTORMS = "thunderstorms"
    VOLCANIC_ASH = "volcanic_ash"
    WATER_SPOUTS = "water_spouts"

    def visit(
        self,
        blowing_dust: typing.Callable[[], T_Result],
        blowing_sand: typing.Callable[[], T_Result],
        blowing_snow: typing.Callable[[], T_Result],
        drizzle: typing.Callable[[], T_Result],
        fog: typing.Callable[[], T_Result],
        freezing_fog: typing.Callable[[], T_Result],
        freezing_drizzle: typing.Callable[[], T_Result],
        freezing_rain: typing.Callable[[], T_Result],
        freezing_spray: typing.Callable[[], T_Result],
        frost: typing.Callable[[], T_Result],
        hail: typing.Callable[[], T_Result],
        haze: typing.Callable[[], T_Result],
        ice_crystals: typing.Callable[[], T_Result],
        ice_fog: typing.Callable[[], T_Result],
        rain: typing.Callable[[], T_Result],
        rain_showers: typing.Callable[[], T_Result],
        sleet: typing.Callable[[], T_Result],
        smoke: typing.Callable[[], T_Result],
        snow: typing.Callable[[], T_Result],
        snow_showers: typing.Callable[[], T_Result],
        thunderstorms: typing.Callable[[], T_Result],
        volcanic_ash: typing.Callable[[], T_Result],
        water_spouts: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GridpointWeatherValuesItemValueItemWeather.BLOWING_DUST:
            return blowing_dust()
        if self is GridpointWeatherValuesItemValueItemWeather.BLOWING_SAND:
            return blowing_sand()
        if self is GridpointWeatherValuesItemValueItemWeather.BLOWING_SNOW:
            return blowing_snow()
        if self is GridpointWeatherValuesItemValueItemWeather.DRIZZLE:
            return drizzle()
        if self is GridpointWeatherValuesItemValueItemWeather.FOG:
            return fog()
        if self is GridpointWeatherValuesItemValueItemWeather.FREEZING_FOG:
            return freezing_fog()
        if self is GridpointWeatherValuesItemValueItemWeather.FREEZING_DRIZZLE:
            return freezing_drizzle()
        if self is GridpointWeatherValuesItemValueItemWeather.FREEZING_RAIN:
            return freezing_rain()
        if self is GridpointWeatherValuesItemValueItemWeather.FREEZING_SPRAY:
            return freezing_spray()
        if self is GridpointWeatherValuesItemValueItemWeather.FROST:
            return frost()
        if self is GridpointWeatherValuesItemValueItemWeather.HAIL:
            return hail()
        if self is GridpointWeatherValuesItemValueItemWeather.HAZE:
            return haze()
        if self is GridpointWeatherValuesItemValueItemWeather.ICE_CRYSTALS:
            return ice_crystals()
        if self is GridpointWeatherValuesItemValueItemWeather.ICE_FOG:
            return ice_fog()
        if self is GridpointWeatherValuesItemValueItemWeather.RAIN:
            return rain()
        if self is GridpointWeatherValuesItemValueItemWeather.RAIN_SHOWERS:
            return rain_showers()
        if self is GridpointWeatherValuesItemValueItemWeather.SLEET:
            return sleet()
        if self is GridpointWeatherValuesItemValueItemWeather.SMOKE:
            return smoke()
        if self is GridpointWeatherValuesItemValueItemWeather.SNOW:
            return snow()
        if self is GridpointWeatherValuesItemValueItemWeather.SNOW_SHOWERS:
            return snow_showers()
        if self is GridpointWeatherValuesItemValueItemWeather.THUNDERSTORMS:
            return thunderstorms()
        if self is GridpointWeatherValuesItemValueItemWeather.VOLCANIC_ASH:
            return volcanic_ash()
        if self is GridpointWeatherValuesItemValueItemWeather.WATER_SPOUTS:
            return water_spouts()
