

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueueCommand(enum.StrEnum):
    """
    Queue command to execute
    """

    START = "start"
    PAUSE = "pause"
    RESUME = "resume"
    EMPTY = "empty"
    CLEAR_FAILED = "clear-failed"

    def visit(
        self,
        start: typing.Callable[[], T_Result],
        pause: typing.Callable[[], T_Result],
        resume: typing.Callable[[], T_Result],
        empty: typing.Callable[[], T_Result],
        clear_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QueueCommand.START:
            return start()
        if self is QueueCommand.PAUSE:
            return pause()
        if self is QueueCommand.RESUME:
            return resume()
        if self is QueueCommand.EMPTY:
            return empty()
        if self is QueueCommand.CLEAR_FAILED:
            return clear_failed()
