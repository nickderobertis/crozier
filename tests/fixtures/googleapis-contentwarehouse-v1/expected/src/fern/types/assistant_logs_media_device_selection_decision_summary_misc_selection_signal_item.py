

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem(enum.StrEnum):
    NONE = "NONE"
    BETTER_MATCH_DEVICE_WITH_HUMAN_FRIENDLY_NAME_FOUND = "BETTER_MATCH_DEVICE_WITH_HUMAN_FRIENDLY_NAME_FOUND"
    LOCAL_DEVICE_IMPLICITLY_MENTIONED = "LOCAL_DEVICE_IMPLICITLY_MENTIONED"
    USED_LOOSE_PLAYBACK_STATE_REQUIREMENTS = "USED_LOOSE_PLAYBACK_STATE_REQUIREMENTS"
    QUERY3P_DEVICE_ANNOTATION_IGNORED_REQUIREMENTS = "QUERY_3P_DEVICE_ANNOTATION_IGNORED_REQUIREMENTS"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        better_match_device_with_human_friendly_name_found: typing.Callable[[], T_Result],
        local_device_implicitly_mentioned: typing.Callable[[], T_Result],
        used_loose_playback_state_requirements: typing.Callable[[], T_Result],
        query3p_device_annotation_ignored_requirements: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem.NONE:
            return none()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem.BETTER_MATCH_DEVICE_WITH_HUMAN_FRIENDLY_NAME_FOUND
        ):
            return better_match_device_with_human_friendly_name_found()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem.LOCAL_DEVICE_IMPLICITLY_MENTIONED
        ):
            return local_device_implicitly_mentioned()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem.USED_LOOSE_PLAYBACK_STATE_REQUIREMENTS
        ):
            return used_loose_playback_state_requirements()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryMiscSelectionSignalItem.QUERY3P_DEVICE_ANNOTATION_IGNORED_REQUIREMENTS
        ):
            return query3p_device_annotation_ignored_requirements()
