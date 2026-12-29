

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeFetchedRelativeDateTimeBaseType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    CURRENT_DATETIME = "CURRENT_DATETIME"
    EXPLICIT_PRONOUN = "EXPLICIT_PRONOUN"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        current_datetime: typing.Callable[[], T_Result],
        explicit_pronoun: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeBaseType.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeBaseType.CURRENT_DATETIME:
            return current_datetime()
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeBaseType.EXPLICIT_PRONOUN:
            return explicit_pronoun()
