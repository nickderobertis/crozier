

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceExportResultPolicyVersionsValueOneState(enum.StrEnum):
    ABSENT = "absent"

    def visit(self, absent: typing.Callable[[], T_Result]) -> T_Result:
        if self is EvidenceExportResultPolicyVersionsValueOneState.ABSENT:
            return absent()
