

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScopeRuleApplicability(enum.StrEnum):
    SCANNERS = "scanners"
    SRT = "srt"
    BOTH = "both"

    def visit(
        self,
        scanners: typing.Callable[[], T_Result],
        srt: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScopeRuleApplicability.SCANNERS:
            return scanners()
        if self is ScopeRuleApplicability.SRT:
            return srt()
        if self is ScopeRuleApplicability.BOTH:
            return both()
