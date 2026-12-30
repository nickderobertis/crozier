

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11(enum.StrEnum):
    """
    Deprecated fields. Do NOT use.
    """

    NONE = "NONE"
    YEAR = "YEAR"
    YEAR_MONTH = "YEAR_MONTH"
    YEAR_MONTH_DAY = "YEAR_MONTH_DAY"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
        year_month: typing.Callable[[], T_Result],
        year_month_day: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11.NONE:
            return none()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11.YEAR:
            return year()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11.YEAR_MONTH:
            return year_month()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11.YEAR_MONTH_DAY:
            return year_month_day()
