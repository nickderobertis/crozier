

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday(enum.StrEnum):
    """
    The |weekday| field is populated to indicate that a day-of-the-week is explicitly mentioned in an absolute date utterance, such as [Tuesday, July 6th, 2021]. Note that when a day-of-the-week is included in other, non-absolute-date expressions, such as [on Tuesday], then this this field is not populated (and in fact an AbsoluteDateTime is not used at all.) Note: This field is populated only when the original expression contains a day-of-the-week. It is not populated by the grounding library to indicate that the date happens to be a Tuesday. Examples: * "Tuesday, July 6th 2021" --> the day of the week is part of an absolute date expression, so this field is populated: point { year: 2021 month: JULY day: 6 weekday: TUESDAY } * "on Tuesday" --> the day of the week is not part of an absolute date expression, so it is interpreted as a relative datetime: relative { fetched { target { weekday: TUESDAY } } }
    """

    NO_DAY_OF_WEEK = "NO_DAY_OF_WEEK"
    SUNDAY = "SUNDAY"
    MONDAY = "MONDAY"
    TUESDAY = "TUESDAY"
    WEDNESDAY = "WEDNESDAY"
    THURSDAY = "THURSDAY"
    FRIDAY = "FRIDAY"
    SATURDAY = "SATURDAY"
    WEEKEND = "WEEKEND"

    def visit(
        self,
        no_day_of_week: typing.Callable[[], T_Result],
        sunday: typing.Callable[[], T_Result],
        monday: typing.Callable[[], T_Result],
        tuesday: typing.Callable[[], T_Result],
        wednesday: typing.Callable[[], T_Result],
        thursday: typing.Callable[[], T_Result],
        friday: typing.Callable[[], T_Result],
        saturday: typing.Callable[[], T_Result],
        weekend: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.NO_DAY_OF_WEEK:
            return no_day_of_week()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.SUNDAY:
            return sunday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.MONDAY:
            return monday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.TUESDAY:
            return tuesday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.WEDNESDAY:
            return wednesday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.THURSDAY:
            return thursday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.FRIDAY:
            return friday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.SATURDAY:
            return saturday()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday.WEEKEND:
            return weekend()
