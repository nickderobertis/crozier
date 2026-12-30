

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeSeason(enum.StrEnum):
    INVALID_SEASON = "INVALID_SEASON"
    SPRING = "SPRING"
    SUMMER = "SUMMER"
    FALL = "FALL"
    WINTER = "WINTER"
    EARLY_SPRING = "EARLY_SPRING"
    MID_SPRING = "MID_SPRING"
    LATE_SPRING = "LATE_SPRING"
    EARLY_SUMMER = "EARLY_SUMMER"
    MID_SUMMER = "MID_SUMMER"
    LATE_SUMMER = "LATE_SUMMER"
    EARLY_FALL = "EARLY_FALL"
    MID_FALL = "MID_FALL"
    LATE_FALL = "LATE_FALL"
    EARLY_WINTER = "EARLY_WINTER"
    MID_WINTER = "MID_WINTER"
    LATE_WINTER = "LATE_WINTER"

    def visit(
        self,
        invalid_season: typing.Callable[[], T_Result],
        spring: typing.Callable[[], T_Result],
        summer: typing.Callable[[], T_Result],
        fall: typing.Callable[[], T_Result],
        winter: typing.Callable[[], T_Result],
        early_spring: typing.Callable[[], T_Result],
        mid_spring: typing.Callable[[], T_Result],
        late_spring: typing.Callable[[], T_Result],
        early_summer: typing.Callable[[], T_Result],
        mid_summer: typing.Callable[[], T_Result],
        late_summer: typing.Callable[[], T_Result],
        early_fall: typing.Callable[[], T_Result],
        mid_fall: typing.Callable[[], T_Result],
        late_fall: typing.Callable[[], T_Result],
        early_winter: typing.Callable[[], T_Result],
        mid_winter: typing.Callable[[], T_Result],
        late_winter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.INVALID_SEASON:
            return invalid_season()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.SPRING:
            return spring()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.SUMMER:
            return summer()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.FALL:
            return fall()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.WINTER:
            return winter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.EARLY_SPRING:
            return early_spring()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.MID_SPRING:
            return mid_spring()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.LATE_SPRING:
            return late_spring()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.EARLY_SUMMER:
            return early_summer()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.MID_SUMMER:
            return mid_summer()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.LATE_SUMMER:
            return late_summer()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.EARLY_FALL:
            return early_fall()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.MID_FALL:
            return mid_fall()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.LATE_FALL:
            return late_fall()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.EARLY_WINTER:
            return early_winter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.MID_WINTER:
            return mid_winter()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeSeason.LATE_WINTER:
            return late_winter()
