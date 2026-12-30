

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed(enum.StrEnum):
    UNKNOWN_PRIORITY = "UNKNOWN_PRIORITY"
    SINGLE_QUALIFIED_SESSION_PREFERRED = "SINGLE_QUALIFIED_SESSION_PREFERRED"
    FOCUS_SESSION_PREFERRED = "FOCUS_SESSION_PREFERRED"
    FOCUS_DEVICE_SESSION_PREFERRED = "FOCUS_DEVICE_SESSION_PREFERRED"
    LOCAL_DEVICE_SESSION_PREFERRED = "LOCAL_DEVICE_SESSION_PREFERRED"
    PLAYING_DEVICE_STATE_PREFERRED = "PLAYING_DEVICE_STATE_PREFERRED"
    BUFFERING_DEVICE_STATE_PREFERRED = "BUFFERING_DEVICE_STATE_PREFERRED"
    PAUSED_DEVICE_STATE_PREFERRED = "PAUSED_DEVICE_STATE_PREFERRED"
    STOPPED_DEVICE_STATE_PREFERRED = "STOPPED_DEVICE_STATE_PREFERRED"

    def visit(
        self,
        unknown_priority: typing.Callable[[], T_Result],
        single_qualified_session_preferred: typing.Callable[[], T_Result],
        focus_session_preferred: typing.Callable[[], T_Result],
        focus_device_session_preferred: typing.Callable[[], T_Result],
        local_device_session_preferred: typing.Callable[[], T_Result],
        playing_device_state_preferred: typing.Callable[[], T_Result],
        buffering_device_state_preferred: typing.Callable[[], T_Result],
        paused_device_state_preferred: typing.Callable[[], T_Result],
        stopped_device_state_preferred: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.UNKNOWN_PRIORITY:
            return unknown_priority()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.SINGLE_QUALIFIED_SESSION_PREFERRED
        ):
            return single_qualified_session_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.FOCUS_SESSION_PREFERRED
        ):
            return focus_session_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.FOCUS_DEVICE_SESSION_PREFERRED
        ):
            return focus_device_session_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.LOCAL_DEVICE_SESSION_PREFERRED
        ):
            return local_device_session_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.PLAYING_DEVICE_STATE_PREFERRED
        ):
            return playing_device_state_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.BUFFERING_DEVICE_STATE_PREFERRED
        ):
            return buffering_device_state_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.PAUSED_DEVICE_STATE_PREFERRED
        ):
            return paused_device_state_preferred()
        if (
            self
            is AssistantLogsMediaDeviceSelectionDecisionSummaryDeviceSelectionPreferenceUsed.STOPPED_DEVICE_STATE_PREFERRED
        ):
            return stopped_device_state_preferred()
