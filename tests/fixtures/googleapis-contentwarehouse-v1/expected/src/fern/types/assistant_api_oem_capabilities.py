

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_third_party_action_config import AssistantApiThirdPartyActionConfig
from .assistant_devices_platform_proto_cloud_capability import AssistantDevicesPlatformProtoCloudCapability
from .assistant_devices_platform_proto_internal_capability import AssistantDevicesPlatformProtoInternalCapability


class AssistantApiOemCapabilities(UniversalBaseModel):
    """
    Encapsulates the action capabilities of the OEM device. This data is merged from Device Model lookup, per-device registration, and per-request context. This data is sent to NLU layer for query understanding.
    """

    cloud_capability: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoCloudCapability],
        FieldMetadata(alias="cloudCapability"),
        pydantic.Field(
            alias="cloudCapability",
            description="The OEM Cloud execution capability of this device, containing routing details for cloud fulfillment.",
        ),
    ] = None
    """
    The OEM Cloud execution capability of this device, containing routing details for cloud fulfillment.
    """

    cloud_device_capabilities: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="cloudDeviceCapabilities"),
        pydantic.Field(
            alias="cloudDeviceCapabilities",
            description="If fulfillment is done via 3P cloud and 3P supports device capabilities, this field will be set.",
        ),
    ] = None
    """
    If fulfillment is done via 3P cloud and 3P supports device capabilities, this field will be set.
    """

    device_model_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelId"),
        pydantic.Field(alias="deviceModelId", description="Device Model Id from DeviceModelPackage."),
    ] = None
    """
    Device Model Id from DeviceModelPackage.
    """

    device_model_revision_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelRevisionId"),
        pydantic.Field(alias="deviceModelRevisionId", description="Device Model Revision Id from DeviceModelPackage."),
    ] = None
    """
    Device Model Revision Id from DeviceModelPackage.
    """

    device_specific_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceSpecificData"),
        pydantic.Field(
            alias="deviceSpecificData",
            description="Opaque supported action data related to a specific domain of devices, for example for car. go/car-talk-registration-model",
        ),
    ] = None
    """
    Opaque supported action data related to a specific domain of devices, for example for car. go/car-talk-registration-model
    """

    internal_capability: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoInternalCapability],
        FieldMetadata(alias="internalCapability"),
        pydantic.Field(
            alias="internalCapability",
            description="Internal-only config containing metadata about the Device Model, for example to control the ranking behavior.",
        ),
    ] = None
    """
    Internal-only config containing metadata about the Device Model, for example to control the ranking behavior.
    """

    third_party_action_config: typing_extensions.Annotated[
        typing.Optional[AssistantApiThirdPartyActionConfig],
        FieldMetadata(alias="thirdPartyActionConfig"),
        pydantic.Field(
            alias="thirdPartyActionConfig",
            description="3P Action Metadata, populated from the Device Model lookup and the client request parameters. For example, an Assistant SDK request would have the billed project id of the Assistant request added here in order to enable any Device Actions developed using the same Google Cloud project. This data is sent to Service Engine to mask triggering for Device Actions.",
        ),
    ] = None
    """
    3P Action Metadata, populated from the Device Model lookup and the client request parameters. For example, an Assistant SDK request would have the billed project id of the Assistant request added here in order to enable any Device Actions developed using the same Google Cloud project. This data is sent to Service Engine to mask triggering for Device Actions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
