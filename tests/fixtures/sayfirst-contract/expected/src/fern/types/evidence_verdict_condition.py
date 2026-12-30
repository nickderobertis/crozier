

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceVerdictCondition(enum.StrEnum):
    INTACT = "intact"
    BROKEN_AT = "broken_at"
    GAP_AT = "gap_at"
    UNVERIFIABLE = "unverifiable"

    def visit(
        self,
        intact: typing.Callable[[], T_Result],
        broken_at: typing.Callable[[], T_Result],
        gap_at: typing.Callable[[], T_Result],
        unverifiable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceVerdictCondition.INTACT:
            return intact()
        if self is EvidenceVerdictCondition.BROKEN_AT:
            return broken_at()
        if self is EvidenceVerdictCondition.GAP_AT:
            return gap_at()
        if self is EvidenceVerdictCondition.UNVERIFIABLE:
            return unverifiable()
