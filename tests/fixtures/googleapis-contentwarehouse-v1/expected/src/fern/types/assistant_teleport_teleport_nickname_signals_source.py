

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantTeleportTeleportNicknameSignalsSource(enum.StrEnum):
    DEFAULT = "DEFAULT"
    GELLER = "GELLER"
    DEVICE_CAPABILITIES = "DEVICE_CAPABILITIES"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        geller: typing.Callable[[], T_Result],
        device_capabilities: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantTeleportTeleportNicknameSignalsSource.DEFAULT:
            return default()
        if self is AssistantTeleportTeleportNicknameSignalsSource.GELLER:
            return geller()
        if self is AssistantTeleportTeleportNicknameSignalsSource.DEVICE_CAPABILITIES:
            return device_capabilities()
