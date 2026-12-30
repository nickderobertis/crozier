

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus(enum.StrEnum):
    """
    Indicates whether the user's face has been successfully enrolled on this device. See go/face-match-server-design for more info.
    """

    UNKNOWN_STATUS = "UNKNOWN_STATUS"
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    PENDING = "PENDING"

    def visit(
        self,
        unknown_status: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus.UNKNOWN_STATUS:
            return unknown_status()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus.SUCCESS:
            return success()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus.FAILURE:
            return failure()
        if self is AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus.PENDING:
            return pending()
