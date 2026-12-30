

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceTargetingTestCodeType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    IGNORE_NESTED_DEVICE_MENTION_WITH_ID = "IGNORE_NESTED_DEVICE_MENTION_WITH_ID"
    INCOMPLETE_LOCAL_AUTO_SETTINGS_FOUND = "INCOMPLETE_LOCAL_AUTO_SETTINGS_FOUND"
    FINAL_RESULT_RESOLVED_BY_NEARBY_DEVICE = "FINAL_RESULT_RESOLVED_BY_NEARBY_DEVICE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        ignore_nested_device_mention_with_id: typing.Callable[[], T_Result],
        incomplete_local_auto_settings_found: typing.Callable[[], T_Result],
        final_result_resolved_by_nearby_device: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceTargetingTestCodeType.UNKNOWN:
            return unknown()
        if self is AssistantLogsDeviceTargetingTestCodeType.IGNORE_NESTED_DEVICE_MENTION_WITH_ID:
            return ignore_nested_device_mention_with_id()
        if self is AssistantLogsDeviceTargetingTestCodeType.INCOMPLETE_LOCAL_AUTO_SETTINGS_FOUND:
            return incomplete_local_auto_settings_found()
        if self is AssistantLogsDeviceTargetingTestCodeType.FINAL_RESULT_RESOLVED_BY_NEARBY_DEVICE:
            return final_result_resolved_by_nearby_device()
