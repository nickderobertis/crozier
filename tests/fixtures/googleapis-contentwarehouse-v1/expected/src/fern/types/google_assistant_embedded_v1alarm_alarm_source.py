

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1AlarmAlarmSource(enum.StrEnum):
    """
    The entity that created this alarm. Note this may be different from the device that reported this alarm. In particular, this field is meant for remote alarms which have been synced to the current device by the Clock app. Synced alarms exist in each device's Clock app and can be managed by either device; this field indicates their origin.
    """

    ALARM_SOURCE_UNSPECIFIED = "ALARM_SOURCE_UNSPECIFIED"
    PHONE = "PHONE"
    WATCH = "WATCH"

    def visit(
        self,
        alarm_source_unspecified: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        watch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantEmbeddedV1AlarmAlarmSource.ALARM_SOURCE_UNSPECIFIED:
            return alarm_source_unspecified()
        if self is GoogleAssistantEmbeddedV1AlarmAlarmSource.PHONE:
            return phone()
        if self is GoogleAssistantEmbeddedV1AlarmAlarmSource.WATCH:
            return watch()
