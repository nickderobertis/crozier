

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsType(enum.StrEnum):
    """
    The type of the device. Note: this should only be used for grouping devices for UI presentation purpose. Use |capabilities| to decide what the device can do.
    """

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
        if self is AssistantApiSettingsDeviceSettingsType.UNKNOWN_DEVICE_TYPE:
            return unknown_device_type()
        if self is AssistantApiSettingsDeviceSettingsType.ASSISTANT:
            return assistant()
        if self is AssistantApiSettingsDeviceSettingsType.HOME_AUTOMATION:
            return home_automation()
        if self is AssistantApiSettingsDeviceSettingsType.CAST:
            return cast()
        if self is AssistantApiSettingsDeviceSettingsType.CAST_GROUP:
            return cast_group()
        if self is AssistantApiSettingsDeviceSettingsType.QUARTZ:
            return quartz()
        if self is AssistantApiSettingsDeviceSettingsType.QUARTZ_IOS:
            return quartz_ios()
        if self is AssistantApiSettingsDeviceSettingsType.CLOUD_AUTO:
            return cloud_auto()
