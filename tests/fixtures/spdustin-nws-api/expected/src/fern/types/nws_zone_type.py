

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NwsZoneType(enum.StrEnum):
    """
    The NWS zone type
    """

    LAND = "land"
    MARINE = "marine"
    FORECAST = "forecast"
    PUBLIC = "public"
    COASTAL = "coastal"
    OFFSHORE = "offshore"
    FIRE = "fire"
    COUNTY = "county"

    def visit(
        self,
        land: typing.Callable[[], T_Result],
        marine: typing.Callable[[], T_Result],
        forecast: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
        coastal: typing.Callable[[], T_Result],
        offshore: typing.Callable[[], T_Result],
        fire: typing.Callable[[], T_Result],
        county: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NwsZoneType.LAND:
            return land()
        if self is NwsZoneType.MARINE:
            return marine()
        if self is NwsZoneType.FORECAST:
            return forecast()
        if self is NwsZoneType.PUBLIC:
            return public()
        if self is NwsZoneType.COASTAL:
            return coastal()
        if self is NwsZoneType.OFFSHORE:
            return offshore()
        if self is NwsZoneType.FIRE:
            return fire()
        if self is NwsZoneType.COUNTY:
            return county()
