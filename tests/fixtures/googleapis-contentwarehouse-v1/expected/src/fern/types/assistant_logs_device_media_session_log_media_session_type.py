

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceMediaSessionLogMediaSessionType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    SINGLE_DEVICE_SESSION = "SINGLE_DEVICE_SESSION"
    STATIC_GROUP_SESSION = "STATIC_GROUP_SESSION"
    DYNAMIC_GROUP_SESSION = "DYNAMIC_GROUP_SESSION"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        single_device_session: typing.Callable[[], T_Result],
        static_group_session: typing.Callable[[], T_Result],
        dynamic_group_session: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceMediaSessionLogMediaSessionType.UNKNOWN:
            return unknown()
        if self is AssistantLogsDeviceMediaSessionLogMediaSessionType.SINGLE_DEVICE_SESSION:
            return single_device_session()
        if self is AssistantLogsDeviceMediaSessionLogMediaSessionType.STATIC_GROUP_SESSION:
            return static_group_session()
        if self is AssistantLogsDeviceMediaSessionLogMediaSessionType.DYNAMIC_GROUP_SESSION:
            return dynamic_group_session()
