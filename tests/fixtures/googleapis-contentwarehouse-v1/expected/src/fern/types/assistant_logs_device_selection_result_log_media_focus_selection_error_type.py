

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType(enum.StrEnum):
    """
    ////////////////////////////////////////////////////////////////////////// This field log the error while selecting target device in media_focus_selector.
    """

    UNKNOWN_ERROR = "UNKNOWN_ERROR"
    FOUND_MULTIPLE_DEVICES = "FOUND_MULTIPLE_DEVICES"
    REQUESTED_DEVICE_HAS_NO_SCREEN = "REQUESTED_DEVICE_HAS_NO_SCREEN"
    NO_LINKED_REMOTE_DEVICES = "NO_LINKED_REMOTE_DEVICES"
    NO_LINKED_REMOTE_VIDEO_DEVICES = "NO_LINKED_REMOTE_VIDEO_DEVICES"
    UNRECOGNIZED_DEVICE_NAME = "UNRECOGNIZED_DEVICE_NAME"
    UNRECOGNIZED_VIDEO_DEVICE_NAME = "UNRECOGNIZED_VIDEO_DEVICE_NAME"
    NO_DEVICE_MEETS_PROVIDER_REQUIREMENT = "NO_DEVICE_MEETS_PROVIDER_REQUIREMENT"
    MULTIPLE_DEVICES_MEET_PROVIDER_REQUIREMENT = "MULTIPLE_DEVICES_MEET_PROVIDER_REQUIREMENT"
    REMOTE_CLOUD_CASTING_NOT_ALLOWED = "REMOTE_CLOUD_CASTING_NOT_ALLOWED"
    NO_SAFE_DEVICE_WITH_SCREEN = "NO_SAFE_DEVICE_WITH_SCREEN"
    NO_DEVICE_MEETS_PLAYBACK_REQUIREMENT = "NO_DEVICE_MEETS_PLAYBACK_REQUIREMENT"
    MULTIPLE_DEVICES_MEET_PLAYBACK_REQUIREMENT = "MULTIPLE_DEVICES_MEET_PLAYBACK_REQUIREMENT"
    NO_VALID_DEVICE_IN_REQUESTED_ROOM = "NO_VALID_DEVICE_IN_REQUESTED_ROOM"
    NO_DEVICE_FOUND_IN_REQUESTED_ROOM = "NO_DEVICE_FOUND_IN_REQUESTED_ROOM"
    MULTIPLE_DEVICES_FOUND_IN_REQUESTED_ROOM = "MULTIPLE_DEVICES_FOUND_IN_REQUESTED_ROOM"
    ALL_QUALIFIED_DEVICES_IN_DIFFERENT_STRUCTURE = "ALL_QUALIFIED_DEVICES_IN_DIFFERENT_STRUCTURE"
    QUALIFIED_DEVICE_OFFLINE = "QUALIFIED_DEVICE_OFFLINE"
    ALL_QUALIFIED_DEVICES_OFFLINE = "ALL_QUALIFIED_DEVICES_OFFLINE"
    CROSS_STRUCTURE_TARGETING_DISALLOWED = "CROSS_STRUCTURE_TARGETING_DISALLOWED"
    NO_DEVICE_MEETS_STADIA_GAMING_CAPABILITY = "NO_DEVICE_MEETS_STADIA_GAMING_CAPABILITY"
    MEDIA_STATES_MISSING = "MEDIA_STATES_MISSING"
    NO_DEVICE_SATISFIES_CAPABILITIES_REQUIREMENT = "NO_DEVICE_SATISFIES_CAPABILITIES_REQUIREMENT"
    HYBRID_DEVICE_NOT_QUALIFIED = "HYBRID_DEVICE_NOT_QUALIFIED"

    def visit(
        self,
        unknown_error: typing.Callable[[], T_Result],
        found_multiple_devices: typing.Callable[[], T_Result],
        requested_device_has_no_screen: typing.Callable[[], T_Result],
        no_linked_remote_devices: typing.Callable[[], T_Result],
        no_linked_remote_video_devices: typing.Callable[[], T_Result],
        unrecognized_device_name: typing.Callable[[], T_Result],
        unrecognized_video_device_name: typing.Callable[[], T_Result],
        no_device_meets_provider_requirement: typing.Callable[[], T_Result],
        multiple_devices_meet_provider_requirement: typing.Callable[[], T_Result],
        remote_cloud_casting_not_allowed: typing.Callable[[], T_Result],
        no_safe_device_with_screen: typing.Callable[[], T_Result],
        no_device_meets_playback_requirement: typing.Callable[[], T_Result],
        multiple_devices_meet_playback_requirement: typing.Callable[[], T_Result],
        no_valid_device_in_requested_room: typing.Callable[[], T_Result],
        no_device_found_in_requested_room: typing.Callable[[], T_Result],
        multiple_devices_found_in_requested_room: typing.Callable[[], T_Result],
        all_qualified_devices_in_different_structure: typing.Callable[[], T_Result],
        qualified_device_offline: typing.Callable[[], T_Result],
        all_qualified_devices_offline: typing.Callable[[], T_Result],
        cross_structure_targeting_disallowed: typing.Callable[[], T_Result],
        no_device_meets_stadia_gaming_capability: typing.Callable[[], T_Result],
        media_states_missing: typing.Callable[[], T_Result],
        no_device_satisfies_capabilities_requirement: typing.Callable[[], T_Result],
        hybrid_device_not_qualified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.UNKNOWN_ERROR:
            return unknown_error()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.FOUND_MULTIPLE_DEVICES:
            return found_multiple_devices()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.REQUESTED_DEVICE_HAS_NO_SCREEN:
            return requested_device_has_no_screen()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_LINKED_REMOTE_DEVICES:
            return no_linked_remote_devices()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_LINKED_REMOTE_VIDEO_DEVICES:
            return no_linked_remote_video_devices()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.UNRECOGNIZED_DEVICE_NAME:
            return unrecognized_device_name()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.UNRECOGNIZED_VIDEO_DEVICE_NAME:
            return unrecognized_video_device_name()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_DEVICE_MEETS_PROVIDER_REQUIREMENT
        ):
            return no_device_meets_provider_requirement()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.MULTIPLE_DEVICES_MEET_PROVIDER_REQUIREMENT
        ):
            return multiple_devices_meet_provider_requirement()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.REMOTE_CLOUD_CASTING_NOT_ALLOWED:
            return remote_cloud_casting_not_allowed()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_SAFE_DEVICE_WITH_SCREEN:
            return no_safe_device_with_screen()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_DEVICE_MEETS_PLAYBACK_REQUIREMENT
        ):
            return no_device_meets_playback_requirement()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.MULTIPLE_DEVICES_MEET_PLAYBACK_REQUIREMENT
        ):
            return multiple_devices_meet_playback_requirement()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_VALID_DEVICE_IN_REQUESTED_ROOM:
            return no_valid_device_in_requested_room()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_DEVICE_FOUND_IN_REQUESTED_ROOM:
            return no_device_found_in_requested_room()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.MULTIPLE_DEVICES_FOUND_IN_REQUESTED_ROOM
        ):
            return multiple_devices_found_in_requested_room()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.ALL_QUALIFIED_DEVICES_IN_DIFFERENT_STRUCTURE
        ):
            return all_qualified_devices_in_different_structure()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.QUALIFIED_DEVICE_OFFLINE:
            return qualified_device_offline()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.ALL_QUALIFIED_DEVICES_OFFLINE:
            return all_qualified_devices_offline()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.CROSS_STRUCTURE_TARGETING_DISALLOWED
        ):
            return cross_structure_targeting_disallowed()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_DEVICE_MEETS_STADIA_GAMING_CAPABILITY
        ):
            return no_device_meets_stadia_gaming_capability()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.MEDIA_STATES_MISSING:
            return media_states_missing()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.NO_DEVICE_SATISFIES_CAPABILITIES_REQUIREMENT
        ):
            return no_device_satisfies_capabilities_requirement()
        if self is AssistantLogsDeviceSelectionResultLogMediaFocusSelectionErrorType.HYBRID_DEVICE_NOT_QUALIFIED:
            return hybrid_device_not_qualified()
