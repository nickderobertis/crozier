

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsFullReportVerdict(enum.StrEnum):
    STRONG = "strong"
    NEEDS_WORK = "needs-work"
    WEAK = "weak"

    def visit(
        self,
        strong: typing.Callable[[], T_Result],
        needs_work: typing.Callable[[], T_Result],
        weak: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AtsFullReportVerdict.STRONG:
            return strong()
        if self is AtsFullReportVerdict.NEEDS_WORK:
            return needs_work()
        if self is AtsFullReportVerdict.WEAK:
            return weak()
