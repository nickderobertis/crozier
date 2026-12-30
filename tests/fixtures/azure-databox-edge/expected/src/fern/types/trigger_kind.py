

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TriggerKind(enum.StrEnum):
    """
    Trigger Kind.
    """

    FILE_EVENT = "FileEvent"
    PERIODIC_TIMER_EVENT = "PeriodicTimerEvent"

    def visit(
        self, file_event: typing.Callable[[], T_Result], periodic_timer_event: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is TriggerKind.FILE_EVENT:
            return file_event()
        if self is TriggerKind.PERIODIC_TIMER_EVENT:
            return periodic_timer_event()
