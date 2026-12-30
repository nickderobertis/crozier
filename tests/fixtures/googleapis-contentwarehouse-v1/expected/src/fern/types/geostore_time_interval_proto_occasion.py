

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTimeIntervalProtoOccasion(enum.StrEnum):
    """
    clang-format on
    """

    OCCASION_SEASON = "OCCASION_SEASON"
    OCCASION_SEASON_WINTER = "OCCASION_SEASON_WINTER"
    OCCASION_SEASON_SUMMER = "OCCASION_SEASON_SUMMER"
    OCCASION_DAYS = "OCCASION_DAYS"
    OCCASION_DAYS_SCHOOL = "OCCASION_DAYS_SCHOOL"
    OCCASION_DAYS_HOLIDAY = "OCCASION_DAYS_HOLIDAY"
    OCCASION_DAYS_PRE_HOLIDAY = "OCCASION_DAYS_PRE_HOLIDAY"
    OCCASION_HOURS = "OCCASION_HOURS"
    OCCASION_HOURS_PEAK = "OCCASION_HOURS_PEAK"
    OCCASION_HOURS_SCHOOL = "OCCASION_HOURS_SCHOOL"
    OCCASION_HOURS_MARKET = "OCCASION_HOURS_MARKET"
    OCCASION_HOURS_BUSINESS = "OCCASION_HOURS_BUSINESS"
    OCCASION_HOURS_DUSK_TO_DAWN = "OCCASION_HOURS_DUSK_TO_DAWN"
    OCCASION_HOURS_HIGH_TIDE = "OCCASION_HOURS_HIGH_TIDE"
    OCCASION_CONDITIONS = "OCCASION_CONDITIONS"
    OCCASION_CONDITIONS_HIGH_WATER = "OCCASION_CONDITIONS_HIGH_WATER"
    OCCASION_CONDITIONS_ADVERSE = "OCCASION_CONDITIONS_ADVERSE"
    OCCASION_CONDITIONS_ADVERSE_RAIN = "OCCASION_CONDITIONS_ADVERSE_RAIN"
    OCCASION_CONDITIONS_ADVERSE_WET = "OCCASION_CONDITIONS_ADVERSE_WET"
    OCCASION_CONDITIONS_ADVERSE_FOG = "OCCASION_CONDITIONS_ADVERSE_FOG"
    OCCASION_CONDITIONS_WINTERY = "OCCASION_CONDITIONS_WINTERY"
    OCCASION_CONDITIONS_WINTERY_AVALANCHE = "OCCASION_CONDITIONS_WINTERY_AVALANCHE"
    OCCASION_CONDITIONS_WINTERY_SNOW = "OCCASION_CONDITIONS_WINTERY_SNOW"
    OCCASION_CONDITIONS_WINTERY_ICE = "OCCASION_CONDITIONS_WINTERY_ICE"
    OCCASION_CONDITIONS_EVENT = "OCCASION_CONDITIONS_EVENT"
    OCCASION_CONDITIONS_POLLUTION = "OCCASION_CONDITIONS_POLLUTION"
    OCCASION_CONDITIONS_LOW_WATER = "OCCASION_CONDITIONS_LOW_WATER"
    OCCASION_UNDEFINED = "OCCASION_UNDEFINED"
    OCCASION_UNDEFINED_REGULAR = "OCCASION_UNDEFINED_REGULAR"
    OCCASION_UNDEFINED_SELDOM = "OCCASION_UNDEFINED_SELDOM"

    def visit(
        self,
        occasion_season: typing.Callable[[], T_Result],
        occasion_season_winter: typing.Callable[[], T_Result],
        occasion_season_summer: typing.Callable[[], T_Result],
        occasion_days: typing.Callable[[], T_Result],
        occasion_days_school: typing.Callable[[], T_Result],
        occasion_days_holiday: typing.Callable[[], T_Result],
        occasion_days_pre_holiday: typing.Callable[[], T_Result],
        occasion_hours: typing.Callable[[], T_Result],
        occasion_hours_peak: typing.Callable[[], T_Result],
        occasion_hours_school: typing.Callable[[], T_Result],
        occasion_hours_market: typing.Callable[[], T_Result],
        occasion_hours_business: typing.Callable[[], T_Result],
        occasion_hours_dusk_to_dawn: typing.Callable[[], T_Result],
        occasion_hours_high_tide: typing.Callable[[], T_Result],
        occasion_conditions: typing.Callable[[], T_Result],
        occasion_conditions_high_water: typing.Callable[[], T_Result],
        occasion_conditions_adverse: typing.Callable[[], T_Result],
        occasion_conditions_adverse_rain: typing.Callable[[], T_Result],
        occasion_conditions_adverse_wet: typing.Callable[[], T_Result],
        occasion_conditions_adverse_fog: typing.Callable[[], T_Result],
        occasion_conditions_wintery: typing.Callable[[], T_Result],
        occasion_conditions_wintery_avalanche: typing.Callable[[], T_Result],
        occasion_conditions_wintery_snow: typing.Callable[[], T_Result],
        occasion_conditions_wintery_ice: typing.Callable[[], T_Result],
        occasion_conditions_event: typing.Callable[[], T_Result],
        occasion_conditions_pollution: typing.Callable[[], T_Result],
        occasion_conditions_low_water: typing.Callable[[], T_Result],
        occasion_undefined: typing.Callable[[], T_Result],
        occasion_undefined_regular: typing.Callable[[], T_Result],
        occasion_undefined_seldom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_SEASON:
            return occasion_season()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_SEASON_WINTER:
            return occasion_season_winter()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_SEASON_SUMMER:
            return occasion_season_summer()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_DAYS:
            return occasion_days()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_DAYS_SCHOOL:
            return occasion_days_school()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_DAYS_HOLIDAY:
            return occasion_days_holiday()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_DAYS_PRE_HOLIDAY:
            return occasion_days_pre_holiday()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS:
            return occasion_hours()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS_PEAK:
            return occasion_hours_peak()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS_SCHOOL:
            return occasion_hours_school()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS_MARKET:
            return occasion_hours_market()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS_BUSINESS:
            return occasion_hours_business()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS_DUSK_TO_DAWN:
            return occasion_hours_dusk_to_dawn()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_HOURS_HIGH_TIDE:
            return occasion_hours_high_tide()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS:
            return occasion_conditions()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_HIGH_WATER:
            return occasion_conditions_high_water()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_ADVERSE:
            return occasion_conditions_adverse()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_ADVERSE_RAIN:
            return occasion_conditions_adverse_rain()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_ADVERSE_WET:
            return occasion_conditions_adverse_wet()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_ADVERSE_FOG:
            return occasion_conditions_adverse_fog()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_WINTERY:
            return occasion_conditions_wintery()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_WINTERY_AVALANCHE:
            return occasion_conditions_wintery_avalanche()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_WINTERY_SNOW:
            return occasion_conditions_wintery_snow()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_WINTERY_ICE:
            return occasion_conditions_wintery_ice()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_EVENT:
            return occasion_conditions_event()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_POLLUTION:
            return occasion_conditions_pollution()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_CONDITIONS_LOW_WATER:
            return occasion_conditions_low_water()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_UNDEFINED:
            return occasion_undefined()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_UNDEFINED_REGULAR:
            return occasion_undefined_regular()
        if self is GeostoreTimeIntervalProtoOccasion.OCCASION_UNDEFINED_SELDOM:
            return occasion_undefined_seldom()
