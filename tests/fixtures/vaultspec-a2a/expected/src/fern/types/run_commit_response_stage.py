

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunCommitResponseStage(enum.StrEnum):
    COMMITTED = "committed"

    def visit(self, committed: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunCommitResponseStage.COMMITTED:
            return committed()
