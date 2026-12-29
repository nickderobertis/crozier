

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecutionEvidenceState(enum.StrEnum):
    RECURRENT = "recurrent"
    WINDOW = "window"

    def visit(self, recurrent: typing.Callable[[], T_Result], window: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExecutionEvidenceState.RECURRENT:
            return recurrent()
        if self is ExecutionEvidenceState.WINDOW:
            return window()
