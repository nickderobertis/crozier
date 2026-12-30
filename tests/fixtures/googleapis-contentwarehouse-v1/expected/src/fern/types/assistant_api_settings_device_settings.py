

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .assistant_api_core_types_location_coordinates import AssistantApiCoreTypesLocationCoordinates
from .assistant_api_core_types_surface_type import AssistantApiCoreTypesSurfaceType
from .assistant_api_device_capabilities import AssistantApiDeviceCapabilities
from .assistant_api_settings_ambient_settings import AssistantApiSettingsAmbientSettings
from .assistant_api_settings_auto_framing_settings import AssistantApiSettingsAutoFramingSettings
from .assistant_api_settings_device_logs_opt_in import AssistantApiSettingsDeviceLogsOptIn
from .assistant_api_settings_device_settings_ack_status import AssistantApiSettingsDeviceSettingsAckStatus
from .assistant_api_settings_device_settings_colocation_status import AssistantApiSettingsDeviceSettingsColocationStatus
from .assistant_api_settings_device_settings_cross_surface_availability import (
    AssistantApiSettingsDeviceSettingsCrossSurfaceAvailability,
)
from .assistant_api_settings_device_settings_face_enrollment_errors_item import (
    AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem,
)
from .assistant_api_settings_device_settings_face_enrollment_status import (
    AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus,
)
from .assistant_api_settings_device_settings_hotword_sensitivity import (
    AssistantApiSettingsDeviceSettingsHotwordSensitivity,
)
from .assistant_api_settings_device_settings_type import AssistantApiSettingsDeviceSettingsType
from .assistant_api_settings_device_settings_voice_enrollment_status import (
    AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus,
)
from .assistant_api_settings_device_supervision_settings import AssistantApiSettingsDeviceSupervisionSettings
from .assistant_api_settings_gcm_settings import AssistantApiSettingsGcmSettings
from .assistant_api_settings_home_graph_data import AssistantApiSettingsHomeGraphData
from .assistant_api_settings_hospitality_mode import AssistantApiSettingsHospitalityMode
from .assistant_api_settings_hotword_threshold_adjustment_factor import (
    AssistantApiSettingsHotwordThresholdAdjustmentFactor,
)
from .assistant_api_settings_internal_ancillary_device_id import AssistantApiSettingsInternalAncillaryDeviceId
from .assistant_api_settings_internal_version import AssistantApiSettingsInternalVersion
from .assistant_api_settings_kids_mode import AssistantApiSettingsKidsMode
from .assistant_api_settings_linked_user import AssistantApiSettingsLinkedUser
from .assistant_api_settings_marketplace_disclosure import AssistantApiSettingsMarketplaceDisclosure
from .assistant_api_settings_masquerade_mode import AssistantApiSettingsMasqueradeMode
from .assistant_api_settings_notification_profile import AssistantApiSettingsNotificationProfile
from .assistant_api_settings_on_device_app_settings import AssistantApiSettingsOnDeviceAppSettings
from .assistant_api_settings_personalization_metadata import AssistantApiSettingsPersonalizationMetadata
from .assistant_api_settings_polite_mode import AssistantApiSettingsPoliteMode
from .assistant_api_settings_reauth_trusted_device_settings import AssistantApiSettingsReauthTrustedDeviceSettings
from .assistant_api_settings_speech_output_settings import AssistantApiSettingsSpeechOutputSettings
from .assistant_api_settings_speech_settings import AssistantApiSettingsSpeechSettings
from .assistant_api_settings_tethered_info import AssistantApiSettingsTetheredInfo
from .assistant_api_time_zone import AssistantApiTimeZone
from .geostore_feature_proto import GeostoreFeatureProto


class AssistantApiSettingsDeviceSettings(UniversalBaseModel):
    """
    Next ID: 73
    """

    ack_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSettingsAckStatus],
        FieldMetadata(alias="ackStatus"),
        pydantic.Field(
            alias="ackStatus",
            description="LINT.ThenChange(//depot/google3/assistant/ui/assistant_device_settings_ui.proto)",
        ),
    ] = None
    """
    LINT.ThenChange(//depot/google3/assistant/ui/assistant_device_settings_ui.proto)
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable address string for the location; generally a one-line address such as "34 Masonic Ave, San Francisco CA 94117, United States". Set this field to empty string for deletion, in which case the rest of the location related fields below will be cleared as well.
    """

    alias_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="aliasName"),
        pydantic.Field(
            alias="aliasName",
            description="The alias names of the device, e.g. my living room tv, tv, living room and etc., which user will usually use to refer to the device in addition to human_friendly_name. It can help speech biasing and query understanding. This field is set by the user and already localized.",
        ),
    ] = None
    """
    The alias names of the device, e.g. my living room tv, tv, living room and etc., which user will usually use to refer to the device in addition to human_friendly_name. It can help speech biasing and query understanding. This field is set by the user and already localized.
    """

    allow_incoming_calls: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowIncomingCalls"),
        pydantic.Field(
            alias="allowIncomingCalls", description="Whether this device is allowed to receive incoming calls."
        ),
    ] = None
    """
    Whether this device is allowed to receive incoming calls.
    """

    ambient_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsAmbientSettings],
        FieldMetadata(alias="ambientSettings"),
        pydantic.Field(
            alias="ambientSettings",
            description="Ambient settings contains the configuration of Photo Frame on DG device. This field relies on IMAX service to do the update, sync happenes after user updates IMAX device settings or a device registers in CloudCastDevice. So it's more like a cached version instead of definitive source-of-truth. More details at go/ambient-setting-in-assistant-design.",
        ),
    ] = None
    """
    Ambient settings contains the configuration of Photo Frame on DG device. This field relies on IMAX service to do the update, sync happenes after user updates IMAX device settings or a device registers in CloudCastDevice. So it's more like a cached version instead of definitive source-of-truth. More details at go/ambient-setting-in-assistant-design.
    """

    ancillary_device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsInternalAncillaryDeviceId],
        FieldMetadata(alias="ancillaryDeviceId"),
        pydantic.Field(
            alias="ancillaryDeviceId",
            description="The additional device ids. Currently used only for ATV. go/project-yellowstone Note: This field is for internal (Within settings) use only.",
        ),
    ] = None
    """
    The additional device ids. Currently used only for ATV. go/project-yellowstone Note: This field is for internal (Within settings) use only.
    """

    auto_framing_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsAutoFramingSettings],
        FieldMetadata(alias="autoFramingSettings"),
        pydantic.Field(
            alias="autoFramingSettings",
            description="Auto framing settings associated with a device. See go/auto-framing-presentation.",
        ),
    ] = None
    """
    Auto framing settings associated with a device. See go/auto-framing-presentation.
    """

    blue_steel_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="blueSteelEnabled"),
        pydantic.Field(
            alias="blueSteelEnabled",
            description="Indicates whether the user has enabled Blue Steel. See go/blue-steel for more info on this project.",
        ),
    ] = None
    """
    Indicates whether the user has enabled Blue Steel. See go/blue-steel for more info on this project.
    """

    capabilities: typing.Optional[AssistantApiDeviceCapabilities] = pydantic.Field(default=None)
    """
    Describes roughly what a device is capable of doing and metadata around those capabilities. Note: this includes device limitations as well as user configurable settings.
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    city and postal_code are sent to third party AoG Apps as location when permission is granted for precise or coarse location. https://developers.google.com/actions/reference/rest/Shared.Types/Permission city and postal_code have the same description as in Proto Postal Address: https://cs.corp.google.com/piper///depot/google3/location/country/postaladdress.proto city corresponds to locality_name, postal_code corresponds to postal_code_number. These two fields are set in assistant_settings_service by AddressConverter. https://cs.corp.google.com/piper///depot/google3/location/addressformatter/public/addressconverter.h See go/aog-i18n-address-parse for more information
    """

    colocation_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSettingsColocationStatus],
        FieldMetadata(alias="colocationStatus"),
        pydantic.Field(
            alias="colocationStatus",
            description="Status of colocation. go/co-location-work-v2 Note: this is a cache at the Assistant level. The source of truth is inside CastAuthenticationServer, which is only used for Home devices.",
        ),
    ] = None
    """
    Status of colocation. go/co-location-work-v2 Note: this is a cache at the Assistant level. The source of truth is inside CastAuthenticationServer, which is only used for Home devices.
    """

    creation_timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creationTimestampMs"),
        pydantic.Field(
            alias="creationTimestampMs",
            description="The timestamp that the device is linked with the user in milliseconds.",
        ),
    ] = None
    """
    The timestamp that the device is linked with the user in milliseconds.
    """

    cross_surface_availability: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSettingsCrossSurfaceAvailability],
        FieldMetadata(alias="crossSurfaceAvailability"),
        pydantic.Field(
            alias="crossSurfaceAvailability",
            description="Availability of this device for Assistant Cross-surface handoffs. (go/assistant-cross-surface)",
        ),
    ] = None
    """
    Availability of this device for Assistant Cross-surface handoffs. (go/assistant-cross-surface)
    """

    default_audio_device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="defaultAudioDeviceId"),
        pydantic.Field(
            alias="defaultAudioDeviceId",
            description="The identification of the default device which user want to output audio. See go/default-media-output-design for more info.",
        ),
    ] = None
    """
    The identification of the default device which user want to output audio. See go/default-media-output-design for more info.
    """

    default_video_device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="defaultVideoDeviceId"),
        pydantic.Field(
            alias="defaultVideoDeviceId",
            description="The identification of the default device which user want to output video. Note that, we don't fallback to this for audio playback when default_audio_device_id is not set. See go/default-media-output-design for more info.",
        ),
    ] = None
    """
    The identification of the default device which user want to output video. Note that, we don't fallback to this for audio playback when default_audio_device_id is not set. See go/default-media-output-design for more info.
    """

    device_brand: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceBrand"),
        pydantic.Field(
            alias="deviceBrand",
            description='The brand of the device, populated from DeviceOemParams. Examples: "google", "samsung".',
        ),
    ] = None
    """
    The brand of the device, populated from DeviceOemParams. Examples: "google", "samsung".
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId", description="The identification of the device."),
    ] = None
    """
    The identification of the device.
    """

    device_model_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelId"),
        pydantic.Field(
            alias="deviceModelId",
            description='The model ID of the device. This should be globally unique across manufactures/OEMs. Examples: "nest_cam_iq_2017", "comcast_voice_box_2017".',
        ),
    ] = None
    """
    The model ID of the device. This should be globally unique across manufactures/OEMs. Examples: "nest_cam_iq_2017", "comcast_voice_box_2017".
    """

    device_model_revision: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deviceModelRevision"),
        pydantic.Field(
            alias="deviceModelRevision",
            description="The Device Platform Service lookup revision. (go/device-model-revision) For 1p devices, and most 3p devices with no custom feature, this should be always 0, which means no lookup needed. For 3p devices with custom assistant feature, this is provided directly by OEM as incremental (e.g. 1, 2, 3, ...)",
        ),
    ] = None
    """
    The Device Platform Service lookup revision. (go/device-model-revision) For 1p devices, and most 3p devices with no custom feature, this should be always 0, which means no lookup needed. For 3p devices with custom assistant feature, this is provided directly by OEM as incremental (e.g. 1, 2, 3, ...)
    """

    dusi: typing.Optional[str] = pydantic.Field(default=None)
    """
    Only valid for ATV. Stores the android DUSI for the corresponding user. More details: go/auto-logout-on-unlink.
    """

    face_enrollment_errors: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsDeviceSettingsFaceEnrollmentErrorsItem]],
        FieldMetadata(alias="faceEnrollmentErrors"),
        pydantic.Field(
            alias="faceEnrollmentErrors",
            description="List of errors that happened during the face enrollment process if it failed. See go/face-match-enrollment-error for more info.",
        ),
    ] = None
    """
    List of errors that happened during the face enrollment process if it failed. See go/face-match-enrollment-error for more info.
    """

    face_enrollment_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSettingsFaceEnrollmentStatus],
        FieldMetadata(alias="faceEnrollmentStatus"),
        pydantic.Field(
            alias="faceEnrollmentStatus",
            description="Indicates whether the user's face has been successfully enrolled on this device. See go/face-match-server-design for more info.",
        ),
    ] = None
    """
    Indicates whether the user's face has been successfully enrolled on this device. See go/face-match-server-design for more info.
    """

    face_match_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="faceMatchEnabled"),
        pydantic.Field(
            alias="faceMatchEnabled",
            description="Indicates whether the user has enabled Face Match for this device. See go/face-match-server-design for more info on this project.",
        ),
    ] = None
    """
    Indicates whether the user has enabled Face Match for this device. See go/face-match-server-design for more info on this project.
    """

    gcm_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsGcmSettings],
        FieldMetadata(alias="gcmSettings"),
        pydantic.Field(
            alias="gcmSettings",
            description="Stores GCM info associated with a device. See go/quartz-design-doc for more info.",
        ),
    ] = None
    """
    Stores GCM info associated with a device. See go/quartz-design-doc for more info.
    """

    home_graph_data: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsHomeGraphData],
        FieldMetadata(alias="homeGraphData"),
        pydantic.Field(
            alias="homeGraphData",
            description="Holds the data that should be written to HomeGraph. Note: this field is not persisted in Assistant Settings storage. It is simply used for transporting data when client calls UpdateSettings.",
        ),
    ] = None
    """
    Holds the data that should be written to HomeGraph. Note: this field is not persisted in Assistant Settings storage. It is simply used for transporting data when client calls UpdateSettings.
    """

    home_graph_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="homeGraphId"),
        pydantic.Field(
            alias="homeGraphId",
            description="The home graph ID that can be used to lookup the corresponding entry in HomeGraph. go/home-graph. Note: when this field is empty, it doesn't necessarily mean that the device is not in home graph. It just means that Assistant doesn't know about the mapping.",
        ),
    ] = None
    """
    The home graph ID that can be used to lookup the corresponding entry in HomeGraph. go/home-graph. Note: when this field is empty, it doesn't necessarily mean that the device is not in home graph. It just means that Assistant doesn't know about the mapping.
    """

    hospitality_mode_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsHospitalityMode],
        FieldMetadata(alias="hospitalityModeStatus"),
        pydantic.Field(
            alias="hospitalityModeStatus",
            description="Indicates whether the device is currently in Hospitality mode. go/hospitality-mode-design. This is moved to a per user setting in assistant settings. ref. go/hospitality-settings-v2",
        ),
    ] = None
    """
    Indicates whether the device is currently in Hospitality mode. go/hospitality-mode-design. This is moved to a per user setting in assistant settings. ref. go/hospitality-settings-v2
    """

    hotword_sensitivity: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSettingsHotwordSensitivity],
        FieldMetadata(alias="hotwordSensitivity"),
        pydantic.Field(
            alias="hotwordSensitivity", description="The level of hotword sensitivity. go/hotword-sensitivity-prd"
        ),
    ] = None
    """
    The level of hotword sensitivity. go/hotword-sensitivity-prd
    """

    hotword_threshold_adjustment_factor: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsHotwordThresholdAdjustmentFactor],
        FieldMetadata(alias="hotwordThresholdAdjustmentFactor"),
        pydantic.Field(
            alias="hotwordThresholdAdjustmentFactor",
            description="HotwordThresholdAdjustmentFactor contains threshold_adjustment_factor, and it's validity. TAF is a measure of adjustment applied to the hotword threshold as a result of go/autotune. Currently, this is updated from query_settings_frame, but if we move to updating it from the client, this could also contain TAFs as a result of Hotword Sensitivity, in addition to Autotune.",
        ),
    ] = None
    """
    HotwordThresholdAdjustmentFactor contains threshold_adjustment_factor, and it's validity. TAF is a measure of adjustment applied to the hotword threshold as a result of go/autotune. Currently, this is updated from query_settings_frame, but if we move to updating it from the client, this could also contain TAFs as a result of Hotword Sensitivity, in addition to Autotune.
    """

    human_friendly_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="humanFriendlyName"),
        pydantic.Field(
            alias="humanFriendlyName",
            description="The human-friendly name of the cast device, e.g., my living room tv. This field is set by the user and already localized.",
        ),
    ] = None
    """
    The human-friendly name of the cast device, e.g., my living room tv. This field is set by the user and already localized.
    """

    internal_version: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsInternalVersion],
        FieldMetadata(alias="internalVersion"),
        pydantic.Field(
            alias="internalVersion",
            description="Internal version of the DeviceSettings for measurement of the DeviceSettings mutation race conditions. See go/consistent-assistant-settings-update.",
        ),
    ] = None
    """
    Internal version of the DeviceSettings for measurement of the DeviceSettings mutation race conditions. See go/consistent-assistant-settings-update.
    """

    is_cloud_sync_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCloudSyncDevice"),
        pydantic.Field(
            alias="isCloudSyncDevice",
            description="Indicates whether the device is also managed through HA cloud sync. go/ha-dev-guide",
        ),
    ] = None
    """
    Indicates whether the device is also managed through HA cloud sync. go/ha-dev-guide
    """

    is_device_activation_cache_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDeviceActivationCacheEnabled"),
        pydantic.Field(
            alias="isDeviceActivationCacheEnabled",
            description="When true, the user has explicitly allowed audio and visual data collection on this device",
        ),
    ] = None
    """
    When true, the user has explicitly allowed audio and visual data collection on this device
    """

    kids_mode: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsKidsMode],
        FieldMetadata(alias="kidsMode"),
        pydantic.Field(
            alias="kidsMode",
            description="Specifies if kids-mode is enabled for the device. See go/aff-parentalsupervision-dd.",
        ),
    ] = None
    """
    Specifies if kids-mode is enabled for the device. See go/aff-parentalsupervision-dd.
    """

    last_cast_registration_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastCastRegistrationTimestamp"),
        pydantic.Field(
            alias="lastCastRegistrationTimestamp",
            description="Device's latest registration timestamp provided by Cast side. This field is not necessarily up to date. The update frequency is defined in last_registration_update_frequency_in_days field of AssistantConfig in java/com/google/chrome/dongle/common/proto/home_assistant_config.proto. go/cast-last-registration-time",
        ),
    ] = None
    """
    Device's latest registration timestamp provided by Cast side. This field is not necessarily up to date. The update frequency is defined in last_registration_update_frequency_in_days field of AssistantConfig in java/com/google/chrome/dongle/common/proto/home_assistant_config.proto. go/cast-last-registration-time
    """

    last_used_coarse_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastUsedCoarseTimestamp"),
        pydantic.Field(
            alias="lastUsedCoarseTimestamp", description="Coarsened hourly timestamp of when the device was last used."
        ),
    ] = None
    """
    Coarsened hourly timestamp of when the device was last used.
    """

    linked_device_id: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCoreTypesDeviceId]],
        FieldMetadata(alias="linkedDeviceId"),
        pydantic.Field(
            alias="linkedDeviceId",
            description="Stores pairing between different devices. See go/quartz-design-doc for more info.",
        ),
    ] = None
    """
    Stores pairing between different devices. See go/quartz-design-doc for more info.
    """

    linked_users: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSettingsLinkedUser]],
        FieldMetadata(alias="linkedUsers"),
        pydantic.Field(
            alias="linkedUsers",
            description="Please do NOT use this field without prior approval from PWG. Users who have signed in onto this device, go/linked-users-in-pkg.",
        ),
    ] = None
    """
    Please do NOT use this field without prior approval from PWG. Users who have signed in onto this device, go/linked-users-in-pkg.
    """

    locale: typing.Optional[str] = pydantic.Field(default=None)
    """
    The locale for the device: language + region, i.e., en-US, ja-JP.
    """

    location_coordinates: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesLocationCoordinates],
        FieldMetadata(alias="locationCoordinates"),
        pydantic.Field(alias="locationCoordinates", description="Coordinate information of the device location."),
    ] = None
    """
    Coordinate information of the device location.
    """

    location_feature: typing_extensions.Annotated[
        typing.Optional[GeostoreFeatureProto],
        FieldMetadata(alias="locationFeature"),
        pydantic.Field(
            alias="locationFeature",
            description='The feature proto of the location of the device. Note: client does not need to populate this. It will be auto-populated based on "address" field on server side. Currently, only "bound" and "type" are persisted, since the entire FeatureProto is too big.',
        ),
    ] = None
    """
    The feature proto of the location of the device. Note: client does not need to populate this. It will be auto-populated based on "address" field on server side. Currently, only "bound" and "type" are persisted, since the entire FeatureProto is too big.
    """

    marketplace_disclosure: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsMarketplaceDisclosure],
        FieldMetadata(alias="marketplaceDisclosure"),
        pydantic.Field(alias="marketplaceDisclosure", description="See go/marketplace-disclosure for more info."),
    ] = None
    """
    See go/marketplace-disclosure for more info.
    """

    masquerade_mode: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsMasqueradeMode],
        FieldMetadata(alias="masqueradeMode"),
        pydantic.Field(alias="masqueradeMode"),
    ] = None
    notification_profile: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsNotificationProfile],
        FieldMetadata(alias="notificationProfile"),
        pydantic.Field(
            alias="notificationProfile",
            description="Information about how to send the user a notification. This won't be populated for fb-conv users (allo group chat users).",
        ),
    ] = None
    """
    Information about how to send the user a notification. This won't be populated for fb-conv users (allo group chat users).
    """

    oauth_client_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="oauthClientId"),
        pydantic.Field(
            alias="oauthClientId",
            description="OAuth client id for the device. This field is available for Assistant SDK devices. It is written when the device is registered to the user (AssistantSettingsUiService.LinkAssistantDeviceUi). When user revokes grant on the Assistant device, Assistant Devices Platform Service will receive Pubsub notification with OAuth client id for the revoked device, and we will compare that with this stored id to identity device to remove.",
        ),
    ] = None
    """
    OAuth client id for the device. This field is available for Assistant SDK devices. It is written when the device is registered to the user (AssistantSettingsUiService.LinkAssistantDeviceUi). When user revokes grant on the Assistant device, Assistant Devices Platform Service will receive Pubsub notification with OAuth client id for the revoked device, and we will compare that with this stored id to identity device to remove.
    """

    on_device_app_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsOnDeviceAppSettings],
        FieldMetadata(alias="onDeviceAppSettings"),
        pydantic.Field(alias="onDeviceAppSettings", description="Device specific app related settings."),
    ] = None
    """
    Device specific app related settings.
    """

    opt_in_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceLogsOptIn],
        FieldMetadata(alias="optInStatus"),
        pydantic.Field(
            alias="optInStatus", description="Specifies if device logs and crashes can be captured during SendFeedback"
        ),
    ] = None
    """
    Specifies if device logs and crashes can be captured during SendFeedback
    """

    payments_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="paymentsEnabled"),
        pydantic.Field(
            alias="paymentsEnabled",
            description="DEPRECATED: Use DeviceCapabilities.OutputRestrictions.personal_data instead. Whether the user has enabled payments for this device.",
        ),
    ] = None
    """
    DEPRECATED: Use DeviceCapabilities.OutputRestrictions.personal_data instead. Whether the user has enabled payments for this device.
    """

    personalization_metadata: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsPersonalizationMetadata],
        FieldMetadata(alias="personalizationMetadata"),
        pydantic.Field(
            alias="personalizationMetadata", description="Metadata about how personalization settings were configured."
        ),
    ] = None
    """
    Metadata about how personalization settings were configured.
    """

    polite_mode: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsPoliteMode],
        FieldMetadata(alias="politeMode"),
        pydantic.Field(
            alias="politeMode",
            description="Specify whether polite mode is enabled for this device. See go/pretty-please-dd.",
        ),
    ] = None
    """
    Specify whether polite mode is enabled for this device. See go/pretty-please-dd.
    """

    postal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode")
    ] = None
    reauth_trusted_device_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsReauthTrustedDeviceSettings],
        FieldMetadata(alias="reauthTrustedDeviceSettings"),
        pydantic.Field(
            alias="reauthTrustedDeviceSettings",
            description="Trusted device preferences Assistant reauth. go/assistant-reauth-verify-skip.",
        ),
    ] = None
    """
    Trusted device preferences Assistant reauth. go/assistant-reauth-verify-skip.
    """

    shortened_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shortenedAddress"),
        pydantic.Field(
            alias="shortenedAddress",
            description='A human-readable shortened address. This is usually the street address. Note: client does not need to populate this. It will be auto-populated based on "address" field on server side. Developers can use this field to avoid reading out the full address everytime.',
        ),
    ] = None
    """
    A human-readable shortened address. This is usually the street address. Note: client does not need to populate this. It will be auto-populated based on "address" field on server side. Developers can use this field to avoid reading out the full address everytime.
    """

    speaker_id_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="speakerIdEnabled"),
        pydantic.Field(
            alias="speakerIdEnabled",
            description="Indicates whether the user has enabled speaker-id for this device. See go/google-assistant-multi-user for more info on this project.",
        ),
    ] = None
    """
    Indicates whether the user has enabled speaker-id for this device. See go/google-assistant-multi-user for more info on this project.
    """

    speech_output_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechOutputSettings],
        FieldMetadata(alias="speechOutputSettings"),
        pydantic.Field(alias="speechOutputSettings", description="Settings related to TTS output."),
    ] = None
    """
    Settings related to TTS output.
    """

    speech_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsSpeechSettings],
        FieldMetadata(alias="speechSettings"),
        pydantic.Field(alias="speechSettings", description="Speech/hotword detection related settings."),
    ] = None
    """
    Speech/hotword detection related settings.
    """

    supervision_settings: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSupervisionSettings],
        FieldMetadata(alias="supervisionSettings"),
        pydantic.Field(
            alias="supervisionSettings",
            description="Restrictions on how and when certain users can use a device. See go/home-ft-prd.",
        ),
    ] = None
    """
    Restrictions on how and when certain users can use a device. See go/home-ft-prd.
    """

    surface_type: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesSurfaceType],
        FieldMetadata(alias="surfaceType"),
        pydantic.Field(
            alias="surfaceType",
            description="The type of assistant surface. Only use this field when device type is ASSISTANT.",
        ),
    ] = None
    """
    The type of assistant surface. Only use this field when device type is ASSISTANT.
    """

    tethered_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsTetheredInfo],
        FieldMetadata(alias="tetheredInfo"),
        pydantic.Field(
            alias="tetheredInfo", description="Presence indicates a tethered wearable. go/wearable-device-ids."
        ),
    ] = None
    """
    Presence indicates a tethered wearable. go/wearable-device-ids.
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimeZone],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(
            alias="timeZone",
            description="Device time zone. It's mainly used for a one-time notification for new users when they just bought and activated their devices. They may not have used Search or Assistant before, so their timezone info may not available elsewhere when we want to send a notification. This should be used as a fallback only when other timezone sources such as assistant_settings:user_attribute#inferred_user_timezone are not available. Also, when both |time_zone| and |location| are set, the |location| should be preferred to derive the most up to date timezone. This info directly comes from the device through early device setting recording mechanism. See more details at go/early-device-setting-recording.",
        ),
    ] = None
    """
    Device time zone. It's mainly used for a one-time notification for new users when they just bought and activated their devices. They may not have used Search or Assistant before, so their timezone info may not available elsewhere when we want to send a notification. This should be used as a fallback only when other timezone sources such as assistant_settings:user_attribute#inferred_user_timezone are not available. Also, when both |time_zone| and |location| are set, the |location| should be preferred to derive the most up to date timezone. This info directly comes from the device through early device setting recording mechanism. See more details at go/early-device-setting-recording.
    """

    truncated_local_network_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="truncatedLocalNetworkId"),
        pydantic.Field(
            alias="truncatedLocalNetworkId",
            description="Local network ID of the device (truncated to obfuscate devices and households globally). This is a temporary signal to determine proximity of Assistant devices in a house (HGS place).",
        ),
    ] = None
    """
    Local network ID of the device (truncated to obfuscate devices and households globally). This is a temporary signal to determine proximity of Assistant devices in a house (HGS place).
    """

    type: typing.Optional[AssistantApiSettingsDeviceSettingsType] = pydantic.Field(default=None)
    """
    The type of the device. Note: this should only be used for grouping devices for UI presentation purpose. Use |capabilities| to decide what the device can do.
    """

    verbose_tts_for_chromecast_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="verboseTtsForChromecastEnabled"),
        pydantic.Field(
            alias="verboseTtsForChromecastEnabled",
            description="Indicates whether to play verbose tts for Elementary on chirp. See: go/opa-cast-a11y-impl-design fore more info on this project. Note: this should probably be in SpeechOutputSetting below.",
        ),
    ] = None
    """
    Indicates whether to play verbose tts for Elementary on chirp. See: go/opa-cast-a11y-impl-design fore more info on this project. Note: this should probably be in SpeechOutputSetting below.
    """

    vm_last_used_coarse_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="vmLastUsedCoarseTimestamp"),
        pydantic.Field(
            alias="vmLastUsedCoarseTimestamp",
            description="Coarsened hourly timestamp of when the user was last verified by VoiceMatch on this device. This is used for enforcing VoiceMatch model TTL. go/voicematch-pdd-ttl",
        ),
    ] = None
    """
    Coarsened hourly timestamp of when the user was last verified by VoiceMatch on this device. This is used for enforcing VoiceMatch model TTL. go/voicematch-pdd-ttl
    """

    voice_enrollment_status: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsDeviceSettingsVoiceEnrollmentStatus],
        FieldMetadata(alias="voiceEnrollmentStatus"),
        pydantic.Field(
            alias="voiceEnrollmentStatus",
            description="Indicates whether the user's voice has been successfully enrolled on this device.",
        ),
    ] = None
    """
    Indicates whether the user's voice has been successfully enrolled on this device.
    """

    voice_input_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="voiceInputEnabled"),
        pydantic.Field(
            alias="voiceInputEnabled",
            description="A boolean indicates whether voice input (mic-button, hotword, etc) is enabled.",
        ),
    ] = None
    """
    A boolean indicates whether voice input (mic-button, hotword, etc) is enabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(AssistantApiSettingsDeviceSettings)
