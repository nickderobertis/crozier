

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultViewRole(enum.StrEnum):
    PRIMARY = "primary"
    EVIDENCE = "evidence"

    def visit(self, primary: typing.Callable[[], T_Result], evidence: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResultViewRole.PRIMARY:
            return primary()
        if self is ResultViewRole.EVIDENCE:
            return evidence()
