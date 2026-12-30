

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeShiftedRelativeDateTimeBaseType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    CURRENT_DATETIME = "CURRENT_DATETIME"
    EXPLICIT_PRONOUN = "EXPLICIT_PRONOUN"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        current_datetime: typing.Callable[[], T_Result],
        explicit_pronoun: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeBaseType.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeBaseType.CURRENT_DATETIME:
            return current_datetime()
        if self is NlpSemanticParsingDatetimeShiftedRelativeDateTimeBaseType.EXPLICIT_PRONOUN:
            return explicit_pronoun()
