

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMentionNestingRelation(enum.StrEnum):
    UNSPECIFIED_RELATION = "UNSPECIFIED_RELATION"
    ALIAS = "ALIAS"
    NESTED_MODIFIER = "NESTED_MODIFIER"
    EPONYM = "EPONYM"
    CONJUNCTION = "CONJUNCTION"
    IN_CREATIVE_WORK = "IN_CREATIVE_WORK"
    SPECIFIED_HEAD = "SPECIFIED_HEAD"

    def visit(
        self,
        unspecified_relation: typing.Callable[[], T_Result],
        alias: typing.Callable[[], T_Result],
        nested_modifier: typing.Callable[[], T_Result],
        eponym: typing.Callable[[], T_Result],
        conjunction: typing.Callable[[], T_Result],
        in_creative_work: typing.Callable[[], T_Result],
        specified_head: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftMentionNestingRelation.UNSPECIFIED_RELATION:
            return unspecified_relation()
        if self is NlpSaftMentionNestingRelation.ALIAS:
            return alias()
        if self is NlpSaftMentionNestingRelation.NESTED_MODIFIER:
            return nested_modifier()
        if self is NlpSaftMentionNestingRelation.EPONYM:
            return eponym()
        if self is NlpSaftMentionNestingRelation.CONJUNCTION:
            return conjunction()
        if self is NlpSaftMentionNestingRelation.IN_CREATIVE_WORK:
            return in_creative_work()
        if self is NlpSaftMentionNestingRelation.SPECIFIED_HEAD:
            return specified_head()
