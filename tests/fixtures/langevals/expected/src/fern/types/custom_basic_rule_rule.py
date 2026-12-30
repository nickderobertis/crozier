

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomBasicRuleRule(enum.StrEnum):
    CONTAINS = "contains"
    NOT_CONTAINS = "not_contains"
    MATCHES_REGEX = "matches_regex"
    NOT_MATCHES_REGEX = "not_matches_regex"

    def visit(
        self,
        contains: typing.Callable[[], T_Result],
        not_contains: typing.Callable[[], T_Result],
        matches_regex: typing.Callable[[], T_Result],
        not_matches_regex: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomBasicRuleRule.CONTAINS:
            return contains()
        if self is CustomBasicRuleRule.NOT_CONTAINS:
            return not_contains()
        if self is CustomBasicRuleRule.MATCHES_REGEX:
            return matches_regex()
        if self is CustomBasicRuleRule.NOT_MATCHES_REGEX:
            return not_matches_regex()
