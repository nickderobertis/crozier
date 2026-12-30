

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType(enum.StrEnum):
    """
    Different event type may have different settings. For example: * SCHEDULED will have event_trigger_payload of cs/symbol:assistant.verticals.voice_shortcut.proto.Schedule * LOCATION will have event_trigger_payload of cs/symbol:assistant.verticals.voice_shortcut.proto.LocationTriggerEvent
    """

    UNKNOWN = "UNKNOWN"
    SCHEDULED = "SCHEDULED"
    LOCATION = "LOCATION"
    DEVICE_CONTROL = "DEVICE_CONTROL"
    DEVICE_SENSES = "DEVICE_SENSES"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        location: typing.Callable[[], T_Result],
        device_control: typing.Callable[[], T_Result],
        device_senses: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType.UNKNOWN:
            return unknown()
        if self is AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType.SCHEDULED:
            return scheduled()
        if self is AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType.LOCATION:
            return location()
        if self is AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType.DEVICE_CONTROL:
            return device_control()
        if self is AssistantVerticalsHomeautomationProtoCommonEventTriggerEventTriggerType.DEVICE_SENSES:
            return device_senses()
