

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_action_v2supported_features import AssistantApiActionV2SupportedFeatures
from .assistant_api_app_control_support import AssistantApiAppControlSupport
from .assistant_api_assistant_continued_presence_support import AssistantApiAssistantContinuedPresenceSupport
from .assistant_api_fitness_feature_support import AssistantApiFitnessFeatureSupport
from .assistant_api_fluid_actions_support import AssistantApiFluidActionsSupport
from .assistant_api_immersive_canvas_support import AssistantApiImmersiveCanvasSupport
from .assistant_api_media_control_support import AssistantApiMediaControlSupport
from .assistant_api_sign_in_method import AssistantApiSignInMethod
from .assistant_api_suggestions_support import AssistantApiSuggestionsSupport
from .assistant_api_sunrise_features_support import AssistantApiSunriseFeaturesSupport
from .assistant_api_supported_features_cross_device_broadcast_version import (
    AssistantApiSupportedFeaturesCrossDeviceBroadcastVersion,
)
from .assistant_api_supported_features_launch_keyboard_supported import (
    AssistantApiSupportedFeaturesLaunchKeyboardSupported,
)
from .assistant_api_supported_features_lottie_animation_support import (
    AssistantApiSupportedFeaturesLottieAnimationSupport,
)
from .assistant_api_supported_features_media_session_detection import AssistantApiSupportedFeaturesMediaSessionDetection
from .assistant_api_supported_features_transactions_version import AssistantApiSupportedFeaturesTransactionsVersion
from .assistant_api_transaction_features_support import AssistantApiTransactionFeaturesSupport


class AssistantApiSupportedFeatures(UniversalBaseModel):
    """
    These are the set of features that are supported by the device. It's a part of the SoftwareCapabilities of the device. Next ID: 68
    """

    aae_notification_source_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="aaeNotificationSourceSupported"),
        pydantic.Field(
            alias="aaeNotificationSourceSupported",
            description="Whether the client supports the alternative message notification sources on AAE, in which case notification-related operations can access it.",
        ),
    ] = None
    """
    Whether the client supports the alternative message notification sources on AAE, in which case notification-related operations can access it.
    """

    acp_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiAssistantContinuedPresenceSupport],
        FieldMetadata(alias="acpSupport"),
        pydantic.Field(
            alias="acpSupport", description="In what way is assistant continued presence supported. (go/opa-acp-prd)"
        ),
    ] = None
    """
    In what way is assistant continued presence supported. (go/opa-acp-prd)
    """

    action_v2supported_features: typing_extensions.Annotated[
        typing.Optional[AssistantApiActionV2SupportedFeatures],
        FieldMetadata(alias="actionV2SupportedFeatures"),
        pydantic.Field(alias="actionV2SupportedFeatures"),
    ] = None
    alarm_timer_manager_api_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="alarmTimerManagerApiSupported"),
        pydantic.Field(
            alias="alarmTimerManagerApiSupported",
            description="Whether the client supports AlarmTimerManager API (go/alarm-timer-manager-api).",
        ),
    ] = None
    """
    Whether the client supports AlarmTimerManager API (go/alarm-timer-manager-api).
    """

    app_control_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiAppControlSupport],
        FieldMetadata(alias="appControlSupport"),
        pydantic.Field(
            alias="appControlSupport",
            description="The client information for app control support. More details in: go/acaia.",
        ),
    ] = None
    """
    The client information for app control support. More details in: go/acaia.
    """

    assistant_explore_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="assistantExploreSupported"),
        pydantic.Field(
            alias="assistantExploreSupported",
            description="Whether the client supports the assistant explore section. This field will be active only when the Explore section is available to the user. This means that the user is (a) signed-in, (b) a IOPA / AGSA user, and (c) in a locale where explore is available.",
        ),
    ] = None
    """
    Whether the client supports the assistant explore section. This field will be active only when the Explore section is available to the user. This means that the user is (a) signed-in, (b) a IOPA / AGSA user, and (c) in a locale where explore is available.
    """

    assistant_for_kids_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="assistantForKidsSupported"),
        pydantic.Field(
            alias="assistantForKidsSupported",
            description="Whether Assistant for Kids (a.k.a. Designed for Family) features are supported.",
        ),
    ] = None
    """
    Whether Assistant for Kids (a.k.a. Designed for Family) features are supported.
    """

    bypass_di_dc_check_for_comms: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="bypassDiDcCheckForComms"),
        pydantic.Field(
            alias="bypassDiDcCheckForComms",
            description="Whether communications flows for the client can bypass the DI/DC check. The client will enforce some other equivalent permission as necessary concerning access to device contacts and apps.",
        ),
    ] = None
    """
    Whether communications flows for the client can bypass the DI/DC check. The client will enforce some other equivalent permission as necessary concerning access to device contacts and apps.
    """

    bypass_msg_notification_dismissal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="bypassMsgNotificationDismissal"),
        pydantic.Field(
            alias="bypassMsgNotificationDismissal",
            description="Whether or not Assistant should enforce the dismissal of communication notifications associated with messages.",
        ),
    ] = None
    """
    Whether or not Assistant should enforce the dismissal of communication notifications associated with messages.
    """

    client1m_providers_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="client1mProvidersSupported"),
        pydantic.Field(
            alias="client1mProvidersSupported",
            description="Whether the client supports 1m providers (go/1m-partner-expansion).",
        ),
    ] = None
    """
    Whether the client supports 1m providers (go/1m-partner-expansion).
    """

    client_op_result_batching_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="clientOpResultBatchingSupported"),
        pydantic.Field(
            alias="clientOpResultBatchingSupported",
            description="Whether the client can batch client op results before sending them to the server.",
        ),
    ] = None
    """
    Whether the client can batch client op results before sending them to the server.
    """

    confirmation_before_reading_multiple_messages_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="confirmationBeforeReadingMultipleMessagesSupported"),
        pydantic.Field(
            alias="confirmationBeforeReadingMultipleMessagesSupported",
            description="Whether the client supports confirmation flow before announcement of multiple messages. If set to true the user will be prompted once and confirmation will be taken before all the messages are announced.",
        ),
    ] = None
    """
    Whether the client supports confirmation flow before announcement of multiple messages. If set to true the user will be prompted once and confirmation will be taken before all the messages are announced.
    """

    conversational_care_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="conversationalCareSupported"),
        pydantic.Field(
            alias="conversationalCareSupported",
            description="Whether the client can render conversational care responses. go/conversational-care",
        ),
    ] = None
    """
    Whether the client can render conversational care responses. go/conversational-care
    """

    cross_device_broadcast_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="crossDeviceBroadcastSupported"),
        pydantic.Field(
            alias="crossDeviceBroadcastSupported",
            description="Whether the client supports cross-device broadcast (i.e. on Torus).",
        ),
    ] = None
    """
    Whether the client supports cross-device broadcast (i.e. on Torus).
    """

    cross_device_broadcast_version: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedFeaturesCrossDeviceBroadcastVersion],
        FieldMetadata(alias="crossDeviceBroadcastVersion"),
        pydantic.Field(
            alias="crossDeviceBroadcastVersion",
            description="The version of cross device broadcast (ie; broadcast on torus) which the client supports.",
        ),
    ] = None
    """
    The version of cross device broadcast (ie; broadcast on torus) which the client supports.
    """

    csat_visual_overlay_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="csatVisualOverlaySupported"),
        pydantic.Field(
            alias="csatVisualOverlaySupported",
            description="Whether the client supports csat visual overlay. (go/sd-od-csat)",
        ),
    ] = None
    """
    Whether the client supports csat visual overlay. (go/sd-od-csat)
    """

    duo_client_api_features: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="duoClientApiFeatures"),
        pydantic.Field(
            alias="duoClientApiFeatures",
            description="The features set which duo client on the device supports. This should be serialized from proto {@code duo_client_api.DuoClientApiFeatures}.",
        ),
    ] = None
    """
    The features set which duo client on the device supports. This should be serialized from proto {@code duo_client_api.DuoClientApiFeatures}.
    """

    duo_group_calling_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="duoGroupCallingSupported"),
        pydantic.Field(alias="duoGroupCallingSupported", description="Whether the client supports Duo group calling."),
    ] = None
    """
    Whether the client supports Duo group calling.
    """

    fitness_feature_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiFitnessFeatureSupport],
        FieldMetadata(alias="fitnessFeatureSupport"),
        pydantic.Field(
            alias="fitnessFeatureSupport", description="Information about what support this device has for fitness."
        ),
    ] = None
    """
    Information about what support this device has for fitness.
    """

    fluid_actions_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiFluidActionsSupport],
        FieldMetadata(alias="fluidActionsSupport"),
        pydantic.Field(
            alias="fluidActionsSupport",
            description="Fluid Actions features supported by the client. If this field is not set in the incoming request, it could mean that the client does not support Fluid Actions. Alternatively, it could mean that the client supports Fluid Actions, but syncs state with server using the old protocol, namely ConversationStateParams. When b/140733618 is resolved, Surface Adaptation Layer will add this field for old clients that support Fluid Actions framework.",
        ),
    ] = None
    """
    Fluid Actions features supported by the client. If this field is not set in the incoming request, it could mean that the client does not support Fluid Actions. Alternatively, it could mean that the client supports Fluid Actions, but syncs state with server using the old protocol, namely ConversationStateParams. When b/140733618 is resolved, Surface Adaptation Layer will add this field for old clients that support Fluid Actions framework.
    """

    funtime_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="funtimeSupported"),
        pydantic.Field(
            alias="funtimeSupported",
            description="Whether the surface client op performer supports Funtime alarms and timers. go/funtime-engdesign",
        ),
    ] = None
    """
    Whether the surface client op performer supports Funtime alarms and timers. go/funtime-engdesign
    """

    gdi_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gdiSupported"),
        pydantic.Field(
            alias="gdiSupported",
            description="Whether account linking via Google Deep Integrations (GDI) is supported. go/opa-gdi-design",
        ),
    ] = None
    """
    Whether account linking via Google Deep Integrations (GDI) is supported. go/opa-gdi-design
    """

    gearhead_notification_source_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="gearheadNotificationSourceSupported"),
        pydantic.Field(
            alias="gearheadNotificationSourceSupported",
            description="Whether the client supports the Gearhead message notification source, in which case notification-related operations can access it.",
        ),
    ] = None
    """
    Whether the client supports the Gearhead message notification source, in which case notification-related operations can access it.
    """

    has_physical_radio: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPhysicalRadio"),
        pydantic.Field(alias="hasPhysicalRadio", description="Whether the client has a physical radio installed."),
    ] = None
    """
    Whether the client has a physical radio installed.
    """

    immersive_canvas_confirmation_message_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="immersiveCanvasConfirmationMessageSupported"),
        pydantic.Field(
            alias="immersiveCanvasConfirmationMessageSupported",
            description="Whether the client supports confirmation messages in Immersive Canvas actions. Deprecated: use the filed in immersive_canvas_support.",
        ),
    ] = None
    """
    Whether the client supports confirmation messages in Immersive Canvas actions. Deprecated: use the filed in immersive_canvas_support.
    """

    immersive_canvas_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiImmersiveCanvasSupport],
        FieldMetadata(alias="immersiveCanvasSupport"),
        pydantic.Field(alias="immersiveCanvasSupport"),
    ] = None
    in_dialog_account_linking_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inDialogAccountLinkingSupported"),
        pydantic.Field(
            alias="inDialogAccountLinkingSupported",
            description="Whether the client supports account linking in-dialog (askForSignIn). This is used before this feature is moved to conversation protocol. To support this, the client needs to: - Integrate with Google Deep Integrations. - Have logic to send the result of account linking back to AS.",
        ),
    ] = None
    """
    Whether the client supports account linking in-dialog (askForSignIn). This is used before this feature is moved to conversation protocol. To support this, the client needs to: - Integrate with Google Deep Integrations. - Have logic to send the result of account linking back to AS.
    """

    is_paired_phone_contact_upload_needed_for_comms: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPairedPhoneContactUploadNeededForComms"),
        pydantic.Field(
            alias="isPairedPhoneContactUploadNeededForComms",
            description="Whether paired-phone contact upload is needed for communications queries to work (e.g. on AAE).",
        ),
    ] = None
    """
    Whether paired-phone contact upload is needed for communications queries to work (e.g. on AAE).
    """

    is_paired_phone_needed_for_comms: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPairedPhoneNeededForComms"),
        pydantic.Field(
            alias="isPairedPhoneNeededForComms",
            description="Whether a Bluetooth-paired phone is a core component of communications flows on the client.",
        ),
    ] = None
    """
    Whether a Bluetooth-paired phone is a core component of communications flows on the client.
    """

    just_in_time_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="justInTimeSupported"),
        pydantic.Field(
            alias="justInTimeSupported",
            description="Whether the client supports confirmation flow when a permission is missing. If set to true, the user will be prompted and on confirmation the original flow will continue.",
        ),
    ] = None
    """
    Whether the client supports confirmation flow when a permission is missing. If set to true, the user will be prompted and on confirmation the original flow will continue.
    """

    launch_keyboard_supported: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedFeaturesLaunchKeyboardSupported],
        FieldMetadata(alias="launchKeyboardSupported"),
        pydantic.Field(
            alias="launchKeyboardSupported", description="Which way of launching the keyboard the client supports."
        ),
    ] = None
    """
    Which way of launching the keyboard the client supports.
    """

    lens_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lensSupported"),
        pydantic.Field(alias="lensSupported", description="Whether the client has Google Lens (Assistant Eyes)."),
    ] = None
    """
    Whether the client has Google Lens (Assistant Eyes).
    """

    live_cards_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="liveCardsSupported"),
        pydantic.Field(
            alias="liveCardsSupported",
            description="Whether the surface supports LiveCards. In cases where the user intent flow cannot be completed within the Assistant, LiveCards are used to take the user to an external app or website. These cards will be pushed to the Google Home app via the PushMessage ClientOp.",
        ),
    ] = None
    """
    Whether the surface supports LiveCards. In cases where the user intent flow cannot be completed within the Assistant, LiveCards are used to take the user to an external app or website. These cards will be pushed to the Google Home app via the PushMessage ClientOp.
    """

    lottie_animation_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedFeaturesLottieAnimationSupport],
        FieldMetadata(alias="lottieAnimationSupport"),
        pydantic.Field(
            alias="lottieAnimationSupport",
            description="Whether the client supports the Lottie animation library for the broadcast feature.",
        ),
    ] = None
    """
    Whether the client supports the Lottie animation library for the broadcast feature.
    """

    maps_dialogs_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="mapsDialogsSupported"),
        pydantic.Field(
            alias="mapsDialogsSupported",
            description="Whether the client supports Assistant dialogs within Maps. This field will be set only when the Maps on the surface supports Assistant dialogs embedded within Maps. go/gsa-gmm.",
        ),
    ] = None
    """
    Whether the client supports Assistant dialogs within Maps. This field will be set only when the Maps on the surface supports Assistant dialogs embedded within Maps. go/gsa-gmm.
    """

    masquerade_mode_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="masqueradeModeSupported"),
        pydantic.Field(
            alias="masqueradeModeSupported", description="Whether the device supports masquerade mode (go/masquerade)."
        ),
    ] = None
    """
    Whether the device supports masquerade mode (go/masquerade).
    """

    media_control_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiMediaControlSupport],
        FieldMetadata(alias="mediaControlSupport"),
        pydantic.Field(
            alias="mediaControlSupport",
            description="Information about how client handles media controls (play, pause, skip ...)",
        ),
    ] = None
    """
    Information about how client handles media controls (play, pause, skip ...)
    """

    media_session_detection: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedFeaturesMediaSessionDetection],
        FieldMetadata(alias="mediaSessionDetection"),
        pydantic.Field(
            alias="mediaSessionDetection",
            description="The ability of the client to detect media sessions on the device.",
        ),
    ] = None
    """
    The ability of the client to detect media sessions on the device.
    """

    meet_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="meetSupported"),
        pydantic.Field(alias="meetSupported", description="Whether the client supports joining a Google Meet meeting."),
    ] = None
    """
    Whether the client supports joining a Google Meet meeting.
    """

    no_input_response_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="noInputResponseSupported"),
        pydantic.Field(
            alias="noInputResponseSupported",
            description="Whether the client can render no input response or just ignore it. No input response is returned when client has a no speech input interaction, eg. user tapped mic but didn't say anything.",
        ),
    ] = None
    """
    Whether the client can render no input response or just ignore it. No input response is returned when client has a no speech input interaction, eg. user tapped mic but didn't say anything.
    """

    opa_on_search_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="opaOnSearchSupported"),
        pydantic.Field(
            alias="opaOnSearchSupported",
            description="When the entry source is search, whether the client supports rendering a similar response as OPA one does. Entry source is defined at http://cs/symbol:assistant.api.params.DeviceProperties.EntrySource",
        ),
    ] = None
    """
    When the entry source is search, whether the client supports rendering a similar response as OPA one does. Entry source is defined at http://cs/symbol:assistant.api.params.DeviceProperties.EntrySource
    """

    parental_controls_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="parentalControlsSupported"),
        pydantic.Field(
            alias="parentalControlsSupported",
            description='Whether or not the client supports enabling parental controls. When a device to supports parental controls, it has the software necessary to store the relevant information required for parental controls to work. This information includes a boolean "enabled bit" as well as the obfuscated gaia ID of the kid account selected for use with parental controls. Devices supportings kids mode send this information to S3 via S3ClientInfo in every request. See go/aff-kidsproduct for details.',
        ),
    ] = None
    """
    Whether or not the client supports enabling parental controls. When a device to supports parental controls, it has the software necessary to store the relevant information required for parental controls to work. This information includes a boolean "enabled bit" as well as the obfuscated gaia ID of the kid account selected for use with parental controls. Devices supportings kids mode send this information to S3 via S3ClientInfo in every request. See go/aff-kidsproduct for details.
    """

    persistent_display_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="persistentDisplaySupported"),
        pydantic.Field(
            alias="persistentDisplaySupported",
            description="Whether the client supports persistent display. The new feature allows Assistant devices with screen to display a continuously updating permanent display, such as ambient weather, without the need for a user to ask the Assistant. Design doc: go/assistant-persistent-display.",
        ),
    ] = None
    """
    Whether the client supports persistent display. The new feature allows Assistant devices with screen to display a continuously updating permanent display, such as ambient weather, without the need for a user to ask the Assistant. Design doc: go/assistant-persistent-display.
    """

    privacy_aware_lockscreen_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="privacyAwareLockscreenSupported"),
        pydantic.Field(
            alias="privacyAwareLockscreenSupported",
            description="Whether the client supports the privacy-aware lockscreen protocol (go/assistant-lockscreen-spec).",
        ),
    ] = None
    """
    Whether the client supports the privacy-aware lockscreen protocol (go/assistant-lockscreen-spec).
    """

    read_messages_tts_tapering_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="readMessagesTtsTaperingSupported"),
        pydantic.Field(
            alias="readMessagesTtsTaperingSupported",
            description="Whether the client supports tts tapering for the read messages flow. If set to true the tapered tts variant would be used during the read messages flow.",
        ),
    ] = None
    """
    Whether the client supports tts tapering for the read messages flow. If set to true the tapered tts variant would be used during the read messages flow.
    """

    read_notification_summarization_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="readNotificationSummarizationSupported"),
        pydantic.Field(
            alias="readNotificationSummarizationSupported",
            description="Whether the client supports message summarization.",
        ),
    ] = None
    """
    Whether the client supports message summarization.
    """

    remote_cloud_casting_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="remoteCloudCastingEnabled"),
        pydantic.Field(
            alias="remoteCloudCastingEnabled",
            description="Whether the client has remote casting enabled. For ex: we want to disable this for clients like Auto.",
        ),
    ] = None
    """
    Whether the client has remote casting enabled. For ex: we want to disable this for clients like Auto.
    """

    server_generated_feedback_chips_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="serverGeneratedFeedbackChipsEnabled"),
        pydantic.Field(
            alias="serverGeneratedFeedbackChipsEnabled",
            description="Whether the Assistant Server should generate feedback suggestion chips.",
        ),
    ] = None
    """
    Whether the Assistant Server should generate feedback suggestion chips.
    """

    sh_lock_screen_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shLockScreenSupported"),
        pydantic.Field(
            alias="shLockScreenSupported",
            description="Whether the client supports SmartHome lock screen logic (i.e. on Tangor).",
        ),
    ] = None
    """
    Whether the client supports SmartHome lock screen logic (i.e. on Tangor).
    """

    sign_in_method: typing_extensions.Annotated[
        typing.Optional[AssistantApiSignInMethod],
        FieldMetadata(alias="signInMethod"),
        pydantic.Field(alias="signInMethod", description="Which kind of sign in the client supports."),
    ] = None
    """
    Which kind of sign in the client supports.
    """

    sleep_sensing_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="sleepSensingSupported"),
        pydantic.Field(
            alias="sleepSensingSupported",
            description="Whether the client can monitor sleep. This allows us to show sleep CUJ related information: go/TwilightDesign Use for development only, see the same field in DeviceCapabilities.SoftwareCapabilities.SelinaCapabilities.",
        ),
    ] = None
    """
    Whether the client can monitor sleep. This allows us to show sleep CUJ related information: go/TwilightDesign Use for development only, see the same field in DeviceCapabilities.SoftwareCapabilities.SelinaCapabilities.
    """

    smartspace_cross_device_timer_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="smartspaceCrossDeviceTimerSupported"),
        pydantic.Field(
            alias="smartspaceCrossDeviceTimerSupported",
            description="Whether the client supports smart space cross-device timers. (go/ss-x-device-timer)",
        ),
    ] = None
    """
    Whether the client supports smart space cross-device timers. (go/ss-x-device-timer)
    """

    soli_gesture_detection_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="soliGestureDetectionSupported"),
        pydantic.Field(
            alias="soliGestureDetectionSupported",
            description="Whether or not the client supports gesture detection via soli chips. The reason to prepend the name with soli is to distinguish it from computer vision based methods, e.g. Newman devices.",
        ),
    ] = None
    """
    Whether or not the client supports gesture detection via soli chips. The reason to prepend the name with soli is to distinguish it from computer vision based methods, e.g. Newman devices.
    """

    suggestions_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiSuggestionsSupport],
        FieldMetadata(alias="suggestionsSupport"),
        pydantic.Field(alias="suggestionsSupport", description="Suggestion chips features, supported by the client."),
    ] = None
    """
    Suggestion chips features, supported by the client.
    """

    sunrise_features_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiSunriseFeaturesSupport],
        FieldMetadata(alias="sunriseFeaturesSupport"),
        pydantic.Field(
            alias="sunriseFeaturesSupport",
            description="Whether the client supports the sunrise screen brightening feature before the alarm fires. This is used to indicate whether sunrise alarms can be set on the device. http://cs/symbol:assistant.api.core_types.governed.RingtoneTaskMetadata.GentleWakeInfo",
        ),
    ] = None
    """
    Whether the client supports the sunrise screen brightening feature before the alarm fires. This is used to indicate whether sunrise alarms can be set on the device. http://cs/symbol:assistant.api.core_types.governed.RingtoneTaskMetadata.GentleWakeInfo
    """

    tap_to_read_optimization_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="tapToReadOptimizationSupported"),
        pydantic.Field(
            alias="tapToReadOptimizationSupported",
            description="Whether the client supports faster optimization for tap_to_read feature.",
        ),
    ] = None
    """
    Whether the client supports faster optimization for tap_to_read feature.
    """

    third_party_gui_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="thirdPartyGuiSupported"),
        pydantic.Field(
            alias="thirdPartyGuiSupported",
            description="Whether the device supports the 3p GUI framework, which allows third parties to enter the conversation with the user, showing their logo next to their chat bubbles, etc. go/3p-phone",
        ),
    ] = None
    """
    Whether the device supports the 3p GUI framework, which allows third parties to enter the conversation with the user, showing their logo next to their chat bubbles, etc. go/3p-phone
    """

    transaction_features_support: typing_extensions.Annotated[
        typing.Optional[AssistantApiTransactionFeaturesSupport],
        FieldMetadata(alias="transactionFeaturesSupport"),
        pydantic.Field(
            alias="transactionFeaturesSupport",
            description="Transactions features, supported by the client. Transactions feature may includes how Transactions team want to populate additional information from the device to the server.",
        ),
    ] = None
    """
    Transactions features, supported by the client. Transactions feature may includes how Transactions team want to populate additional information from the device to the server.
    """

    transactions_version: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedFeaturesTransactionsVersion],
        FieldMetadata(alias="transactionsVersion"),
        pydantic.Field(
            alias="transactionsVersion", description="The version of transactions which the client supports."
        ),
    ] = None
    """
    The version of transactions which the client supports.
    """

    uses_separate_full_viewer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesSeparateFullViewer"),
        pydantic.Field(
            alias="usesSeparateFullViewer",
            description="If set, it indicates that the client can open a separate HTML browser/webviewer (full viewer) to display certain visual results. These visual results usually require more memory to render (e.g. high resolution photos). Compared to the regular viewer that display all other Assistant result, the full viewer does not have memory limit. The field is copied from the device model. See http://google3/assistant/devices_platform/proto/device_model_capabilities.proto?l=225&rcl=312576471 Also see go/webassistant-full-card-viewer.",
        ),
    ] = None
    """
    If set, it indicates that the client can open a separate HTML browser/webviewer (full viewer) to display certain visual results. These visual results usually require more memory to render (e.g. high resolution photos). Compared to the regular viewer that display all other Assistant result, the full viewer does not have memory limit. The field is copied from the device model. See http://google3/assistant/devices_platform/proto/device_model_capabilities.proto?l=225&rcl=312576471 Also see go/webassistant-full-card-viewer.
    """

    view_reminder_hub_page_not_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="viewReminderHubPageNotSupported"),
        pydantic.Field(
            alias="viewReminderHubPageNotSupported",
            description="Whether the client supports viewing of reminder hub page or not. Default is supported. Set to true to disable returning reminder hub page url in reminder responses.",
        ),
    ] = None
    """
    Whether the client supports viewing of reminder hub page or not. Default is supported. Set to true to disable returning reminder hub page url in reminder responses.
    """

    warm_welcome_tutorial_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="warmWelcomeTutorialSupported"),
        pydantic.Field(
            alias="warmWelcomeTutorialSupported",
            description="Whether the client supports the programmatic warm welcome tutorial. Design doc: go/opal-pww-design.",
        ),
    ] = None
    """
    Whether the client supports the programmatic warm welcome tutorial. Design doc: go/opal-pww-design.
    """

    web_browser_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="webBrowserSupported"),
        pydantic.Field(
            alias="webBrowserSupported",
            description="Whether the supports opening a URL in a web browser. For example, we want to disable this for clients like Chirp.",
        ),
    ] = None
    """
    Whether the supports opening a URL in a web browser. For example, we want to disable this for clients like Chirp.
    """

    whats_next_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="whatsNextSupported"),
        pydantic.Field(
            alias="whatsNextSupported", description="Whether or not the client supports WhatsNext in the protocol."
        ),
    ] = None
    """
    Whether or not the client supports WhatsNext in the protocol.
    """

    zoom_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="zoomSupported"),
        pydantic.Field(alias="zoomSupported", description="Whether the client supports joining a Zoom meeting."),
    ] = None
    """
    Whether the client supports joining a Zoom meeting.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
