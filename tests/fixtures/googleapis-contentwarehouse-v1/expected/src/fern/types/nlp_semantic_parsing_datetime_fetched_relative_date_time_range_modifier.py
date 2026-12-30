

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeFetchedRelativeDateTimeRangeModifier(enum.StrEnum):
    """
    Modifier that return the appropriate subrange. For more information, see the description of RangeOfDateTimeModifier. Example: * *early* next week * *late* next Monday
    """

    RANGE_MODIFIER_NONE = "RANGE_MODIFIER_NONE"
    RANGE_MODIFIER_EARLY = "RANGE_MODIFIER_EARLY"
    RANGE_MODIFIER_MIDDLE = "RANGE_MODIFIER_MIDDLE"
    RANGE_MODIFIER_LATE = "RANGE_MODIFIER_LATE"

    def visit(
        self,
        range_modifier_none: typing.Callable[[], T_Result],
        range_modifier_early: typing.Callable[[], T_Result],
        range_modifier_middle: typing.Callable[[], T_Result],
        range_modifier_late: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeRangeModifier.RANGE_MODIFIER_NONE:
            return range_modifier_none()
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeRangeModifier.RANGE_MODIFIER_EARLY:
            return range_modifier_early()
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeRangeModifier.RANGE_MODIFIER_MIDDLE:
            return range_modifier_middle()
        if self is NlpSemanticParsingDatetimeFetchedRelativeDateTimeRangeModifier.RANGE_MODIFIER_LATE:
            return range_modifier_late()
