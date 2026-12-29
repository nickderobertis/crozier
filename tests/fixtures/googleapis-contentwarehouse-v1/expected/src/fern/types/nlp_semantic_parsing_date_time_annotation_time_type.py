

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDateTimeAnnotationTimeType(enum.StrEnum):
    UNKNOWN_TIME_TYPE = "UNKNOWN_TIME_TYPE"
    MORNING = "MORNING"
    AFTERNOON = "AFTERNOON"
    EVENING = "EVENING"
    NIGHT = "NIGHT"

    def visit(
        self,
        unknown_time_type: typing.Callable[[], T_Result],
        morning: typing.Callable[[], T_Result],
        afternoon: typing.Callable[[], T_Result],
        evening: typing.Callable[[], T_Result],
        night: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDateTimeAnnotationTimeType.UNKNOWN_TIME_TYPE:
            return unknown_time_type()
        if self is NlpSemanticParsingDateTimeAnnotationTimeType.MORNING:
            return morning()
        if self is NlpSemanticParsingDateTimeAnnotationTimeType.AFTERNOON:
            return afternoon()
        if self is NlpSemanticParsingDateTimeAnnotationTimeType.EVENING:
            return evening()
        if self is NlpSemanticParsingDateTimeAnnotationTimeType.NIGHT:
            return night()
