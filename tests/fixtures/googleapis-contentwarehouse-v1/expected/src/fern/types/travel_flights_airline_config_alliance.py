

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TravelFlightsAirlineConfigAlliance(enum.StrEnum):
    """
    STAR_ALLIANCE
    """

    UNKNOWN = "UNKNOWN"
    AIRUNION = "AIRUNION"
    ARAB_AIR_CARRIERS_ORGANIZATION = "ARAB_AIR_CARRIERS_ORGANIZATION"
    ARABESK_AIRLINE_ALLIANCE = "ARABESK_AIRLINE_ALLIANCE"
    CENTRAL_MOUNTAIN_AIR = "CENTRAL_MOUNTAIN_AIR"
    CONTINENTAL_AIRLINES = "CONTINENTAL_AIRLINES"
    EAGLE_AIR = "EAGLE_AIR"
    FEDEX_EXPRESS = "FEDEX_EXPRESS"
    GRUPO_TACA = "GRUPO_TACA"
    JAT_AIRWAYS = "JAT_AIRWAYS"
    LUFTHANSA_REGIONAL = "LUFTHANSA_REGIONAL"
    ONEWORLD = "ONEWORLD"
    QUALIFLYER = "QUALIFLYER"
    SIX = "SIX"
    SKYTEAM = "SKYTEAM"
    SKYTEAM_CARGO = "SKYTEAM_CARGO"
    STAR_ALLIANCE = "STAR_ALLIANCE"
    TUI_AIRLINES = "TUI_AIRLINES"
    WOW_ALLIANCE = "WOW_ALLIANCE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        airunion: typing.Callable[[], T_Result],
        arab_air_carriers_organization: typing.Callable[[], T_Result],
        arabesk_airline_alliance: typing.Callable[[], T_Result],
        central_mountain_air: typing.Callable[[], T_Result],
        continental_airlines: typing.Callable[[], T_Result],
        eagle_air: typing.Callable[[], T_Result],
        fedex_express: typing.Callable[[], T_Result],
        grupo_taca: typing.Callable[[], T_Result],
        jat_airways: typing.Callable[[], T_Result],
        lufthansa_regional: typing.Callable[[], T_Result],
        oneworld: typing.Callable[[], T_Result],
        qualiflyer: typing.Callable[[], T_Result],
        six: typing.Callable[[], T_Result],
        skyteam: typing.Callable[[], T_Result],
        skyteam_cargo: typing.Callable[[], T_Result],
        star_alliance: typing.Callable[[], T_Result],
        tui_airlines: typing.Callable[[], T_Result],
        wow_alliance: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TravelFlightsAirlineConfigAlliance.UNKNOWN:
            return unknown()
        if self is TravelFlightsAirlineConfigAlliance.AIRUNION:
            return airunion()
        if self is TravelFlightsAirlineConfigAlliance.ARAB_AIR_CARRIERS_ORGANIZATION:
            return arab_air_carriers_organization()
        if self is TravelFlightsAirlineConfigAlliance.ARABESK_AIRLINE_ALLIANCE:
            return arabesk_airline_alliance()
        if self is TravelFlightsAirlineConfigAlliance.CENTRAL_MOUNTAIN_AIR:
            return central_mountain_air()
        if self is TravelFlightsAirlineConfigAlliance.CONTINENTAL_AIRLINES:
            return continental_airlines()
        if self is TravelFlightsAirlineConfigAlliance.EAGLE_AIR:
            return eagle_air()
        if self is TravelFlightsAirlineConfigAlliance.FEDEX_EXPRESS:
            return fedex_express()
        if self is TravelFlightsAirlineConfigAlliance.GRUPO_TACA:
            return grupo_taca()
        if self is TravelFlightsAirlineConfigAlliance.JAT_AIRWAYS:
            return jat_airways()
        if self is TravelFlightsAirlineConfigAlliance.LUFTHANSA_REGIONAL:
            return lufthansa_regional()
        if self is TravelFlightsAirlineConfigAlliance.ONEWORLD:
            return oneworld()
        if self is TravelFlightsAirlineConfigAlliance.QUALIFLYER:
            return qualiflyer()
        if self is TravelFlightsAirlineConfigAlliance.SIX:
            return six()
        if self is TravelFlightsAirlineConfigAlliance.SKYTEAM:
            return skyteam()
        if self is TravelFlightsAirlineConfigAlliance.SKYTEAM_CARGO:
            return skyteam_cargo()
        if self is TravelFlightsAirlineConfigAlliance.STAR_ALLIANCE:
            return star_alliance()
        if self is TravelFlightsAirlineConfigAlliance.TUI_AIRLINES:
            return tui_airlines()
        if self is TravelFlightsAirlineConfigAlliance.WOW_ALLIANCE:
            return wow_alliance()
