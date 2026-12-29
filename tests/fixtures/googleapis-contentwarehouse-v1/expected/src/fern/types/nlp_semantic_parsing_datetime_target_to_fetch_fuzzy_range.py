

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeTargetToFetchFuzzyRange(enum.StrEnum):
    NO_FUZZY_RANGE = "NO_FUZZY_RANGE"
    FUZZY_RANGE_MORNING = "FUZZY_RANGE_MORNING"
    FUZZY_RANGE_AFTERNOON = "FUZZY_RANGE_AFTERNOON"
    FUZZY_RANGE_EVENING = "FUZZY_RANGE_EVENING"
    FUZZY_RANGE_NIGHT = "FUZZY_RANGE_NIGHT"
    FUZZY_RANGE_EVE = "FUZZY_RANGE_EVE"
    FUZZY_RANGE_DAYTIME = "FUZZY_RANGE_DAYTIME"
    FUZZY_RANGE_DAWN = "FUZZY_RANGE_DAWN"
    FUZZY_RANGE_DUSK = "FUZZY_RANGE_DUSK"
    FUZZY_RANGE_NIGHTTIME = "FUZZY_RANGE_NIGHTTIME"
    FUZZY_RANGE_EARLY_MORNING = "FUZZY_RANGE_EARLY_MORNING"
    FUZZY_RANGE_MID_MORNING = "FUZZY_RANGE_MID_MORNING"
    FUZZY_RANGE_LATE_MORNING = "FUZZY_RANGE_LATE_MORNING"
    FUZZY_RANGE_EARLY_AFTERNOON = "FUZZY_RANGE_EARLY_AFTERNOON"
    FUZZY_RANGE_MID_AFTERNOON = "FUZZY_RANGE_MID_AFTERNOON"
    FUZZY_RANGE_LATE_AFTERNOON = "FUZZY_RANGE_LATE_AFTERNOON"
    FUZZY_RANGE_EARLY_EVENING = "FUZZY_RANGE_EARLY_EVENING"
    FUZZY_RANGE_MID_EVENING = "FUZZY_RANGE_MID_EVENING"
    FUZZY_RANGE_LATE_EVENING = "FUZZY_RANGE_LATE_EVENING"
    FUZZY_RANGE_LATE_NIGHT = "FUZZY_RANGE_LATE_NIGHT"
    DELETED11 = "DELETED_11"

    def visit(
        self,
        no_fuzzy_range: typing.Callable[[], T_Result],
        fuzzy_range_morning: typing.Callable[[], T_Result],
        fuzzy_range_afternoon: typing.Callable[[], T_Result],
        fuzzy_range_evening: typing.Callable[[], T_Result],
        fuzzy_range_night: typing.Callable[[], T_Result],
        fuzzy_range_eve: typing.Callable[[], T_Result],
        fuzzy_range_daytime: typing.Callable[[], T_Result],
        fuzzy_range_dawn: typing.Callable[[], T_Result],
        fuzzy_range_dusk: typing.Callable[[], T_Result],
        fuzzy_range_nighttime: typing.Callable[[], T_Result],
        fuzzy_range_early_morning: typing.Callable[[], T_Result],
        fuzzy_range_mid_morning: typing.Callable[[], T_Result],
        fuzzy_range_late_morning: typing.Callable[[], T_Result],
        fuzzy_range_early_afternoon: typing.Callable[[], T_Result],
        fuzzy_range_mid_afternoon: typing.Callable[[], T_Result],
        fuzzy_range_late_afternoon: typing.Callable[[], T_Result],
        fuzzy_range_early_evening: typing.Callable[[], T_Result],
        fuzzy_range_mid_evening: typing.Callable[[], T_Result],
        fuzzy_range_late_evening: typing.Callable[[], T_Result],
        fuzzy_range_late_night: typing.Callable[[], T_Result],
        deleted11: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.NO_FUZZY_RANGE:
            return no_fuzzy_range()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_MORNING:
            return fuzzy_range_morning()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_AFTERNOON:
            return fuzzy_range_afternoon()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_EVENING:
            return fuzzy_range_evening()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_NIGHT:
            return fuzzy_range_night()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_EVE:
            return fuzzy_range_eve()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_DAYTIME:
            return fuzzy_range_daytime()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_DAWN:
            return fuzzy_range_dawn()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_DUSK:
            return fuzzy_range_dusk()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_NIGHTTIME:
            return fuzzy_range_nighttime()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_EARLY_MORNING:
            return fuzzy_range_early_morning()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_MID_MORNING:
            return fuzzy_range_mid_morning()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_LATE_MORNING:
            return fuzzy_range_late_morning()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_EARLY_AFTERNOON:
            return fuzzy_range_early_afternoon()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_MID_AFTERNOON:
            return fuzzy_range_mid_afternoon()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_LATE_AFTERNOON:
            return fuzzy_range_late_afternoon()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_EARLY_EVENING:
            return fuzzy_range_early_evening()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_MID_EVENING:
            return fuzzy_range_mid_evening()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_LATE_EVENING:
            return fuzzy_range_late_evening()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.FUZZY_RANGE_LATE_NIGHT:
            return fuzzy_range_late_night()
        if self is NlpSemanticParsingDatetimeTargetToFetchFuzzyRange.DELETED11:
            return deleted11()
