

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_app_capabilities import AssistantApiAppCapabilities
from .assistant_api_app_capabilities_delta import AssistantApiAppCapabilitiesDelta
from .assistant_api_app_integrations_settings import AssistantApiAppIntegrationsSettings
from .assistant_api_car_assistant_capabilities import AssistantApiCarAssistantCapabilities
from .assistant_api_clock_capabilities import AssistantApiClockCapabilities
from .assistant_api_cross_device_execution_capability import AssistantApiCrossDeviceExecutionCapability
from .assistant_api_gacs_capabilities import AssistantApiGacsCapabilities
from .assistant_api_gcm_capabilities import AssistantApiGcmCapabilities
from .assistant_api_live_tv_channel_capabilities import AssistantApiLiveTvChannelCapabilities
from .assistant_api_live_tv_provider import AssistantApiLiveTvProvider
from .assistant_api_oem_capabilities import AssistantApiOemCapabilities
from .assistant_api_on_device_assistant_capabilities import AssistantApiOnDeviceAssistantCapabilities
from .assistant_api_on_device_smart_home_capabilities import AssistantApiOnDeviceSmartHomeCapabilities
from .assistant_api_on_device_storage_capabilities import AssistantApiOnDeviceStorageCapabilities
from .assistant_api_selina_capabilites import AssistantApiSelinaCapabilites
from .assistant_api_settings_app_capabilities import AssistantApiSettingsAppCapabilities
from .assistant_api_software_capabilities_operating_system import AssistantApiSoftwareCapabilitiesOperatingSystem
from .assistant_api_supported_client_op import AssistantApiSupportedClientOp
from .assistant_api_supported_conversation_version import AssistantApiSupportedConversationVersion
from .assistant_api_supported_features import AssistantApiSupportedFeatures
from .assistant_api_supported_protocol_version import AssistantApiSupportedProtocolVersion
from .assistant_api_supported_provider_types import AssistantApiSupportedProviderTypes
from .assistant_api_surface_properties import AssistantApiSurfaceProperties


class AssistantApiSoftwareCapabilities(UniversalBaseModel):
    """
    These capabilities represent what software features the client supports. This should be determined based on the client's various software versions (OS, GSA version, etc). Next ID: 27
    """

    app_capabilities: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiAppCapabilities]],
        FieldMetadata(alias="appCapabilities"),
        pydantic.Field(
            alias="appCapabilities",
            description="IMPORTANT: Only one of AppCapabilities and AppCapabilitiesDelta should be in the SoftwareCapabilities. In the edge case if the client sends up both AppCapabilities and AppCapabilitiesDelta, AppCapabilitiesDelta is ignored. Complete list of app capabilities.",
        ),
    ] = None
    """
    IMPORTANT: Only one of AppCapabilities and AppCapabilitiesDelta should be in the SoftwareCapabilities. In the edge case if the client sends up both AppCapabilities and AppCapabilitiesDelta, AppCapabilitiesDelta is ignored. Complete list of app capabilities.
    """

    app_capabilities_delta: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiAppCapabilitiesDelta]],
        FieldMetadata(alias="appCapabilitiesDelta"),
        pydantic.Field(alias="appCapabilitiesDelta", description="Incremental update for app capabilities."),
    ] = None
    """
    Incremental update for app capabilities.
    """

    app_integrations_settings: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AssistantApiAppIntegrationsSettings]],
        FieldMetadata(alias="appIntegrationsSettings"),
        pydantic.Field(alias="appIntegrationsSettings", description="App integrations settings for each packge name."),
    ] = None
    """
    App integrations settings for each packge name.
    """

    car_assistant_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiCarAssistantCapabilities],
        FieldMetadata(alias="carAssistantCapabilities"),
        pydantic.Field(
            alias="carAssistantCapabilities", description="Capabilities related to Assistant on Auto surfaces."
        ),
    ] = None
    """
    Capabilities related to Assistant on Auto surfaces.
    """

    clock_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiClockCapabilities],
        FieldMetadata(alias="clockCapabilities"),
        pydantic.Field(
            alias="clockCapabilities",
            description="Capabilities related to clock functionality, like alarms, timers, etc.",
        ),
    ] = None
    """
    Capabilities related to clock functionality, like alarms, timers, etc.
    """

    conversation_version: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedConversationVersion],
        FieldMetadata(alias="conversationVersion"),
        pydantic.Field(
            alias="conversationVersion",
            description="A top-level version of Conversation protocol where the versions are explicitly defined at go/conversation-versions.",
        ),
    ] = None
    """
    A top-level version of Conversation protocol where the versions are explicitly defined at go/conversation-versions.
    """

    cross_device_execution_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiCrossDeviceExecutionCapability],
        FieldMetadata(alias="crossDeviceExecutionCapabilities"),
        pydantic.Field(alias="crossDeviceExecutionCapabilities", description="For torus x-device execution support"),
    ] = None
    """
    For torus x-device execution support
    """

    gacs_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiGacsCapabilities],
        FieldMetadata(alias="gacsCapabilities"),
        pydantic.Field(alias="gacsCapabilities"),
    ] = None
    gcm_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiGcmCapabilities],
        FieldMetadata(alias="gcmCapabilities"),
        pydantic.Field(alias="gcmCapabilities"),
    ] = None
    live_tv_channel_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiLiveTvChannelCapabilities],
        FieldMetadata(alias="liveTvChannelCapabilities"),
        pydantic.Field(alias="liveTvChannelCapabilities", description="Capabilities related to live TV channels."),
    ] = None
    """
    Capabilities related to live TV channels.
    """

    oem_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiOemCapabilities],
        FieldMetadata(alias="oemCapabilities"),
        pydantic.Field(
            alias="oemCapabilities",
            description="List of actions OEM supports. This includes built-in actions and custom actions.",
        ),
    ] = None
    """
    List of actions OEM supports. This includes built-in actions and custom actions.
    """

    on_device_assistant_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiOnDeviceAssistantCapabilities],
        FieldMetadata(alias="onDeviceAssistantCapabilities"),
        pydantic.Field(alias="onDeviceAssistantCapabilities", description="on-device Assistant capabilities"),
    ] = None
    """
    on-device Assistant capabilities
    """

    on_device_smart_home_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiOnDeviceSmartHomeCapabilities],
        FieldMetadata(alias="onDeviceSmartHomeCapabilities"),
        pydantic.Field(
            alias="onDeviceSmartHomeCapabilities",
            description="Capability bits for on-device Smart Home. go/framework-for-local-semex",
        ),
    ] = None
    """
    Capability bits for on-device Smart Home. go/framework-for-local-semex
    """

    on_device_storage_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiOnDeviceStorageCapabilities],
        FieldMetadata(alias="onDeviceStorageCapabilities"),
        pydantic.Field(
            alias="onDeviceStorageCapabilities", description="Reflects the storage capabilities on the device."
        ),
    ] = None
    """
    Reflects the storage capabilities on the device.
    """

    operating_system: typing_extensions.Annotated[
        typing.Optional[AssistantApiSoftwareCapabilitiesOperatingSystem],
        FieldMetadata(alias="operatingSystem"),
        pydantic.Field(alias="operatingSystem", description="The operating system of the device."),
    ] = None
    """
    The operating system of the device.
    """

    ordered_live_tv_providers: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiLiveTvProvider]],
        FieldMetadata(alias="orderedLiveTvProviders"),
        pydantic.Field(
            alias="orderedLiveTvProviders",
            description="An ordered list containing the live tv providers available in the client. The order of the providers reflects the ranking in the client and will be respected by server as well.",
        ),
    ] = None
    """
    An ordered list containing the live tv providers available in the client. The order of the providers reflects the ranking in the client and will be respected by server as well.
    """

    selina_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiSelinaCapabilites],
        FieldMetadata(alias="selinaCapabilities"),
        pydantic.Field(alias="selinaCapabilities", description="The Soli capabilities on Elaine. go/dingo-dc-software"),
    ] = None
    """
    The Soli capabilities on Elaine. go/dingo-dc-software
    """

    settings_app_capabilities: typing_extensions.Annotated[
        typing.Optional[AssistantApiSettingsAppCapabilities],
        FieldMetadata(alias="settingsAppCapabilities"),
        pydantic.Field(alias="settingsAppCapabilities"),
    ] = None
    supported_client_op: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiSupportedClientOp]],
        FieldMetadata(alias="supportedClientOp"),
        pydantic.Field(alias="supportedClientOp"),
    ] = None
    supported_features: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedFeatures],
        FieldMetadata(alias="supportedFeatures"),
        pydantic.Field(alias="supportedFeatures"),
    ] = None
    supported_msg_version: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedProtocolVersion],
        FieldMetadata(alias="supportedMsgVersion"),
        pydantic.Field(alias="supportedMsgVersion"),
    ] = None
    supported_provider_types: typing_extensions.Annotated[
        typing.Optional[AssistantApiSupportedProviderTypes],
        FieldMetadata(alias="supportedProviderTypes"),
        pydantic.Field(alias="supportedProviderTypes"),
    ] = None
    surface_properties: typing_extensions.Annotated[
        typing.Optional[AssistantApiSurfaceProperties],
        FieldMetadata(alias="surfaceProperties"),
        pydantic.Field(alias="surfaceProperties"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
