

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeResolutionPropertiesMetadata(enum.StrEnum):
    """
    Encodes whether the datetime was phrased in a specific way, see enum above.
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
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.NO_METADATA:
            return no_metadata()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.HOLIDAY:
            return holiday()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.ORDINAL:
            return ordinal()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.WEEKEND:
            return weekend()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.DECADE:
            return decade()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.MONTH:
            return month()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.DAY_OF_WEEK:
            return day_of_week()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.YEAR_NUMBER:
            return year_number()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.MONTH_YEAR:
            return month_year()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.PERSONAL:
            return personal()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.SEASON:
            return season()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.WEE_HOURS_INFERRED:
            return wee_hours_inferred()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.PROACTIVE_DEFAULT_TIME:
            return proactive_default_time()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.PROACTIVE_DEFAULT_DATE:
            return proactive_default_date()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.PROACTIVE_DEFAULT_DATETIME:
            return proactive_default_datetime()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.HOUR_NUMBER:
            return hour_number()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.ASTRONOMICAL_EVENT:
            return astronomical_event()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMetadata.RECURRENT_UNKNOWN_FREQUENCY:
            return recurrent_unknown_frequency()
