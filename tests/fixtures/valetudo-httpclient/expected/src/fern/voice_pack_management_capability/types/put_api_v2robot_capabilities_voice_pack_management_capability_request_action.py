

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction(enum.StrEnum):
    DOWNLOAD = "download"

    def visit(self, download: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesVoicePackManagementCapabilityRequestAction.DOWNLOAD:
            return download()
