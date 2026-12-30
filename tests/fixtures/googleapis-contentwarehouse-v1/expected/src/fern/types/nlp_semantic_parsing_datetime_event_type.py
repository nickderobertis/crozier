

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeEventType(enum.StrEnum):
    INVALID_EVENT = "INVALID_EVENT"
    ASTRONOMICAL_EVENT = "ASTRONOMICAL_EVENT"
    HOLIDAY_EVENT = "HOLIDAY_EVENT"

    def visit(
        self,
        invalid_event: typing.Callable[[], T_Result],
        astronomical_event: typing.Callable[[], T_Result],
        holiday_event: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeEventType.INVALID_EVENT:
            return invalid_event()
        if self is NlpSemanticParsingDatetimeEventType.ASTRONOMICAL_EVENT:
            return astronomical_event()
        if self is NlpSemanticParsingDatetimeEventType.HOLIDAY_EVENT:
            return holiday_event()
