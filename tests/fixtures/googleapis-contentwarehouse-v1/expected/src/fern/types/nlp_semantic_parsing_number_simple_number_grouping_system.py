

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingNumberSimpleNumberGroupingSystem(enum.StrEnum):
    """
    We expect this field to be set only when grouping_delimiter is set.
    """

    UNKNOWN_GROUPING_SYSTEM = "UNKNOWN_GROUPING_SYSTEM"
    GROUPBY3DIGITS = "GROUPBY_3_DIGITS"
    GROUPBY4DIGITS = "GROUPBY_4_DIGITS"
    GROUPBY_INDIAN_SYSTEM = "GROUPBY_INDIAN_SYSTEM"

    def visit(
        self,
        unknown_grouping_system: typing.Callable[[], T_Result],
        groupby3digits: typing.Callable[[], T_Result],
        groupby4digits: typing.Callable[[], T_Result],
        groupby_indian_system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingNumberSimpleNumberGroupingSystem.UNKNOWN_GROUPING_SYSTEM:
            return unknown_grouping_system()
        if self is NlpSemanticParsingNumberSimpleNumberGroupingSystem.GROUPBY3DIGITS:
            return groupby3digits()
        if self is NlpSemanticParsingNumberSimpleNumberGroupingSystem.GROUPBY4DIGITS:
            return groupby4digits()
        if self is NlpSemanticParsingNumberSimpleNumberGroupingSystem.GROUPBY_INDIAN_SYSTEM:
            return groupby_indian_system()
