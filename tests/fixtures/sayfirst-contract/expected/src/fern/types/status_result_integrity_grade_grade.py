

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusResultIntegrityGradeGrade(enum.StrEnum):
    OBSERVABILITY = "observability"
    EVIDENCE = "evidence"
    UNVERIFIED = "unverified"

    def visit(
        self,
        observability: typing.Callable[[], T_Result],
        evidence: typing.Callable[[], T_Result],
        unverified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusResultIntegrityGradeGrade.OBSERVABILITY:
            return observability()
        if self is StatusResultIntegrityGradeGrade.EVIDENCE:
            return evidence()
        if self is StatusResultIntegrityGradeGrade.UNVERIFIED:
            return unverified()
