

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetScopeRulesRequestSort(enum.StrEnum):
    RULE = "rule"
    APPLIES_TO = "appliesTo"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"

    def visit(
        self,
        rule: typing.Callable[[], T_Result],
        applies_to: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetScopeRulesRequestSort.RULE:
            return rule()
        if self is GetScopeRulesRequestSort.APPLIES_TO:
            return applies_to()
        if self is GetScopeRulesRequestSort.CREATED_AT:
            return created_at()
        if self is GetScopeRulesRequestSort.UPDATED_AT:
            return updated_at()
