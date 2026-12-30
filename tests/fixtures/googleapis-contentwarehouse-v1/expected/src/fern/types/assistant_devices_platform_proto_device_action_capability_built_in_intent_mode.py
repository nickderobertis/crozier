

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode(enum.StrEnum):
    """
    Specifies behavior for built-in device actions for this device model. If not specified, defaults to ENABLE_CONFIGURED_INTENTS_ONLY.
    """

    INTENT_MODE_UNSPECIFIED = "INTENT_MODE_UNSPECIFIED"
    ENABLE_ALL = "ENABLE_ALL"
    ENABLE_ALL_AUTO_ACTIONS = "ENABLE_ALL_AUTO_ACTIONS"
    ENABLE_CONFIGURED_INTENTS_ONLY = "ENABLE_CONFIGURED_INTENTS_ONLY"
    PUNT_FOR_UNCONFIGURED_INTENTS = "PUNT_FOR_UNCONFIGURED_INTENTS"

    def visit(
        self,
        intent_mode_unspecified: typing.Callable[[], T_Result],
        enable_all: typing.Callable[[], T_Result],
        enable_all_auto_actions: typing.Callable[[], T_Result],
        enable_configured_intents_only: typing.Callable[[], T_Result],
        punt_for_unconfigured_intents: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode.INTENT_MODE_UNSPECIFIED:
            return intent_mode_unspecified()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode.ENABLE_ALL:
            return enable_all()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode.ENABLE_ALL_AUTO_ACTIONS:
            return enable_all_auto_actions()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode.ENABLE_CONFIGURED_INTENTS_ONLY:
            return enable_configured_intents_only()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityBuiltInIntentMode.PUNT_FOR_UNCONFIGURED_INTENTS:
            return punt_for_unconfigured_intents()
