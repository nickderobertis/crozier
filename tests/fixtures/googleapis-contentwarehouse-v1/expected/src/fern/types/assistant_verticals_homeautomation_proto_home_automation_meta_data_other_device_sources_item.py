

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    CLOUD_SYNC = "CLOUD_SYNC"
    ASSISTANT_SETTING_OOBE = "ASSISTANT_SETTING_OOBE"
    LOCAL_SYNC = "LOCAL_SYNC"
    CHIP_SYNC = "CHIP_SYNC"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        cloud_sync: typing.Callable[[], T_Result],
        assistant_setting_oobe: typing.Callable[[], T_Result],
        local_sync: typing.Callable[[], T_Result],
        chip_sync: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem.UNKNOWN:
            return unknown()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem.CLOUD_SYNC:
            return cloud_sync()
        if (
            self
            is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem.ASSISTANT_SETTING_OOBE
        ):
            return assistant_setting_oobe()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem.LOCAL_SYNC:
            return local_sync()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem.CHIP_SYNC:
            return chip_sync()
