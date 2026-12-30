

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .assistant_api_gacs_capabilities_tts_encoding import AssistantApiGacsCapabilitiesTtsEncoding
from .google_assistant_accessory_v1response_config import GoogleAssistantAccessoryV1ResponseConfig


class AssistantApiGacsCapabilities(UniversalBaseModel):
    """
    Capabilities of Google assistant conversation service(GACS) devices. These capabilites including supported GACS actions and response size limitations.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(
            alias="deviceId",
            description="DeviceId of the accessory device (eg. watch) Commonly the go/dusi (eg. client_instance_id) is provided.",
        ),
    ] = None
    """
    DeviceId of the accessory device (eg. watch) Commonly the go/dusi (eg. client_instance_id) is provided.
    """

    response_config: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1ResponseConfig],
        FieldMetadata(alias="responseConfig"),
        pydantic.Field(alias="responseConfig", description="Configuration sent by device."),
    ] = None
    """
    Configuration sent by device.
    """

    tts_encoding: typing_extensions.Annotated[
        typing.Optional[AssistantApiGacsCapabilitiesTtsEncoding],
        FieldMetadata(alias="ttsEncoding"),
        pydantic.Field(alias="ttsEncoding", description="DEPRECATED: Format of TTS audio requested by the device."),
    ] = None
    """
    DEPRECATED: Format of TTS audio requested by the device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
