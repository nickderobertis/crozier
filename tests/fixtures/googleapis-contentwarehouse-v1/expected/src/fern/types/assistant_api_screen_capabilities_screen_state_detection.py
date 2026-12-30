

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiScreenCapabilitiesScreenStateDetection(enum.StrEnum):
    """
    The ability of the client to correctly report screen state.
    """

    UNKNOWN_SCREEN_STATE_DETECTION = "UNKNOWN_SCREEN_STATE_DETECTION"
    UNRELIABLE_SCREEN_STATE_DETECTION = "UNRELIABLE_SCREEN_STATE_DETECTION"
    RELIABLE_SCREEN_STATE_DETECTION = "RELIABLE_SCREEN_STATE_DETECTION"

    def visit(
        self,
        unknown_screen_state_detection: typing.Callable[[], T_Result],
        unreliable_screen_state_detection: typing.Callable[[], T_Result],
        reliable_screen_state_detection: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiScreenCapabilitiesScreenStateDetection.UNKNOWN_SCREEN_STATE_DETECTION:
            return unknown_screen_state_detection()
        if self is AssistantApiScreenCapabilitiesScreenStateDetection.UNRELIABLE_SCREEN_STATE_DETECTION:
            return unreliable_screen_state_detection()
        if self is AssistantApiScreenCapabilitiesScreenStateDetection.RELIABLE_SCREEN_STATE_DETECTION:
            return reliable_screen_state_detection()
