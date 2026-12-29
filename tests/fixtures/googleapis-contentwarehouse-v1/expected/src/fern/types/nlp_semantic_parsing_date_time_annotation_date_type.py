

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDateTimeAnnotationDateType(enum.StrEnum):
    UNKNOWN_DATE_TYPE = "UNKNOWN_DATE_TYPE"
    TODAY = "TODAY"
    TOMORROW = "TOMORROW"
    WEEKEND = "WEEKEND"
    WEEK = "WEEK"

    def visit(
        self,
        unknown_date_type: typing.Callable[[], T_Result],
        today: typing.Callable[[], T_Result],
        tomorrow: typing.Callable[[], T_Result],
        weekend: typing.Callable[[], T_Result],
        week: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDateTimeAnnotationDateType.UNKNOWN_DATE_TYPE:
            return unknown_date_type()
        if self is NlpSemanticParsingDateTimeAnnotationDateType.TODAY:
            return today()
        if self is NlpSemanticParsingDateTimeAnnotationDateType.TOMORROW:
            return tomorrow()
        if self is NlpSemanticParsingDateTimeAnnotationDateType.WEEKEND:
            return weekend()
        if self is NlpSemanticParsingDateTimeAnnotationDateType.WEEK:
            return week()
