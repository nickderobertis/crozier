

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceEntryWriterKind(enum.StrEnum):
    EFFECT = "effect"
    GRADE = "grade"
    GAP = "gap"
    COMPOSITION = "composition"
    RECOVERY = "recovery"

    def visit(
        self,
        effect: typing.Callable[[], T_Result],
        grade: typing.Callable[[], T_Result],
        gap: typing.Callable[[], T_Result],
        composition: typing.Callable[[], T_Result],
        recovery: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceEntryWriterKind.EFFECT:
            return effect()
        if self is EvidenceEntryWriterKind.GRADE:
            return grade()
        if self is EvidenceEntryWriterKind.GAP:
            return gap()
        if self is EvidenceEntryWriterKind.COMPOSITION:
            return composition()
        if self is EvidenceEntryWriterKind.RECOVERY:
            return recovery()
