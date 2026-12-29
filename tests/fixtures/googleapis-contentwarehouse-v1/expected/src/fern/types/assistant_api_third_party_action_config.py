

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_third_party_action_config_project_config import AssistantApiThirdPartyActionConfigProjectConfig
from .assistant_devices_platform_proto_device_action_capability import (
    AssistantDevicesPlatformProtoDeviceActionCapability,
)


class AssistantApiThirdPartyActionConfig(UniversalBaseModel):
    """
    3P Action Metadata. Next ID: 3
    """

    device_action_capability: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoDeviceActionCapability],
        FieldMetadata(alias="deviceActionCapability"),
        pydantic.Field(alias="deviceActionCapability", description="DeviceActionCapability from DeviceModelPackage."),
    ] = None
    """
    DeviceActionCapability from DeviceModelPackage.
    """

    project_configs: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiThirdPartyActionConfigProjectConfig]],
        FieldMetadata(alias="projectConfigs"),
        pydantic.Field(alias="projectConfigs", description="List of Action project capabilities."),
    ] = None
    """
    List of Action project capabilities.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
