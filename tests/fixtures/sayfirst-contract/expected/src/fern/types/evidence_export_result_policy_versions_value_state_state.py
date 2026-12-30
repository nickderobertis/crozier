

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceExportResultPolicyVersionsValueStateState(enum.StrEnum):
    DAMAGED = "damaged"

    def visit(self, damaged: typing.Callable[[], T_Result]) -> T_Result:
        if self is EvidenceExportResultPolicyVersionsValueStateState.DAMAGED:
            return damaged()
