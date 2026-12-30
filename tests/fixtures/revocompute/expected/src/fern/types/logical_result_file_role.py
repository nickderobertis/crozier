

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogicalResultFileRole(enum.StrEnum):
    PRIMARY = "primary"
    EVIDENCE = "evidence"
    PROVENANCE = "provenance"
    DIAGNOSTIC = "diagnostic"
    ARTIFACT = "artifact"

    def visit(
        self,
        primary: typing.Callable[[], T_Result],
        evidence: typing.Callable[[], T_Result],
        provenance: typing.Callable[[], T_Result],
        diagnostic: typing.Callable[[], T_Result],
        artifact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogicalResultFileRole.PRIMARY:
            return primary()
        if self is LogicalResultFileRole.EVIDENCE:
            return evidence()
        if self is LogicalResultFileRole.PROVENANCE:
            return provenance()
        if self is LogicalResultFileRole.DIAGNOSTIC:
            return diagnostic()
        if self is LogicalResultFileRole.ARTIFACT:
            return artifact()
