

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DebugEventType(enum.StrEnum):
    DEBUG_STARTED = "debug.started"
    DEBUG_STAGE_STARTED = "debug.stage_started"
    DEBUG_LOG = "debug.log"
    DEBUG_STAGE_COMPLETED = "debug.stage_completed"
    DEBUG_STAGE_FAILED = "debug.stage_failed"
    DEBUG_COMPLETED = "debug.completed"
    DEBUG_CANCELLED = "debug.cancelled"

    def visit(
        self,
        debug_started: typing.Callable[[], T_Result],
        debug_stage_started: typing.Callable[[], T_Result],
        debug_log: typing.Callable[[], T_Result],
        debug_stage_completed: typing.Callable[[], T_Result],
        debug_stage_failed: typing.Callable[[], T_Result],
        debug_completed: typing.Callable[[], T_Result],
        debug_cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DebugEventType.DEBUG_STARTED:
            return debug_started()
        if self is DebugEventType.DEBUG_STAGE_STARTED:
            return debug_stage_started()
        if self is DebugEventType.DEBUG_LOG:
            return debug_log()
        if self is DebugEventType.DEBUG_STAGE_COMPLETED:
            return debug_stage_completed()
        if self is DebugEventType.DEBUG_STAGE_FAILED:
            return debug_stage_failed()
        if self is DebugEventType.DEBUG_COMPLETED:
            return debug_completed()
        if self is DebugEventType.DEBUG_CANCELLED:
            return debug_cancelled()
