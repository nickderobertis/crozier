

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConversationStatus(enum.StrEnum):
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"

    def visit(
        self,
        starting: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        stopped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConversationStatus.STARTING:
            return starting()
        if self is ConversationStatus.RUNNING:
            return running()
        if self is ConversationStatus.STOPPED:
            return stopped()
