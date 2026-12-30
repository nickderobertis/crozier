

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason(enum.StrEnum):
    UNKNOWN_REASON = "UNKNOWN_REASON"
    SYNDICATION_DEVICE_TARGETED = "SYNDICATION_DEVICE_TARGETED"
    AUTO_DEVICE_TARGETED = "AUTO_DEVICE_TARGETED"
    QUERY_DEVICE_ANNOTATION_TARGETED = "QUERY_DEVICE_ANNOTATION_TARGETED"
    SINGLE_QUALIFIED_DEVICE_TARGETED = "SINGLE_QUALIFIED_DEVICE_TARGETED"
    CAST_GROUP_TARGETED = "CAST_GROUP_TARGETED"
    MEDIA_SESSION_TARGETED = "MEDIA_SESSION_TARGETED"
    FOCUS_DEVICE_TARGETED = "FOCUS_DEVICE_TARGETED"
    DEFAULT_DEVICE_TARGETED = "DEFAULT_DEVICE_TARGETED"
    LOCAL_DEVICE_TARGETED = "LOCAL_DEVICE_TARGETED"
    DEVICE_IN_SAME_ROOM_TARGETED = "DEVICE_IN_SAME_ROOM_TARGETED"
    AMBIGUOUS_DEVICES_TARGETED = "AMBIGUOUS_DEVICES_TARGETED"
    LOCAL_GROUP_RETARGETED = "LOCAL_GROUP_RETARGETED"
    FOCUS_OF_CLOSE_DEVICE_TARGETED = "FOCUS_OF_CLOSE_DEVICE_TARGETED"
    DEFAULT_OF_CLOSE_DEVICE_TARGETED = "DEFAULT_OF_CLOSE_DEVICE_TARGETED"
    SINGLE_QUALIFIED_CLOSE_DEVICE_TARGETED = "SINGLE_QUALIFIED_CLOSE_DEVICE_TARGETED"
    DEVICE_IN_CLOSE_ROOM_TARGETED = "DEVICE_IN_CLOSE_ROOM_TARGETED"
    TETHERED_DEVICE_TARGETED = "TETHERED_DEVICE_TARGETED"

    def visit(
        self,
        unknown_reason: typing.Callable[[], T_Result],
        syndication_device_targeted: typing.Callable[[], T_Result],
        auto_device_targeted: typing.Callable[[], T_Result],
        query_device_annotation_targeted: typing.Callable[[], T_Result],
        single_qualified_device_targeted: typing.Callable[[], T_Result],
        cast_group_targeted: typing.Callable[[], T_Result],
        media_session_targeted: typing.Callable[[], T_Result],
        focus_device_targeted: typing.Callable[[], T_Result],
        default_device_targeted: typing.Callable[[], T_Result],
        local_device_targeted: typing.Callable[[], T_Result],
        device_in_same_room_targeted: typing.Callable[[], T_Result],
        ambiguous_devices_targeted: typing.Callable[[], T_Result],
        local_group_retargeted: typing.Callable[[], T_Result],
        focus_of_close_device_targeted: typing.Callable[[], T_Result],
        default_of_close_device_targeted: typing.Callable[[], T_Result],
        single_qualified_close_device_targeted: typing.Callable[[], T_Result],
        device_in_close_room_targeted: typing.Callable[[], T_Result],
        tethered_device_targeted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.UNKNOWN_REASON:
            return unknown_reason()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.SYNDICATION_DEVICE_TARGETED:
            return syndication_device_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.AUTO_DEVICE_TARGETED:
            return auto_device_targeted()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.QUERY_DEVICE_ANNOTATION_TARGETED
        ):
            return query_device_annotation_targeted()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.SINGLE_QUALIFIED_DEVICE_TARGETED
        ):
            return single_qualified_device_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.CAST_GROUP_TARGETED:
            return cast_group_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.MEDIA_SESSION_TARGETED:
            return media_session_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.FOCUS_DEVICE_TARGETED:
            return focus_device_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.DEFAULT_DEVICE_TARGETED:
            return default_device_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.LOCAL_DEVICE_TARGETED:
            return local_device_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.DEVICE_IN_SAME_ROOM_TARGETED:
            return device_in_same_room_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.AMBIGUOUS_DEVICES_TARGETED:
            return ambiguous_devices_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.LOCAL_GROUP_RETARGETED:
            return local_group_retargeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.FOCUS_OF_CLOSE_DEVICE_TARGETED:
            return focus_of_close_device_targeted()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.DEFAULT_OF_CLOSE_DEVICE_TARGETED
        ):
            return default_of_close_device_targeted()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.SINGLE_QUALIFIED_CLOSE_DEVICE_TARGETED
        ):
            return single_qualified_close_device_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.DEVICE_IN_CLOSE_ROOM_TARGETED:
            return device_in_close_room_targeted()
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionReason.TETHERED_DEVICE_TARGETED:
            return tethered_device_targeted()
