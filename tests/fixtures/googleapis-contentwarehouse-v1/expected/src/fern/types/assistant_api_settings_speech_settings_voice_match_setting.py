

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsSpeechSettingsVoiceMatchSetting(enum.StrEnum):
    """
    Stores the hotword/voice match setting status for the locales which support voice match.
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
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.UNAVAILABLE:
            return unavailable()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.ENABLED:
            return enabled()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.DISABLED:
            return disabled()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.UNDECIDED:
            return undecided()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.OPA_DISABLED:
            return opa_disabled()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.UNSUPPORTED_LOCALE:
            return unsupported_locale()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.INCOMPLETE:
            return incomplete()
        if self is AssistantApiSettingsSpeechSettingsVoiceMatchSetting.ENABLED_WITHOUT_OPA_AVAILABILITY:
            return enabled_without_opa_availability()
