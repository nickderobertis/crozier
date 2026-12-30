

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsSpeechSettingsHotwordSetting(enum.StrEnum):
    """
    Stores hotword setting status for the locales which don't support voice match.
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
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.UNAVAILABLE:
            return unavailable()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.ENABLED:
            return enabled()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.DISABLED:
            return disabled()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.UNDECIDED:
            return undecided()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.OPA_DISABLED:
            return opa_disabled()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.UNSUPPORTED_LOCALE:
            return unsupported_locale()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.INCOMPLETE:
            return incomplete()
        if self is AssistantApiSettingsSpeechSettingsHotwordSetting.ENABLED_WITHOUT_OPA_AVAILABILITY:
            return enabled_without_opa_availability()
