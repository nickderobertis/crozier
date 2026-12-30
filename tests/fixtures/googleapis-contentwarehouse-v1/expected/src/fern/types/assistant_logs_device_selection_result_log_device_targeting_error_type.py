

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType(enum.StrEnum):
    UNKNOWN_ERROR = "UNKNOWN_ERROR"
    NO_DEVICE_IN_SAME_STRUCTURE = "NO_DEVICE_IN_SAME_STRUCTURE"
    NO_DEVICE_IN_SAME_NETWORK_OR_LOCATION = "NO_DEVICE_IN_SAME_NETWORK_OR_LOCATION"
    NO_DEVICE_IN_SAME_STRUCTURE_OR_NETWORK_OR_LOCATION = "NO_DEVICE_IN_SAME_STRUCTURE_OR_NETWORK_OR_LOCATION"
    NO_DEVICE_SATISFIES_SAME_STRUCTURE_OR_UNKNOWN_IF_OWNED = "NO_DEVICE_SATISFIES_SAME_STRUCTURE_OR_UNKNOWN_IF_OWNED"
    NO_DEVICE_SATISFIES_CAPABILITIES_REQUIREMENT = "NO_DEVICE_SATISFIES_CAPABILITIES_REQUIREMENT"
    NO_DEVICE_MATCHED_DEVICE_ANNOTATION = "NO_DEVICE_MATCHED_DEVICE_ANNOTATION"
    MULTI_TARGET_DEVICE_NOT_SUPPORTED = "MULTI_TARGET_DEVICE_NOT_SUPPORTED"
    NO_DEVICE_AFTER_LOCAL_DEVICE_EXCLUDED = "NO_DEVICE_AFTER_LOCAL_DEVICE_EXCLUDED"
    UNABLE_TO_TARGET_ONLY_LOCAL_DEVICE = "UNABLE_TO_TARGET_ONLY_LOCAL_DEVICE"
    NO_DEVICE_MATCHED_REQUIRED_TRAITS = "NO_DEVICE_MATCHED_REQUIRED_TRAITS"
    NO_DEVICE_MATCHED_REQUIRED_ATTRIBUTES = "NO_DEVICE_MATCHED_REQUIRED_ATTRIBUTES"
    NO_DEVICE_MATCHED_REQUIRED_DEVICE_TYPE = "NO_DEVICE_MATCHED_REQUIRED_DEVICE_TYPE"
    NO_DEVICE_IN_SAME_OR_MENTIONED_STRUCTURE = "NO_DEVICE_IN_SAME_OR_MENTIONED_STRUCTURE"
    NO_DEVICE_SATISFIES_PLAYBACK_REQUIREMENT = "NO_DEVICE_SATISFIES_PLAYBACK_REQUIREMENT"
    STRUCT_DISAMBIG_NOT_SUPPORTED = "STRUCT_DISAMBIG_NOT_SUPPORTED"
    ROOM_DISAMBIG_NOT_SUPPORTED = "ROOM_DISAMBIG_NOT_SUPPORTED"
    UNRECOGNIZED_DEVICE_NAME = "UNRECOGNIZED_DEVICE_NAME"
    NO_LINKED_REMOTE_DEVICES = "NO_LINKED_REMOTE_DEVICES"
    NO_LINKED_REMOTE_VIDEO_DEVICES = "NO_LINKED_REMOTE_VIDEO_DEVICES"
    NO_SAFE_DEVICE_WITH_SCREEN = "NO_SAFE_DEVICE_WITH_SCREEN"
    ALL_QUALIFIED_DEVICES_OFFLINE = "ALL_QUALIFIED_DEVICES_OFFLINE"
    CROSS_STRUCTURE_TARGETING_DISALLOWED = "CROSS_STRUCTURE_TARGETING_DISALLOWED"
    NO_DEVICE_MEETS_PROVIDER_REQUIREMENT = "NO_DEVICE_MEETS_PROVIDER_REQUIREMENT"
    MISSING_LOCAL_DEVICE_SETTING = "MISSING_LOCAL_DEVICE_SETTING"
    NO_DEVICE_HAS_REQUIRED_APP = "NO_DEVICE_HAS_REQUIRED_APP"
    HYBRID_DEVICE_NOT_QUALIFIED = "HYBRID_DEVICE_NOT_QUALIFIED"
    NO_NEARBY_DEVICES = "NO_NEARBY_DEVICES"
    NO_MATCHING_LAST_USED_DEVICE = "NO_MATCHING_LAST_USED_DEVICE"

    def visit(
        self,
        unknown_error: typing.Callable[[], T_Result],
        no_device_in_same_structure: typing.Callable[[], T_Result],
        no_device_in_same_network_or_location: typing.Callable[[], T_Result],
        no_device_in_same_structure_or_network_or_location: typing.Callable[[], T_Result],
        no_device_satisfies_same_structure_or_unknown_if_owned: typing.Callable[[], T_Result],
        no_device_satisfies_capabilities_requirement: typing.Callable[[], T_Result],
        no_device_matched_device_annotation: typing.Callable[[], T_Result],
        multi_target_device_not_supported: typing.Callable[[], T_Result],
        no_device_after_local_device_excluded: typing.Callable[[], T_Result],
        unable_to_target_only_local_device: typing.Callable[[], T_Result],
        no_device_matched_required_traits: typing.Callable[[], T_Result],
        no_device_matched_required_attributes: typing.Callable[[], T_Result],
        no_device_matched_required_device_type: typing.Callable[[], T_Result],
        no_device_in_same_or_mentioned_structure: typing.Callable[[], T_Result],
        no_device_satisfies_playback_requirement: typing.Callable[[], T_Result],
        struct_disambig_not_supported: typing.Callable[[], T_Result],
        room_disambig_not_supported: typing.Callable[[], T_Result],
        unrecognized_device_name: typing.Callable[[], T_Result],
        no_linked_remote_devices: typing.Callable[[], T_Result],
        no_linked_remote_video_devices: typing.Callable[[], T_Result],
        no_safe_device_with_screen: typing.Callable[[], T_Result],
        all_qualified_devices_offline: typing.Callable[[], T_Result],
        cross_structure_targeting_disallowed: typing.Callable[[], T_Result],
        no_device_meets_provider_requirement: typing.Callable[[], T_Result],
        missing_local_device_setting: typing.Callable[[], T_Result],
        no_device_has_required_app: typing.Callable[[], T_Result],
        hybrid_device_not_qualified: typing.Callable[[], T_Result],
        no_nearby_devices: typing.Callable[[], T_Result],
        no_matching_last_used_device: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.UNKNOWN_ERROR:
            return unknown_error()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_IN_SAME_STRUCTURE:
            return no_device_in_same_structure()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_IN_SAME_NETWORK_OR_LOCATION:
            return no_device_in_same_network_or_location()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_IN_SAME_STRUCTURE_OR_NETWORK_OR_LOCATION
        ):
            return no_device_in_same_structure_or_network_or_location()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_SATISFIES_SAME_STRUCTURE_OR_UNKNOWN_IF_OWNED
        ):
            return no_device_satisfies_same_structure_or_unknown_if_owned()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_SATISFIES_CAPABILITIES_REQUIREMENT
        ):
            return no_device_satisfies_capabilities_requirement()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_MATCHED_DEVICE_ANNOTATION:
            return no_device_matched_device_annotation()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.MULTI_TARGET_DEVICE_NOT_SUPPORTED:
            return multi_target_device_not_supported()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_AFTER_LOCAL_DEVICE_EXCLUDED:
            return no_device_after_local_device_excluded()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.UNABLE_TO_TARGET_ONLY_LOCAL_DEVICE:
            return unable_to_target_only_local_device()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_MATCHED_REQUIRED_TRAITS:
            return no_device_matched_required_traits()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_MATCHED_REQUIRED_ATTRIBUTES:
            return no_device_matched_required_attributes()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_MATCHED_REQUIRED_DEVICE_TYPE:
            return no_device_matched_required_device_type()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_IN_SAME_OR_MENTIONED_STRUCTURE
        ):
            return no_device_in_same_or_mentioned_structure()
        if (
            self
            is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_SATISFIES_PLAYBACK_REQUIREMENT
        ):
            return no_device_satisfies_playback_requirement()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.STRUCT_DISAMBIG_NOT_SUPPORTED:
            return struct_disambig_not_supported()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.ROOM_DISAMBIG_NOT_SUPPORTED:
            return room_disambig_not_supported()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.UNRECOGNIZED_DEVICE_NAME:
            return unrecognized_device_name()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_LINKED_REMOTE_DEVICES:
            return no_linked_remote_devices()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_LINKED_REMOTE_VIDEO_DEVICES:
            return no_linked_remote_video_devices()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_SAFE_DEVICE_WITH_SCREEN:
            return no_safe_device_with_screen()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.ALL_QUALIFIED_DEVICES_OFFLINE:
            return all_qualified_devices_offline()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.CROSS_STRUCTURE_TARGETING_DISALLOWED:
            return cross_structure_targeting_disallowed()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_MEETS_PROVIDER_REQUIREMENT:
            return no_device_meets_provider_requirement()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.MISSING_LOCAL_DEVICE_SETTING:
            return missing_local_device_setting()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_DEVICE_HAS_REQUIRED_APP:
            return no_device_has_required_app()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.HYBRID_DEVICE_NOT_QUALIFIED:
            return hybrid_device_not_qualified()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_NEARBY_DEVICES:
            return no_nearby_devices()
        if self is AssistantLogsDeviceSelectionResultLogDeviceTargetingErrorType.NO_MATCHING_LAST_USED_DEVICE:
            return no_matching_last_used_device()
