

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RuleRequestRuleType(enum.StrEnum):
    """
    * `rrule` - rrule
    * `grouping` - grouping
    * `fixed_offset` - fixed_offset
    * `relative_offset` - relative_offset
    """

    RRULE = "rrule"
    GROUPING = "grouping"
    FIXED_OFFSET = "fixed_offset"
    RELATIVE_OFFSET = "relative_offset"

    def visit(
        self,
        rrule: typing.Callable[[], T_Result],
        grouping: typing.Callable[[], T_Result],
        fixed_offset: typing.Callable[[], T_Result],
        relative_offset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RuleRequestRuleType.RRULE:
            return rrule()
        if self is RuleRequestRuleType.GROUPING:
            return grouping()
        if self is RuleRequestRuleType.FIXED_OFFSET:
            return fixed_offset()
        if self is RuleRequestRuleType.RELATIVE_OFFSET:
            return relative_offset()
