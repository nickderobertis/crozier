

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceExportResultPolicyVersionsValueContentState(enum.StrEnum):
    PRESENT = "present"

    def visit(self, present: typing.Callable[[], T_Result]) -> T_Result:
        if self is EvidenceExportResultPolicyVersionsValueContentState.PRESENT:
            return present()
