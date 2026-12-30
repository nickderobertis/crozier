

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus(enum.StrEnum):
    """
    Indicates whether the user's voice has been successfully enrolled on this device.
    """

    VOICE_ENROLLMENT_UNKNOWN_STATUS = "VOICE_ENROLLMENT_UNKNOWN_STATUS"
    VOICE_ENROLLMENT_SUCCESS = "VOICE_ENROLLMENT_SUCCESS"
    VOICE_ENROLLMENT_FAILURE = "VOICE_ENROLLMENT_FAILURE"
    VOICE_ENROLLMENT_PENDING = "VOICE_ENROLLMENT_PENDING"

    def visit(
        self,
        voice_enrollment_unknown_status: typing.Callable[[], T_Result],
        voice_enrollment_success: typing.Callable[[], T_Result],
        voice_enrollment_failure: typing.Callable[[], T_Result],
        voice_enrollment_pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus.VOICE_ENROLLMENT_UNKNOWN_STATUS:
            return voice_enrollment_unknown_status()
        if self is AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus.VOICE_ENROLLMENT_SUCCESS:
            return voice_enrollment_success()
        if self is AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus.VOICE_ENROLLMENT_FAILURE:
            return voice_enrollment_failure()
        if self is AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus.VOICE_ENROLLMENT_PENDING:
            return voice_enrollment_pending()
