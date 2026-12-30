

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_hospitality_card_settings import AssistantApiSettingsHospitalityCardSettings
from .assistant_api_settings_hospitality_mode_branding import AssistantApiSettingsHospitalityModeBranding
from .assistant_api_settings_hospitality_mode_type import AssistantApiSettingsHospitalityModeType
from .assistant_api_timestamp import AssistantApiTimestamp


class AssistantApiSettingsHospitalityMode(UniversalBaseModel):
    """
    Hospitality mode config for the current device. go/hospitality-mode-design. Next ID: 17
    """

    aog_context_id: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="aogContextId"),
        pydantic.Field(
            alias="aogContextId",
            description="List of AOG app context ids that are linked to this device. These apps will have access to the structure information for the device.",
        ),
    ] = None
    """
    List of AOG app context ids that are linked to this device. These apps will have access to the structure information for the device.
    """

    aog_invocation_phrase: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aogInvocationPhrase"),
        pydantic.Field(
            alias="aogInvocationPhrase",
            description='Invocation phrase for hotel\'s AoG action. Used for ZS promotion card and "talk to my hotel" rewrites. Setting this to an empty value will mark it unset.',
        ),
    ] = None
    """
    Invocation phrase for hotel's AoG action. Used for ZS promotion card and "talk to my hotel" rewrites. Setting this to an empty value will mark it unset.
    """

    branding: typing.Optional[AssistantApiSettingsHospitalityModeBranding] = None
    card_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsHospitalityCardSettings],
        FieldMetadata(alias="cardSettings"),
        pydantic.Field(alias="cardSettings"),
    ] = None
    device_clear_request: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="deviceClearRequest"),
        pydantic.Field(
            alias="deviceClearRequest", description="The time when we received a request to reset the device."
        ),
    ] = None
    """
    The time when we received a request to reset the device.
    """

    dialog_ttl_override_micros: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dialogTtlOverrideMicros"),
        pydantic.Field(
            alias="dialogTtlOverrideMicros",
            description="Should the dialog have a shorter ttl. See go/ipp-consumer-prd#heading=h.ibu9b1ysdl4t and go/interpreter-device-clear#bookmark=id.hw8ey1bzjadn for context.",
        ),
    ] = None
    """
    Should the dialog have a shorter ttl. See go/ipp-consumer-prd#heading=h.ibu9b1ysdl4t and go/interpreter-device-clear#bookmark=id.hw8ey1bzjadn for context.
    """

    enterprise_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="enterpriseId"),
        pydantic.Field(
            alias="enterpriseId",
            description="Identifier for the enterprise which owns the device. Setting this to an empty value will mark it unset.",
        ),
    ] = None
    """
    Identifier for the enterprise which owns the device. Setting this to an empty value will mark it unset.
    """

    hospitality_mode_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hospitalityModeEnabled"),
        pydantic.Field(
            alias="hospitalityModeEnabled", description="Indicates whether this device is in the hospitality mode."
        ),
    ] = None
    """
    Indicates whether this device is in the hospitality mode.
    """

    last_device_clear: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="lastDeviceClear"),
        pydantic.Field(
            alias="lastDeviceClear",
            description="Last time the device was cleared and placed in hospitality mode. Will be set when the switch is toggled on and reset when a guest checks out. On the device this triggers removing alarms, timers, etc.",
        ),
    ] = None
    """
    Last time the device was cleared and placed in hospitality mode. Will be set when the switch is toggled on and reset when a guest checks out. On the device this triggers removing alarms, timers, etc.
    """

    last_modified_timestamp: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="lastModifiedTimestamp"),
        pydantic.Field(
            alias="lastModifiedTimestamp", description="Indicates when hospitality settings were last updated."
        ),
    ] = None
    """
    Indicates when hospitality settings were last updated.
    """

    last_welcomed: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="lastWelcomed"),
        pydantic.Field(
            alias="lastWelcomed",
            description="Last time the welcome message was played for the guest. If last_welcomed < welcome_request, the message should be replayed and this time set.",
        ),
    ] = None
    """
    Last time the welcome message was played for the guest. If last_welcomed < welcome_request, the message should be replayed and this time set.
    """

    manual_reset_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="manualResetRequired"),
        pydantic.Field(
            alias="manualResetRequired",
            description="Indicates whether or not the device must be reset manually (by voice or touch), as opposed to being automatically reset. go/hospitality-manual-reset",
        ),
    ] = None
    """
    Indicates whether or not the device must be reset manually (by voice or touch), as opposed to being automatically reset. go/hospitality-manual-reset
    """

    promoted_languages: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="promotedLanguages"),
        pydantic.Field(
            alias="promotedLanguages",
            description='In order promoted languages for interpreter devices. This represents languages by BCP-47 language strings, such as "en", "en-US", "fr", "fr-CA", "sr-Latn", "zh-Hans-CN", "zh-Hant-HK",etc.',
        ),
    ] = None
    """
    In order promoted languages for interpreter devices. This represents languages by BCP-47 language strings, such as "en", "en-US", "fr", "fr-CA", "sr-Latn", "zh-Hans-CN", "zh-Hant-HK",etc.
    """

    type: typing.Optional[AssistantApiSettingsHospitalityModeType] = None
    verbal_reset_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="verbalResetSupported"),
        pydantic.Field(
            alias="verbalResetSupported",
            description="Whether we allow users to initiate clearing the device verbally. We generally allow this for private devices and not for public ones.",
        ),
    ] = None
    """
    Whether we allow users to initiate clearing the device verbally. We generally allow this for private devices and not for public ones.
    """

    welcome_request: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimestamp],
        FieldMetadata(alias="welcomeRequest"),
        pydantic.Field(alias="welcomeRequest", description="The time when we received a request to welcome the user."),
    ] = None
    """
    The time when we received a request to welcome the user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
