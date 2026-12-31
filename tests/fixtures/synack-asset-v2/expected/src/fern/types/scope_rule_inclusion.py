

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScopeRuleInclusion(enum.StrEnum):
    IN = "in"
    OUT = "out"

    def visit(self, in_: typing.Callable[[], T_Result], out: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScopeRuleInclusion.IN:
            return in_()
        if self is ScopeRuleInclusion.OUT:
            return out()
