

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunRecordRole(enum.StrEnum):
    FINAL = "final"
    DIAGNOSTIC = "diagnostic"

    def visit(self, final: typing.Callable[[], T_Result], diagnostic: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunRecordRole.FINAL:
            return final()
        if self is RunRecordRole.DIAGNOSTIC:
            return diagnostic()
