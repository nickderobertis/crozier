

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimePropertyHourStatus(enum.StrEnum):
    HOUR_NONE = "HOUR_NONE"
    HOUR_UNAMBIGUOUS = "HOUR_UNAMBIGUOUS"
    HOUR_AMBIGUOUS_ORIGINAL = "HOUR_AMBIGUOUS_ORIGINAL"
    HOUR_AMBIGUOUS_INFERRED = "HOUR_AMBIGUOUS_INFERRED"

    def visit(
        self,
        hour_none: typing.Callable[[], T_Result],
        hour_unambiguous: typing.Callable[[], T_Result],
        hour_ambiguous_original: typing.Callable[[], T_Result],
        hour_ambiguous_inferred: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimePropertyHourStatus.HOUR_NONE:
            return hour_none()
        if self is NlpSemanticParsingDatetimeDateTimePropertyHourStatus.HOUR_UNAMBIGUOUS:
            return hour_unambiguous()
        if self is NlpSemanticParsingDatetimeDateTimePropertyHourStatus.HOUR_AMBIGUOUS_ORIGINAL:
            return hour_ambiguous_original()
        if self is NlpSemanticParsingDatetimeDateTimePropertyHourStatus.HOUR_AMBIGUOUS_INFERRED:
            return hour_ambiguous_inferred()
