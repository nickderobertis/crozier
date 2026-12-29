

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier(enum.StrEnum):
    """
    Modifier that return the appropriate subrange. For more information, see the description of RangeOfDateTimeModifier. Example: * *early* 2020 * *early* on March 20th When a point have a range_modifier field, the resolution library will expand the point into the widest range in contains. For example, in the case of a single date point like "April 22nd, 2022", the point will be transformed into a range with: - "begin: April 22nd 2022 00:00:00h" - "end: April 22nd 2022 23:59:59h" The modifier will then be applied over that range.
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
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier.RANGE_MODIFIER_NONE:
            return range_modifier_none()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier.RANGE_MODIFIER_EARLY:
            return range_modifier_early()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier.RANGE_MODIFIER_MIDDLE:
            return range_modifier_middle()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier.RANGE_MODIFIER_LATE:
            return range_modifier_late()
