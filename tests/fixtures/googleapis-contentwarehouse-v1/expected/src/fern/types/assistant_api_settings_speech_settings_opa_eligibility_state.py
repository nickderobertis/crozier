

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsSpeechSettingsOpaEligibilityState(enum.StrEnum):
    """
    Stores if Assistant is available for the user's device/locale, where Enabled means it is available and disabled means it is not.
    """

    UNAVAILABLE = "UNAVAILABLE"
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    UNDECIDED = "UNDECIDED"
    OPA_DISABLED = "OPA_DISABLED"
    UNSUPPORTED_LOCALE = "UNSUPPORTED_LOCALE"
    INCOMPLETE = "INCOMPLETE"
    ENABLED_WITHOUT_OPA_AVAILABILITY = "ENABLED_WITHOUT_OPA_AVAILABILITY"

    def visit(
        self,
        unavailable: typing.Callable[[], T_Result],
        enabled: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
        undecided: typing.Callable[[], T_Result],
        opa_disabled: typing.Callable[[], T_Result],
        unsupported_locale: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
        enabled_without_opa_availability: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.UNAVAILABLE:
            return unavailable()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.ENABLED:
            return enabled()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.DISABLED:
            return disabled()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.UNDECIDED:
            return undecided()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.OPA_DISABLED:
            return opa_disabled()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.UNSUPPORTED_LOCALE:
            return unsupported_locale()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.INCOMPLETE:
            return incomplete()
        if self is AssistantApiSettingsSpeechSettingsOpaEligibilityState.ENABLED_WITHOUT_OPA_AVAILABILITY:
            return enabled_without_opa_availability()
