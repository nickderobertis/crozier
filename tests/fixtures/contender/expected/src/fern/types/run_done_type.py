

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunDoneType(enum.StrEnum):
    RUN_DONE = "run_done"

    def visit(self, run_done: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunDoneType.RUN_DONE:
            return run_done()
