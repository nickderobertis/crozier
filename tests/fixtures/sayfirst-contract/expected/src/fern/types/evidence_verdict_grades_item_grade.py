

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceVerdictGradesItemGrade(enum.StrEnum):
    UNVERIFIED = "unverified"
    OBSERVABILITY = "observability"
    EVIDENCE = "evidence"

    def visit(
        self,
        unverified: typing.Callable[[], T_Result],
        observability: typing.Callable[[], T_Result],
        evidence: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceVerdictGradesItemGrade.UNVERIFIED:
            return unverified()
        if self is EvidenceVerdictGradesItemGrade.OBSERVABILITY:
            return observability()
        if self is EvidenceVerdictGradesItemGrade.EVIDENCE:
            return evidence()
