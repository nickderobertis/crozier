

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata(enum.StrEnum):
    """
    Can be used to tag relative datetime expressions with metadata information in the grammar.
    """

    NO_METADATA = "NO_METADATA"
    HOLIDAY = "HOLIDAY"
    ORDINAL = "ORDINAL"
    WEEKEND = "WEEKEND"
    DECADE = "DECADE"
    MONTH = "MONTH"
    DAY_OF_WEEK = "DAY_OF_WEEK"
    YEAR_NUMBER = "YEAR_NUMBER"
    MONTH_YEAR = "MONTH_YEAR"
    PERSONAL = "PERSONAL"
    SEASON = "SEASON"
    WEE_HOURS_INFERRED = "WEE_HOURS_INFERRED"
    PROACTIVE_DEFAULT_TIME = "PROACTIVE_DEFAULT_TIME"
    PROACTIVE_DEFAULT_DATE = "PROACTIVE_DEFAULT_DATE"
    PROACTIVE_DEFAULT_DATETIME = "PROACTIVE_DEFAULT_DATETIME"
    HOUR_NUMBER = "HOUR_NUMBER"
    ASTRONOMICAL_EVENT = "ASTRONOMICAL_EVENT"
    RECURRENT_UNKNOWN_FREQUENCY = "RECURRENT_UNKNOWN_FREQUENCY"

    def visit(
        self,
        no_metadata: typing.Callable[[], T_Result],
        holiday: typing.Callable[[], T_Result],
        ordinal: typing.Callable[[], T_Result],
        weekend: typing.Callable[[], T_Result],
        decade: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
        day_of_week: typing.Callable[[], T_Result],
        year_number: typing.Callable[[], T_Result],
        month_year: typing.Callable[[], T_Result],
        personal: typing.Callable[[], T_Result],
        season: typing.Callable[[], T_Result],
        wee_hours_inferred: typing.Callable[[], T_Result],
        proactive_default_time: typing.Callable[[], T_Result],
        proactive_default_date: typing.Callable[[], T_Result],
        proactive_default_datetime: typing.Callable[[], T_Result],
        hour_number: typing.Callable[[], T_Result],
        astronomical_event: typing.Callable[[], T_Result],
        recurrent_unknown_frequency: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.NO_METADATA:
            return no_metadata()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.HOLIDAY:
            return holiday()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.ORDINAL:
            return ordinal()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.WEEKEND:
            return weekend()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.DECADE:
            return decade()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.MONTH:
            return month()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.DAY_OF_WEEK:
            return day_of_week()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.YEAR_NUMBER:
            return year_number()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.MONTH_YEAR:
            return month_year()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.PERSONAL:
            return personal()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.SEASON:
            return season()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.WEE_HOURS_INFERRED:
            return wee_hours_inferred()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.PROACTIVE_DEFAULT_TIME:
            return proactive_default_time()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.PROACTIVE_DEFAULT_DATE:
            return proactive_default_date()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.PROACTIVE_DEFAULT_DATETIME:
            return proactive_default_datetime()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.HOUR_NUMBER:
            return hour_number()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.ASTRONOMICAL_EVENT:
            return astronomical_event()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeMetadata.RECURRENT_UNKNOWN_FREQUENCY:
            return recurrent_unknown_frequency()
