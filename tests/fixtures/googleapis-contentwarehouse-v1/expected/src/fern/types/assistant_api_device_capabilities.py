

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_android_intent_capabilities import AssistantApiAndroidIntentCapabilities
from .assistant_api_audio_input import AssistantApiAudioInput
from .assistant_api_audio_output import AssistantApiAudioOutput
from .assistant_api_bluetooth_capabilities import AssistantApiBluetoothCapabilities
from .assistant_api_call_capabilities import AssistantApiCallCapabilities
from .assistant_api_camera_capabilities import AssistantApiCameraCapabilities
from .assistant_api_cast_capabilities import AssistantApiCastCapabilities
from .assistant_api_communication_ui_capabilities import AssistantApiCommunicationUiCapabilities
from .assistant_api_contact_lookup_capabilities import AssistantApiContactLookupCapabilities
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .assistant_api_core_types_surface_identity import AssistantApiCoreTypesSurfaceIdentity
from .assistant_api_data_validate_capabilities import AssistantApiDataValidateCapabilities
from .assistant_api_device_capabilities_assistant_capability import AssistantApiDeviceCapabilitiesAssistantCapability
from .assistant_api_device_capabilities_car_ux_restrictions_item import (
    AssistantApiDeviceCapabilitiesCarUxRestrictionsItem,
)
from .assistant_api_device_capabilities_device_ux_mode import AssistantApiDeviceCapabilitiesDeviceUxMode
from .assistant_api_device_capabilities_notification_capabilities import (
    AssistantApiDeviceCapabilitiesNotificationCapabilities,
)
from .assistant_api_device_capabilities_pop_on_lockscreen_capability import (
    AssistantApiDeviceCapabilitiesPopOnLockscreenCapability,
)
from .assistant_api_device_capabilities_safety_restrictions import AssistantApiDeviceCapabilitiesSafetyRestrictions
from .assistant_api_jwn_capabilities import AssistantApiJwnCapabilities
from .assistant_api_lens_perception_capabilities import AssistantApiLensPerceptionCapabilities
from .assistant_api_location_capabilities import AssistantApiLocationCapabilities
from .assistant_api_logging_only_data import AssistantApiLoggingOnlyData
from .assistant_api_message_capabilities import AssistantApiMessageCapabilities
from .assistant_api_movement_capabilities import AssistantApiMovementCapabilities
from .assistant_api_notification_output_restrictions import AssistantApiNotificationOutputRestrictions
from .assistant_api_output_restrictions import AssistantApiOutputRestrictions
from .assistant_api_screen_capabilities import AssistantApiScreenCapabilities
from .assistant_api_soda_capabilities import AssistantApiSodaCapabilities
from .assistant_api_software_capabilities import AssistantApiSoftwareCapabilities
from .assistant_api_speech_capabilities import AssistantApiSpeechCapabilities
from .assistant_api_system_notification_restrictions import AssistantApiSystemNotificationRestrictions
from .assistant_api_third_party_capabilities import AssistantApiThirdPartyCapabilities


class AssistantApiDeviceCapabilities(UniversalBaseModel):
    """
    This message describes roughly what a surface is capable of doing and metadata around those capabilities. These capabilities are determined based on: - device hardware - software - status (e.g. volume level, battery percentage) These capabilities refer to the surface and not the physical device. The list of supported surfaces can be found in the assistant.api.core_types.SurfaceType enum. A surface's capabilities can differ from the device's. An example would be ANDROID_ALLO running on Pixel. Allo does not support AudioInput while the Pixel does. In this case, audio_input will be set to false for Assistant Allo requests while it might be set to true for OPA_NEXUS requests. Next ID: 37
    """

    android_intent_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiAndroidIntentCapabilities],
        FieldMetadata(alias="androidIntentCapabilities"),
        pydantic.Field(alias="androidIntentCapabilities", description="Capabilites related to Android intent support."),
    ] = None
    """
    Capabilites related to Android intent support.
    """

    assistant_capability: typing_extensions.Annotated[
        typing.Optional[AssistantApiDeviceCapabilitiesAssistantCapability],
        FieldMetadata(alias="assistantCapability"),
        pydantic.Field(alias="assistantCapability", description="Capabilities if surface supports Google Assistant."),
    ] = None
    """
    Capabilities if surface supports Google Assistant.
    """

    audio_input: typing_extensions.Annotated[
        typing.Optional[AssistantApiAudioInput],
        FieldMetadata(alias="audioInput"),
        pydantic.Field(
            alias="audioInput",
            description="These capabilities are scoped to the ability to gather audio. It includes information like the type of audio that can be gathered (e.g. public, private).",
        ),
    ] = None
    """
    These capabilities are scoped to the ability to gather audio. It includes information like the type of audio that can be gathered (e.g. public, private).
    """

    audio_output: typing_extensions.Annotated[
        typing.Optional[AssistantApiAudioOutput],
        FieldMetadata(alias="audioOutput"),
        pydantic.Field(
            alias="audioOutput",
            description="These capabilities are scoped to the ability to play audio. It includes information like the type of audio that can be played (e.g. public, private).",
        ),
    ] = None
    """
    These capabilities are scoped to the ability to play audio. It includes information like the type of audio that can be played (e.g. public, private).
    """

    bluetooth_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiBluetoothCapabilities],
        FieldMetadata(alias="bluetoothCapabilities"),
        pydantic.Field(
            alias="bluetoothCapabilities", description="Bluetooth capabilities related to usage of a feature."
        ),
    ] = None
    """
    Bluetooth capabilities related to usage of a feature.
    """

    call_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiCallCapabilities],
        FieldMetadata(alias="callCapabilities"),
        pydantic.Field(
            alias="callCapabilities", description="The call capabilities of this device. go/call-capabilities"
        ),
    ] = None
    """
    The call capabilities of this device. go/call-capabilities
    """

    camera: typing.Optional[AssistantApiCameraCapabilities] = pydantic.Field(default=None)
    """
    These capabilities are scoped to the camera abilities of this device.
    """

    car_ux_restrictions: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiDeviceCapabilitiesCarUxRestrictionsItem]],
        FieldMetadata(alias="carUxRestrictions"),
        pydantic.Field(alias="carUxRestrictions", description="UX restrictions for Auto."),
    ] = None
    """
    UX restrictions for Auto.
    """

    cast: typing.Optional[AssistantApiCastCapabilities] = pydantic.Field(default=None)
    """
    These capabilities are scoped to the cast abilities of this device.
    """

    communication_ui_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiCommunicationUiCapabilities],
        FieldMetadata(alias="communicationUiCapabilities"),
        pydantic.Field(alias="communicationUiCapabilities"),
    ] = None
    contact_lookup_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiContactLookupCapabilities],
        FieldMetadata(alias="contactLookupCapabilities"),
        pydantic.Field(alias="contactLookupCapabilities"),
    ] = None
    data_validate_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiDataValidateCapabilities],
        FieldMetadata(alias="dataValidateCapabilities"),
        pydantic.Field(alias="dataValidateCapabilities"),
    ] = None
    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="This is the same device id that is specified in the conversation protocol and should be unique to each device/user/model combination. For example, if a request is coming from a watch through AGSA the watch and AGSA should have different device_ids. Note: this field should only be used to determine which device the capabilities belong to and not to access the id of the device. Instead DeviceProperties should be used and accessed through ParamsAccessor.",
        ),
    ] = None
    """
    This is the same device id that is specified in the conversation protocol and should be unique to each device/user/model combination. For example, if a request is coming from a watch through AGSA the watch and AGSA should have different device_ids. Note: this field should only be used to determine which device the capabilities belong to and not to access the id of the device. Instead DeviceProperties should be used and accessed through ParamsAccessor.
    """

    device_ux_mode: typing_extensions.Annotated[
        typing.Optional[AssistantApiDeviceCapabilitiesDeviceUxMode],
        FieldMetadata(alias="deviceUxMode"),
        pydantic.Field(alias="deviceUxMode", description="Capabilities related to Android tablet UX experience."),
    ] = None
    """
    Capabilities related to Android tablet UX experience.
    """

    has_voice_telephony: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasVoiceTelephony"),
        pydantic.Field(
            alias="hasVoiceTelephony",
            description="Indicates that the device has connection to cellular network that allows it to make voice calls. This is distinct from device just being capable of voice telephony, because the device can be capable yet miss the suitable SIM card (for example, it could miss SIM card altogether, or have data-only SIM card).",
        ),
    ] = None
    """
    Indicates that the device has connection to cellular network that allows it to make voice calls. This is distinct from device just being capable of voice telephony, because the device can be capable yet miss the suitable SIM card (for example, it could miss SIM card altogether, or have data-only SIM card).
    """

    jwn_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiJwnCapabilities],
        FieldMetadata(alias="jwnCapabilities"),
        pydantic.Field(
            alias="jwnCapabilities",
            description="Indicates if the client supports Javascript Whatsnext (go/jwn). Also contains the Jwn libraries present on the client along with their versions.",
        ),
    ] = None
    """
    Indicates if the client supports Javascript Whatsnext (go/jwn). Also contains the Jwn libraries present on the client along with their versions.
    """

    lens_perception_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiLensPerceptionCapabilities],
        FieldMetadata(alias="lensPerceptionCapabilities"),
        pydantic.Field(
            alias="lensPerceptionCapabilities",
            description="Capabilities related to Lens Perception, i.e. image understanding. See go/lens-perception-sdk.",
        ),
    ] = None
    """
    Capabilities related to Lens Perception, i.e. image understanding. See go/lens-perception-sdk.
    """

    location: typing.Optional[AssistantApiLocationCapabilities] = pydantic.Field(default=None)
    """
    These capabilities are scoped to the location abilities of this device.
    """

    logging_only_data: typing_extensions.Annotated[
        typing.Optional[AssistantApiLoggingOnlyData],
        FieldMetadata(alias="loggingOnlyData"),
        pydantic.Field(
            alias="loggingOnlyData",
            description="Data which is produced for logging and debugging. Servers MUST NOT use this for any other purposes, such as branching on it.",
        ),
    ] = None
    """
    Data which is produced for logging and debugging. Servers MUST NOT use this for any other purposes, such as branching on it.
    """

    message_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiMessageCapabilities],
        FieldMetadata(alias="messageCapabilities"),
        pydantic.Field(alias="messageCapabilities"),
    ] = None
    movement: typing.Optional[AssistantApiMovementCapabilities] = pydantic.Field(default=None)
    """
    These capabilities are scoped to abilities of the device to move around.
    """

    notification_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiDeviceCapabilitiesNotificationCapabilities],
        FieldMetadata(alias="notificationCapabilities"),
        pydantic.Field(
            alias="notificationCapabilities",
            description="DEPRECATED: Use SystemNotificationRestrictions instead. Specifies whether the surface is able to display notifications. This field is superficially similar to ProactiveNotificationOutput, but unlike that field which tracks a per-user preference on the OPA side, this field captures whether the surface is capable of displaying notifications.",
        ),
    ] = None
    """
    DEPRECATED: Use SystemNotificationRestrictions instead. Specifies whether the surface is able to display notifications. This field is superficially similar to ProactiveNotificationOutput, but unlike that field which tracks a per-user preference on the OPA side, this field captures whether the surface is capable of displaying notifications.
    """

    notification_output_restrictions: typing_extensions.Annotated[
        typing.Optional[AssistantApiNotificationOutputRestrictions],
        FieldMetadata(alias="notificationOutputRestrictions"),
        pydantic.Field(
            alias="notificationOutputRestrictions",
            description="Settings, that reflect whether a specific notification type is allowed for current device, e.g. if the user opted out from notification category or category group. This settings are server-side stored and evaluated unlike SystemNotificationRestrictions field.",
        ),
    ] = None
    """
    Settings, that reflect whether a specific notification type is allowed for current device, e.g. if the user opted out from notification category or category group. This settings are server-side stored and evaluated unlike SystemNotificationRestrictions field.
    """

    output_restrictions: typing_extensions.Annotated[
        typing.Optional[AssistantApiOutputRestrictions],
        FieldMetadata(alias="outputRestrictions"),
        pydantic.Field(
            alias="outputRestrictions",
            description="These are user configured restrictions indicating what the device is allowed to output from the privacy point of view.",
        ),
    ] = None
    """
    These are user configured restrictions indicating what the device is allowed to output from the privacy point of view.
    """

    pop_on_lockscreen_capability: typing_extensions.Annotated[
        typing.Optional[AssistantApiDeviceCapabilitiesPopOnLockscreenCapability],
        FieldMetadata(alias="popOnLockscreenCapability"),
        pydantic.Field(alias="popOnLockscreenCapability", description="Capability to support Pop on lockscreen."),
    ] = None
    """
    Capability to support Pop on lockscreen.
    """

    safety_restrictions: typing_extensions.Annotated[
        typing.Optional[AssistantApiDeviceCapabilitiesSafetyRestrictions],
        FieldMetadata(alias="safetyRestrictions"),
        pydantic.Field(
            alias="safetyRestrictions", description="Indicates if the client has safety related restriction."
        ),
    ] = None
    """
    Indicates if the client has safety related restriction.
    """

    screen: typing.Optional[AssistantApiScreenCapabilities] = pydantic.Field(default=None)
    """
    These capabilities are scoped to the ability to see and interact with the Assistant through a screen. If the device has no screen it should send an empty ScreenCapabilities. Sending no ScreenCapabilities will cause this to be overridden with the surface default.
    """

    soda_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiSodaCapabilities],
        FieldMetadata(alias="sodaCapabilities"),
        pydantic.Field(alias="sodaCapabilities", description="Capabilities related to SODA (Speech On-Device API)."),
    ] = None
    """
    Capabilities related to SODA (Speech On-Device API).
    """

    software: typing.Optional[AssistantApiSoftwareCapabilities] = pydantic.Field(default=None)
    """
    These capabilities are scoped to the software available on the device as well as the set of supported Assistant features.
    """

    speech_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiSpeechCapabilities],
        FieldMetadata(alias="speechCapabilities"),
        pydantic.Field(
            alias="speechCapabilities", description="DEPRECATED Capabilities related to speech detection on devices."
        ),
    ] = None
    """
    DEPRECATED Capabilities related to speech detection on devices.
    """

    supported_locale: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="supportedLocale"),
        pydantic.Field(
            alias="supportedLocale",
            description="Locales supported by assistant settings for speaking and display. This is independent from device language that is defined in device setting. New locales are added based on rollout, whitelist and app version releases because older versions does not have model support. Currently supported locale list differs by surface type.",
        ),
    ] = None
    """
    Locales supported by assistant settings for speaking and display. This is independent from device language that is defined in device setting. New locales are added based on rollout, whitelist and app version releases because older versions does not have model support. Currently supported locale list differs by surface type.
    """

    surface_identity: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesSurfaceIdentity],
        FieldMetadata(alias="surfaceIdentity"),
        pydantic.Field(
            alias="surfaceIdentity", description="The set of information that helps the server identify the surface."
        ),
    ] = None
    """
    The set of information that helps the server identify the surface.
    """

    surface_type_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="surfaceTypeString"),
        pydantic.Field(
            alias="surfaceTypeString",
            description="DEPRECATED. surface_identity field below already contains this information. The device's surface type. This is the string version of the assistant.api.core_types.SurfaceType enum. The server should not use this field, rather it should use the SurfaceType value derived from this string.",
        ),
    ] = None
    """
    DEPRECATED. surface_identity field below already contains this information. The device's surface type. This is the string version of the assistant.api.core_types.SurfaceType enum. The server should not use this field, rather it should use the SurfaceType value derived from this string.
    """

    system_notification_restrictions: typing_extensions.Annotated[
        typing.Optional[AssistantApiSystemNotificationRestrictions],
        FieldMetadata(alias="systemNotificationRestrictions"),
        pydantic.Field(
            alias="systemNotificationRestrictions",
            description="Restrictions related to system-level notifications. This field is superficially similar to ProactiveNotificationOutput, but unlike that field which tracks a per-user preference on the OPA side, this field captures system level notifications restrictions. This field is not stored and is merged to capabilities from conversation params. It exists mostly for logging purposes of android channel state and global app-level notification opt out.",
        ),
    ] = None
    """
    Restrictions related to system-level notifications. This field is superficially similar to ProactiveNotificationOutput, but unlike that field which tracks a per-user preference on the OPA side, this field captures system level notifications restrictions. This field is not stored and is merged to capabilities from conversation params. It exists mostly for logging purposes of android channel state and global app-level notification opt out.
    """

    third_party_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiThirdPartyCapabilities],
        FieldMetadata(alias="thirdPartyCapabilities"),
        pydantic.Field(alias="thirdPartyCapabilities", description="Capabilities related to third party integration."),
    ] = None
    """
    Capabilities related to third party integration.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
