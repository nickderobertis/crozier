

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkbenchSubmissionRole(enum.StrEnum):
    FINAL = "final"
    DIAGNOSTIC = "diagnostic"

    def visit(self, final: typing.Callable[[], T_Result], diagnostic: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkbenchSubmissionRole.FINAL:
            return final()
        if self is WorkbenchSubmissionRole.DIAGNOSTIC:
            return diagnostic()
