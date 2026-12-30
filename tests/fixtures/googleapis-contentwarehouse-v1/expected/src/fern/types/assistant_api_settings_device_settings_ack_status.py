

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsDeviceSettingsAckStatus(enum.StrEnum):
    """
    LINT.ThenChange(//depot/google3/assistant/ui/assistant_device_settings_ui.proto)
    """

    ACK_COMPLETED = "ACK_COMPLETED"
    ACK_PENDING = "ACK_PENDING"

    def visit(
        self, ack_completed: typing.Callable[[], T_Result], ack_pending: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantApiSettingsDeviceSettingsAckStatus.ACK_COMPLETED:
            return ack_completed()
        if self is AssistantApiSettingsDeviceSettingsAckStatus.ACK_PENDING:
            return ack_pending()
