

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType(enum.StrEnum):
    IDLE = "idle"
    DOWNLOADING = "downloading"
    INSTALLING = "installing"
    ERROR = "error"

    def visit(
        self,
        idle: typing.Callable[[], T_Result],
        downloading: typing.Callable[[], T_Result],
        installing: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType.IDLE:
            return idle()
        if self is GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType.DOWNLOADING:
            return downloading()
        if self is GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType.INSTALLING:
            return installing()
        if self is GetApiV2RobotCapabilitiesVoicePackManagementCapabilityResponseOperationStatusType.ERROR:
            return error()
