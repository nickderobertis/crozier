

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_speech_settings_hotword_in_navigation_enabled import (
    AssistantApiSettingsSpeechSettingsHotwordInNavigationEnabled,
)
from .assistant_api_settings_speech_settings_hotword_setting import AssistantApiSettingsSpeechSettingsHotwordSetting
from .assistant_api_settings_speech_settings_opa_eligibility_state import (
    AssistantApiSettingsSpeechSettingsOpaEligibilityState,
)
from .assistant_api_settings_speech_settings_voice_match_setting import (
    AssistantApiSettingsSpeechSettingsVoiceMatchSetting,
)


class AssistantApiSettingsSpeechSettings(UniversalBaseModel):
    """
    Settings related to speech detection. See go/hotword-settings-on-cloud for more info. Next ID: 16
    """

    continued_conversation_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="continuedConversationEnabled"),
        pydantic.Field(
            alias="continuedConversationEnabled",
            description="Indicates whether Continued Conversation is enabled for this device.",
        ),
    ] = None
    """
    Indicates whether Continued Conversation is enabled for this device.
    """

    device_model_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelType"),
        pydantic.Field(alias="deviceModelType", description="Stores the device model type e.g Pixel."),
    ] = None
    """
    Stores the device model type e.g Pixel.
    """

    dsp_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="dspAvailable"),
        pydantic.Field(
            alias="dspAvailable", description="Whether the device has DSP chip to enable always on hotword detection."
        ),
    ] = None
    """
    Whether the device has DSP chip to enable always on hotword detection.
    """

    hotword_in_navigation_enabled: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechSettingsHotwordInNavigationEnabled],
        FieldMetadata(alias="hotwordInNavigationEnabled"),
        pydantic.Field(
            alias="hotwordInNavigationEnabled",
            description="Whether hotword has been enabled by the user during navigation.",
        ),
    ] = None
    """
    Whether hotword has been enabled by the user during navigation.
    """

    hotword_setting: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechSettingsHotwordSetting],
        FieldMetadata(alias="hotwordSetting"),
        pydantic.Field(
            alias="hotwordSetting",
            description="Stores hotword setting status for the locales which don't support voice match.",
        ),
    ] = None
    """
    Stores hotword setting status for the locales which don't support voice match.
    """

    lockscreen_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lockscreenEnabled"),
        pydantic.Field(
            alias="lockscreenEnabled", description="Whether pin/pattern lockscreen has been enabled by the user."
        ),
    ] = None
    """
    Whether pin/pattern lockscreen has been enabled by the user.
    """

    opa_eligibility_state: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechSettingsOpaEligibilityState],
        FieldMetadata(alias="opaEligibilityState"),
        pydantic.Field(
            alias="opaEligibilityState",
            description="Stores if Assistant is available for the user's device/locale, where Enabled means it is available and disabled means it is not.",
        ),
    ] = None
    """
    Stores if Assistant is available for the user's device/locale, where Enabled means it is available and disabled means it is not.
    """

    opa_eligible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="opaEligible"),
        pydantic.Field(
            alias="opaEligible",
            description="Stores if Assistant is available for the user's device/locale. Deprecated as bools do not give accurate true/false ratios due to old clients reporting the default value.",
        ),
    ] = None
    """
    Stores if Assistant is available for the user's device/locale. Deprecated as bools do not give accurate true/false ratios due to old clients reporting the default value.
    """

    sdk_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sdkVersion"),
        pydantic.Field(
            alias="sdkVersion",
            description="Stores the Android SDK version. This comes from android.os.Build.VERSION.SDK_INT.",
        ),
    ] = None
    """
    Stores the Android SDK version. This comes from android.os.Build.VERSION.SDK_INT.
    """

    speaker_id_model_present: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="speakerIdModelPresent"),
        pydantic.Field(alias="speakerIdModelPresent", description="Whether speaker ID model is present for the user."),
    ] = None
    """
    Whether speaker ID model is present for the user.
    """

    speaker_id_recognition_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="speakerIdRecognitionEnabled"),
        pydantic.Field(
            alias="speakerIdRecognitionEnabled",
            description="Indicates whether the user has enabled speaker-id (fromAnyScreen/alwaysOn) for this device. Deprecated - use voice_match_setting instead",
        ),
    ] = None
    """
    Indicates whether the user has enabled speaker-id (fromAnyScreen/alwaysOn) for this device. Deprecated - use voice_match_setting instead
    """

    trusted_voice_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="trustedVoiceEnabled"),
        pydantic.Field(
            alias="trustedVoiceEnabled",
            description="Indicates whether the user has enabled trusted voice for this device.",
        ),
    ] = None
    """
    Indicates whether the user has enabled trusted voice for this device.
    """

    unlock_with_hotword_available: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="unlockWithHotwordAvailable"),
        pydantic.Field(
            alias="unlockWithHotwordAvailable",
            description="A bool indicating whether device supports unlocking device with hotword.",
        ),
    ] = None
    """
    A bool indicating whether device supports unlocking device with hotword.
    """

    user_migrated_to_declined: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="userMigratedToDeclined"),
        pydantic.Field(
            alias="userMigratedToDeclined",
            description="Stores if user was migrated from undecided to declined as apart of Mariko project. Used for potential growth targeting.",
        ),
    ] = None
    """
    Stores if user was migrated from undecided to declined as apart of Mariko project. Used for potential growth targeting.
    """

    voice_match_setting: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechSettingsVoiceMatchSetting],
        FieldMetadata(alias="voiceMatchSetting"),
        pydantic.Field(
            alias="voiceMatchSetting",
            description="Stores the hotword/voice match setting status for the locales which support voice match.",
        ),
    ] = None
    """
    Stores the hotword/voice match setting status for the locales which support voice match.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
