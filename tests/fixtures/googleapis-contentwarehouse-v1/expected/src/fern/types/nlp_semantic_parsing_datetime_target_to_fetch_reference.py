

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeTargetToFetchReference(enum.StrEnum):
    INVALID = "INVALID"
    CURRENT_DATETIME = "CURRENT_DATETIME"
    CURRENT_TIME = "CURRENT_TIME"
    CURRENT_DATE = "CURRENT_DATE"
    RECENT = "RECENT"
    LATEST = "LATEST"
    NEXT_DAY = "NEXT_DAY"
    PREVIOUS_DAY = "PREVIOUS_DAY"
    DAY_AFTER_NEXT = "DAY_AFTER_NEXT"
    DAY_BEFORE_PREVIOUS = "DAY_BEFORE_PREVIOUS"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        current_datetime: typing.Callable[[], T_Result],
        current_time: typing.Callable[[], T_Result],
        current_date: typing.Callable[[], T_Result],
        recent: typing.Callable[[], T_Result],
        latest: typing.Callable[[], T_Result],
        next_day: typing.Callable[[], T_Result],
        previous_day: typing.Callable[[], T_Result],
        day_after_next: typing.Callable[[], T_Result],
        day_before_previous: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.INVALID:
            return invalid()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.CURRENT_DATETIME:
            return current_datetime()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.CURRENT_TIME:
            return current_time()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.CURRENT_DATE:
            return current_date()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.RECENT:
            return recent()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.LATEST:
            return latest()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.NEXT_DAY:
            return next_day()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.PREVIOUS_DAY:
            return previous_day()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.DAY_AFTER_NEXT:
            return day_after_next()
        if self is NlpSemanticParsingDatetimeTargetToFetchReference.DAY_BEFORE_PREVIOUS:
            return day_before_previous()
