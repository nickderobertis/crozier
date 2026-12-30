

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode(enum.StrEnum):
    """
    Specifies which custom device actions should be enabled for this device model. This will only affect the behavior of intents corresponding to those from the Action Package of this project. If not specified, defaults to ENABLE_ALL.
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
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode.INTENT_MODE_UNSPECIFIED:
            return intent_mode_unspecified()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode.ENABLE_ALL:
            return enable_all()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode.ENABLE_ALL_AUTO_ACTIONS:
            return enable_all_auto_actions()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode.ENABLE_CONFIGURED_INTENTS_ONLY:
            return enable_configured_intents_only()
        if self is AssistantDevicesPlatformProtoDeviceActionCapabilityCustomIntentMode.PUNT_FOR_UNCONFIGURED_INTENTS:
            return punt_for_unconfigured_intents()
