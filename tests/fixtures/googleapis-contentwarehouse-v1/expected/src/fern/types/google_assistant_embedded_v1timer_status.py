

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1TimerStatus(enum.StrEnum):
    """
    Describes the part of the lifecycle a timer is in.
    """

    TIMER_STATUS_UNSPECIFIED = "TIMER_STATUS_UNSPECIFIED"
    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    FIRING = "FIRING"

    def visit(
        self,
        timer_status_unspecified: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        firing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantEmbeddedV1TimerStatus.TIMER_STATUS_UNSPECIFIED:
            return timer_status_unspecified()
        if self is GoogleAssistantEmbeddedV1TimerStatus.RUNNING:
            return running()
        if self is GoogleAssistantEmbeddedV1TimerStatus.PAUSED:
            return paused()
        if self is GoogleAssistantEmbeddedV1TimerStatus.FIRING:
            return firing()
