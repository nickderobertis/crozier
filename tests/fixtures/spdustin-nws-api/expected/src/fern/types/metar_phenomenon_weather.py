

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetarPhenomenonWeather(enum.StrEnum):
    FOG_MIST = "fog_mist"
    DUST_STORM = "dust_storm"
    DUST = "dust"
    DRIZZLE = "drizzle"
    FUNNEL_CLOUD = "funnel_cloud"
    FOG = "fog"
    SMOKE = "smoke"
    HAIL = "hail"
    SNOW_PELLETS = "snow_pellets"
    HAZE = "haze"
    ICE_CRYSTALS = "ice_crystals"
    ICE_PELLETS = "ice_pellets"
    DUST_WHIRLS = "dust_whirls"
    SPRAY = "spray"
    RAIN = "rain"
    SAND = "sand"
    SNOW_GRAINS = "snow_grains"
    SNOW = "snow"
    SQUALLS = "squalls"
    SAND_STORM = "sand_storm"
    THUNDERSTORMS = "thunderstorms"
    UNKNOWN = "unknown"
    VOLCANIC_ASH = "volcanic_ash"

    def visit(
        self,
        fog_mist: typing.Callable[[], T_Result],
        dust_storm: typing.Callable[[], T_Result],
        dust: typing.Callable[[], T_Result],
        drizzle: typing.Callable[[], T_Result],
        funnel_cloud: typing.Callable[[], T_Result],
        fog: typing.Callable[[], T_Result],
        smoke: typing.Callable[[], T_Result],
        hail: typing.Callable[[], T_Result],
        snow_pellets: typing.Callable[[], T_Result],
        haze: typing.Callable[[], T_Result],
        ice_crystals: typing.Callable[[], T_Result],
        ice_pellets: typing.Callable[[], T_Result],
        dust_whirls: typing.Callable[[], T_Result],
        spray: typing.Callable[[], T_Result],
        rain: typing.Callable[[], T_Result],
        sand: typing.Callable[[], T_Result],
        snow_grains: typing.Callable[[], T_Result],
        snow: typing.Callable[[], T_Result],
        squalls: typing.Callable[[], T_Result],
        sand_storm: typing.Callable[[], T_Result],
        thunderstorms: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        volcanic_ash: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetarPhenomenonWeather.FOG_MIST:
            return fog_mist()
        if self is MetarPhenomenonWeather.DUST_STORM:
            return dust_storm()
        if self is MetarPhenomenonWeather.DUST:
            return dust()
        if self is MetarPhenomenonWeather.DRIZZLE:
            return drizzle()
        if self is MetarPhenomenonWeather.FUNNEL_CLOUD:
            return funnel_cloud()
        if self is MetarPhenomenonWeather.FOG:
            return fog()
        if self is MetarPhenomenonWeather.SMOKE:
            return smoke()
        if self is MetarPhenomenonWeather.HAIL:
            return hail()
        if self is MetarPhenomenonWeather.SNOW_PELLETS:
            return snow_pellets()
        if self is MetarPhenomenonWeather.HAZE:
            return haze()
        if self is MetarPhenomenonWeather.ICE_CRYSTALS:
            return ice_crystals()
        if self is MetarPhenomenonWeather.ICE_PELLETS:
            return ice_pellets()
        if self is MetarPhenomenonWeather.DUST_WHIRLS:
            return dust_whirls()
        if self is MetarPhenomenonWeather.SPRAY:
            return spray()
        if self is MetarPhenomenonWeather.RAIN:
            return rain()
        if self is MetarPhenomenonWeather.SAND:
            return sand()
        if self is MetarPhenomenonWeather.SNOW_GRAINS:
            return snow_grains()
        if self is MetarPhenomenonWeather.SNOW:
            return snow()
        if self is MetarPhenomenonWeather.SQUALLS:
            return squalls()
        if self is MetarPhenomenonWeather.SAND_STORM:
            return sand_storm()
        if self is MetarPhenomenonWeather.THUNDERSTORMS:
            return thunderstorms()
        if self is MetarPhenomenonWeather.UNKNOWN:
            return unknown()
        if self is MetarPhenomenonWeather.VOLCANIC_ASH:
            return volcanic_ash()
