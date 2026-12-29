

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeHolidayNonFixed(enum.StrEnum):
    """
    There are 3 types of holidays supported by the datetime subgrammar: 1) NonFixedHolidayEnum: e.g., "easter", "chinese new year". 2) FetchedRelativeDateTime: e.g., "Thanksgiving" => [4th Thursday of November] 3) HolidayByMonthDay: e.g., "xmas" => [December 25] Each holiday of the first type is resolved by a C++ function; the 2nd and 3rd type of holidays are mapped to AbsoluteDateTime and FetchedRelativeDateTime, respectively, in grammar and are not needed to be represented in proto.
    """

    UNKNOWN_NON_FIXED_HOLIDAY = "UNKNOWN_NON_FIXED_HOLIDAY"
    EASTER = "EASTER"
    CHINESE_NEW_YEAR = "CHINESE_NEW_YEAR"
    ORTHODOX_EASTER = "ORTHODOX_EASTER"
    MARDI_GRAS = "MARDI_GRAS"
    ASH_WEDNESDAY = "ASH_WEDNESDAY"
    GOOD_FRIDAY = "GOOD_FRIDAY"
    EASTER_MONDAY = "EASTER_MONDAY"
    PENTECOST = "PENTECOST"
    CORPUS_CRISTI = "CORPUS_CRISTI"
    WHIT_MONDAY = "WHIT_MONDAY"
    PALM_SUNDAY = "PALM_SUNDAY"
    MAUNDY_THURSDAY = "MAUNDY_THURSDAY"
    ASCENSION_DAY = "ASCENSION_DAY"
    GREAT_PRAYER_DAY = "GREAT_PRAYER_DAY"
    HOLY_SATURDAY = "HOLY_SATURDAY"
    PENTECOST_EVE = "PENTECOST_EVE"
    MOTHERING_SUNDAY = "MOTHERING_SUNDAY"

    def visit(
        self,
        unknown_non_fixed_holiday: typing.Callable[[], T_Result],
        easter: typing.Callable[[], T_Result],
        chinese_new_year: typing.Callable[[], T_Result],
        orthodox_easter: typing.Callable[[], T_Result],
        mardi_gras: typing.Callable[[], T_Result],
        ash_wednesday: typing.Callable[[], T_Result],
        good_friday: typing.Callable[[], T_Result],
        easter_monday: typing.Callable[[], T_Result],
        pentecost: typing.Callable[[], T_Result],
        corpus_cristi: typing.Callable[[], T_Result],
        whit_monday: typing.Callable[[], T_Result],
        palm_sunday: typing.Callable[[], T_Result],
        maundy_thursday: typing.Callable[[], T_Result],
        ascension_day: typing.Callable[[], T_Result],
        great_prayer_day: typing.Callable[[], T_Result],
        holy_saturday: typing.Callable[[], T_Result],
        pentecost_eve: typing.Callable[[], T_Result],
        mothering_sunday: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.UNKNOWN_NON_FIXED_HOLIDAY:
            return unknown_non_fixed_holiday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.EASTER:
            return easter()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.CHINESE_NEW_YEAR:
            return chinese_new_year()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.ORTHODOX_EASTER:
            return orthodox_easter()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.MARDI_GRAS:
            return mardi_gras()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.ASH_WEDNESDAY:
            return ash_wednesday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.GOOD_FRIDAY:
            return good_friday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.EASTER_MONDAY:
            return easter_monday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.PENTECOST:
            return pentecost()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.CORPUS_CRISTI:
            return corpus_cristi()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.WHIT_MONDAY:
            return whit_monday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.PALM_SUNDAY:
            return palm_sunday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.MAUNDY_THURSDAY:
            return maundy_thursday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.ASCENSION_DAY:
            return ascension_day()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.GREAT_PRAYER_DAY:
            return great_prayer_day()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.HOLY_SATURDAY:
            return holy_saturday()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.PENTECOST_EVE:
            return pentecost_eve()
        if self is NlpSemanticParsingDatetimeHolidayNonFixed.MOTHERING_SUNDAY:
            return mothering_sunday()
