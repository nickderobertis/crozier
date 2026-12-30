

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceInfoLogMediaDeviceType(enum.StrEnum):
    UNKNOWN_DEVICE_TYPE = "UNKNOWN_DEVICE_TYPE"
    ASSISTANT = "ASSISTANT"
    HOME_AUTOMATION = "HOME_AUTOMATION"
    CAST = "CAST"
    CAST_GROUP = "CAST_GROUP"
    QUARTZ = "QUARTZ"
    QUARTZ_IOS = "QUARTZ_IOS"
    CLOUD_AUTO = "CLOUD_AUTO"

    def visit(
        self,
        unknown_device_type: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        home_automation: typing.Callable[[], T_Result],
        cast: typing.Callable[[], T_Result],
        cast_group: typing.Callable[[], T_Result],
        quartz: typing.Callable[[], T_Result],
        quartz_ios: typing.Callable[[], T_Result],
        cloud_auto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.UNKNOWN_DEVICE_TYPE:
            return unknown_device_type()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.ASSISTANT:
            return assistant()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.HOME_AUTOMATION:
            return home_automation()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.CAST:
            return cast()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.CAST_GROUP:
            return cast_group()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.QUARTZ:
            return quartz()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.QUARTZ_IOS:
            return quartz_ios()
        if self is AssistantLogsDeviceInfoLogMediaDeviceType.CLOUD_AUTO:
            return cloud_auto()
