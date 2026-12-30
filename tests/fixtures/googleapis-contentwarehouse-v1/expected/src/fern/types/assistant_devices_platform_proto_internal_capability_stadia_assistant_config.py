

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_devices_platform_proto_internal_capability_stadia_assistant_config_stadia_platform import (
    AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfigStadiaPlatform,
)


class AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfig(UniversalBaseModel):
    """
    The StadiaAssistantConfig. This field should only be set if the device model is a Stadia.
    """

    stadia_platform: typing_extensions.Annotated[
        typing.Optional[AssistantDevicesPlatformProtoInternalCapabilityStadiaAssistantConfigStadiaPlatform],
        FieldMetadata(alias="stadiaPlatform"),
        pydantic.Field(alias="stadiaPlatform"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
