

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSupportedFeaturesMediaSessionDetection(enum.StrEnum):
    """
    The ability of the client to detect media sessions on the device.
    """

    UNKNOWN_MEDIA_SESSION_DETECTION = "UNKNOWN_MEDIA_SESSION_DETECTION"
    RELIABLE_MEDIA_SESSION_DETECTION = "RELIABLE_MEDIA_SESSION_DETECTION"
    UNRELIABLE_MEDIA_SESSION_DETECTION = "UNRELIABLE_MEDIA_SESSION_DETECTION"
    NO_MEDIA_SESSION_DETECTION = "NO_MEDIA_SESSION_DETECTION"
    MEDIA_SESSION_DETECTION_DISABLED_SCREEN_CONTEXT = "MEDIA_SESSION_DETECTION_DISABLED_SCREEN_CONTEXT"

    def visit(
        self,
        unknown_media_session_detection: typing.Callable[[], T_Result],
        reliable_media_session_detection: typing.Callable[[], T_Result],
        unreliable_media_session_detection: typing.Callable[[], T_Result],
        no_media_session_detection: typing.Callable[[], T_Result],
        media_session_detection_disabled_screen_context: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSupportedFeaturesMediaSessionDetection.UNKNOWN_MEDIA_SESSION_DETECTION:
            return unknown_media_session_detection()
        if self is AssistantApiSupportedFeaturesMediaSessionDetection.RELIABLE_MEDIA_SESSION_DETECTION:
            return reliable_media_session_detection()
        if self is AssistantApiSupportedFeaturesMediaSessionDetection.UNRELIABLE_MEDIA_SESSION_DETECTION:
            return unreliable_media_session_detection()
        if self is AssistantApiSupportedFeaturesMediaSessionDetection.NO_MEDIA_SESSION_DETECTION:
            return no_media_session_detection()
        if self is AssistantApiSupportedFeaturesMediaSessionDetection.MEDIA_SESSION_DETECTION_DISABLED_SCREEN_CONTEXT:
            return media_session_detection_disabled_screen_context()
