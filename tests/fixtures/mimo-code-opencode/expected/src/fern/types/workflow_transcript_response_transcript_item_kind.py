

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowTranscriptResponseTranscriptItemKind(enum.StrEnum):
    PHASE = "phase"
    LOG = "log"

    def visit(self, phase: typing.Callable[[], T_Result], log: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkflowTranscriptResponseTranscriptItemKind.PHASE:
            return phase()
        if self is WorkflowTranscriptResponseTranscriptItemKind.LOG:
            return log()
