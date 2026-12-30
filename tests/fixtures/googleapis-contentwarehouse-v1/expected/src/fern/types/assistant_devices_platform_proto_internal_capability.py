

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_cloud_endpoint import AssistantDevicesPlatformProtoCloudEndpoint
from .assistant_devices_platform_proto_internal_capability_stadia_assistant_config import (
    AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfig,
)


class AssistantDevicesPlatformProtoInternalCapability(UniversalBaseModel):
    """
    Capabilities that may only be set internally. Only internal callers (i.e. Googlers or Google owned projects) will be able to set these, thanks to go/assistant-device-model-package-ownership.
    """

    allowed_assistant_sdk_auth_project_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="allowedAssistantSdkAuthProjectIds"),
        pydantic.Field(
            alias="allowedAssistantSdkAuthProjectIds",
            description="When using the Assistant SDK (Embedded Assistant API), the project id used to authenticate the gRPC request is checked and must match against the project id of the Device Model. We will additionally allow the project ids listed in the device model here to be let through. See https://docs.google.com/document/d/1InAczpQJs6LCH1l--2yy67JM9hsBJbiL57fusnL3A8A",
        ),
    ] = None
    """
    When using the Assistant SDK (Embedded Assistant API), the project id used to authenticate the gRPC request is checked and must match against the project id of the Device Model. We will additionally allow the project ids listed in the device model here to be let through. See https://docs.google.com/document/d/1InAczpQJs6LCH1l--2yy67JM9hsBJbiL57fusnL3A8A
    """

    app_capabilities_from_device_install_apps: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="appCapabilitiesFromDeviceInstallApps"),
        pydantic.Field(
            alias="appCapabilitiesFromDeviceInstallApps",
            description="Load the assistant.api.AppCapabilities from DEVICE_INSTALLED_APP footprint corpus. See go/edoras-geller.",
        ),
    ] = None
    """
    Load the assistant.api.AppCapabilities from DEVICE_INSTALLED_APP footprint corpus. See go/edoras-geller.
    """

    cloud_device_action_endpoint: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoCloudEndpoint],
        FieldMetadata(alias="cloudDeviceActionEndpoint"),
        pydantic.Field(
            alias="cloudDeviceActionEndpoint",
            description="Uses this endpoint for device action fulfillment when there's no endpoint in syndication_metadata. 1p surfaces/devices such as telephone can enable this for its cloud action fulfillment without enabling the whole syndication experience.",
        ),
    ] = None
    """
    Uses this endpoint for device action fulfillment when there's no endpoint in syndication_metadata. 1p surfaces/devices such as telephone can enable this for its cloud action fulfillment without enabling the whole syndication experience.
    """

    device_actions_eligible_for_high_confidence: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="deviceActionsEligibleForHighConfidence"),
        pydantic.Field(
            alias="deviceActionsEligibleForHighConfidence",
            description="Signals that the model will have updated ranking behavior as described in https://docs.google.com/document/d/1SN_AgadRr_cdIrFe-qgRbIX2J1sOE7lcRXAvM1GUPoU.",
        ),
    ] = None
    """
    Signals that the model will have updated ranking behavior as described in https://docs.google.com/document/d/1SN_AgadRr_cdIrFe-qgRbIX2J1sOE7lcRXAvM1GUPoU.
    """

    force_sign_in: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="forceSignIn"),
        pydantic.Field(
            alias="forceSignIn",
            description="Make Google sign-in mandatory for using Google Assistant on the device. (This bit is initially added for Samsung TV.)",
        ),
    ] = None
    """
    Make Google sign-in mandatory for using Google Assistant on the device. (This bit is initially added for Samsung TV.)
    """

    force_third_party_device_id_for_device_lookup: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="forceThirdPartyDeviceIdForDeviceLookup"),
        pydantic.Field(
            alias="forceThirdPartyDeviceIdForDeviceLookup",
            description="When looking up device (for example for disclosure consent check), then always use the third party device id for lookup instead of any other device id which would normally have higher precedence, such as cast_device_id.",
        ),
    ] = None
    """
    When looking up device (for example for disclosure consent check), then always use the third party device id for lookup instead of any other device id which would normally have higher precedence, such as cast_device_id.
    """

    force_transactions_authentication: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="forceTransactionsAuthentication"),
        pydantic.Field(
            alias="forceTransactionsAuthentication",
            description='Adds "transactions.AUTHENTICATION" for car automation probers. Since the probers run as Assistant SDK requests, voice match always fails for car automation requests, so we add this client op as a hack to allow probers to appear as personal devices and bypass voice match. See b/137221645.',
        ),
    ] = None
    """
    Adds "transactions.AUTHENTICATION" for car automation probers. Since the probers run as Assistant SDK requests, voice match always fails for car automation requests, so we add this client op as a hack to allow probers to appear as personal devices and bypass voice match. See b/137221645.
    """

    has_custom_search_results_rendering: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCustomSearchResultsRendering"),
        pydantic.Field(
            alias="hasCustomSearchResultsRendering",
            description='Signals that this device can "render" raw search results even with no screen (e.g., using a text reader). If this is true, fallback search results can be returned as a custom device action in a SearchResults message. http://google3/assistant/embedded/proto_translation/utils/proto/search_results.proto',
        ),
    ] = None
    """
    Signals that this device can "render" raw search results even with no screen (e.g., using a text reader). If this is true, fallback search results can be returned as a custom device action in a SearchResults message. http://google3/assistant/embedded/proto_translation/utils/proto/search_results.proto
    """

    override_project_id_for_device_lookup: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="overrideProjectIdForDeviceLookup"),
        pydantic.Field(
            alias="overrideProjectIdForDeviceLookup",
            description="When looking up device (for example for disclosure consent check), use this project id as part of the primary key for the device lookup (i.e. instead of the device_config.agent_id.) The precedence is as follows: 1) this field, if set for the device's device model 2) device_config.agent_id 3) device_model.project_id",
        ),
    ] = None
    """
    When looking up device (for example for disclosure consent check), use this project id as part of the primary key for the device lookup (i.e. instead of the device_config.agent_id.) The precedence is as follows: 1) this field, if set for the device's device model 2) device_config.agent_id 3) device_model.project_id
    """

    stadia_assistant_config: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfig],
        FieldMetadata(alias="stadiaAssistantConfig"),
        pydantic.Field(alias="stadiaAssistantConfig"),
    ] = None
    telephone_attribution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="telephoneAttribution"),
        pydantic.Field(
            alias="telephoneAttribution",
            description="Telephone server is able to send attribution to user feature phone. See go/telephone-attribution.",
        ),
    ] = None
    """
    Telephone server is able to send attribution to user feature phone. See go/telephone-attribution.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
