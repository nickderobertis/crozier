

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationResultStatus(enum.StrEnum):
    DONE = "done"
    FAILED = "failed"

    def visit(self, done: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is OperationResultStatus.DONE:
            return done()
        if self is OperationResultStatus.FAILED:
            return failed()
