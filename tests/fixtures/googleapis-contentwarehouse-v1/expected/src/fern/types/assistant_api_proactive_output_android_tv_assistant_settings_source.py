

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiProactiveOutputAndroidTvAssistantSettingsSource(enum.StrEnum):
    """
    For ANDROID_TV devices, the location that this setting was last changed from. Note: this structure allows to extend to more per-vertical bits in the future.
    """

    NOT_SET = "NOT_SET"
    FIRST_SCREEN_DEVICE_OOBE = "FIRST_SCREEN_DEVICE_OOBE"
    FIRST_SCREEN_KATNISS_OOBE = "FIRST_SCREEN_KATNISS_OOBE"
    FIRST_SCREEN_DELEGATION_OOBE = "FIRST_SCREEN_DELEGATION_OOBE"
    FIRST_SCREEN_FIXER_JOB = "FIRST_SCREEN_FIXER_JOB"
    FIRST_SCREEN_FCM_JOB = "FIRST_SCREEN_FCM_JOB"
    FIRST_SCREEN_HOME_GRAPH_JOB = "FIRST_SCREEN_HOME_GRAPH_JOB"
    FIRST_SCREEN_PERSONAL_BIT = "FIRST_SCREEN_PERSONAL_BIT"
    FIRST_SCREEN_VOICE_INPUT_BIT = "FIRST_SCREEN_VOICE_INPUT_BIT"
    FIRST_SCREEN_OTHER = "FIRST_SCREEN_OTHER"
    SECOND_SCREEN_AGSA = "SECOND_SCREEN_AGSA"
    SECOND_SCREEN_GHA_IOS = "SECOND_SCREEN_GHA_IOS"
    SECOND_SCREEN_GHA_ANDROID = "SECOND_SCREEN_GHA_ANDROID"

    def visit(
        self,
        not_set: typing.Callable[[], T_Result],
        first_screen_device_oobe: typing.Callable[[], T_Result],
        first_screen_katniss_oobe: typing.Callable[[], T_Result],
        first_screen_delegation_oobe: typing.Callable[[], T_Result],
        first_screen_fixer_job: typing.Callable[[], T_Result],
        first_screen_fcm_job: typing.Callable[[], T_Result],
        first_screen_home_graph_job: typing.Callable[[], T_Result],
        first_screen_personal_bit: typing.Callable[[], T_Result],
        first_screen_voice_input_bit: typing.Callable[[], T_Result],
        first_screen_other: typing.Callable[[], T_Result],
        second_screen_agsa: typing.Callable[[], T_Result],
        second_screen_gha_ios: typing.Callable[[], T_Result],
        second_screen_gha_android: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.NOT_SET:
            return not_set()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_DEVICE_OOBE:
            return first_screen_device_oobe()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_KATNISS_OOBE:
            return first_screen_katniss_oobe()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_DELEGATION_OOBE:
            return first_screen_delegation_oobe()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_FIXER_JOB:
            return first_screen_fixer_job()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_FCM_JOB:
            return first_screen_fcm_job()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_HOME_GRAPH_JOB:
            return first_screen_home_graph_job()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_PERSONAL_BIT:
            return first_screen_personal_bit()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_VOICE_INPUT_BIT:
            return first_screen_voice_input_bit()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.FIRST_SCREEN_OTHER:
            return first_screen_other()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.SECOND_SCREEN_AGSA:
            return second_screen_agsa()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.SECOND_SCREEN_GHA_IOS:
            return second_screen_gha_ios()
        if self is AssistantApiProactiveOutputAndroidTvAssistantSettingsSource.SECOND_SCREEN_GHA_ANDROID:
            return second_screen_gha_android()
