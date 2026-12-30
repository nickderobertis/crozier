

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1AlarmStatus(enum.StrEnum):
    """
    Describes the part of the lifecycle that an alarm is in.
    """

    ALARM_STATUS_UNSPECIFIED = "ALARM_STATUS_UNSPECIFIED"
    SCHEDULED = "SCHEDULED"
    FIRING = "FIRING"
    SNOOZED = "SNOOZED"
    DISABLED = "DISABLED"

    def visit(
        self,
        alarm_status_unspecified: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        firing: typing.Callable[[], T_Result],
        snoozed: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantEmbeddedV1AlarmStatus.ALARM_STATUS_UNSPECIFIED:
            return alarm_status_unspecified()
        if self is GoogleAssistantEmbeddedV1AlarmStatus.SCHEDULED:
            return scheduled()
        if self is GoogleAssistantEmbeddedV1AlarmStatus.FIRING:
            return firing()
        if self is GoogleAssistantEmbeddedV1AlarmStatus.SNOOZED:
            return snoozed()
        if self is GoogleAssistantEmbeddedV1AlarmStatus.DISABLED:
            return disabled()
