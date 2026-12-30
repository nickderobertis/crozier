

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_cast_app_info import AssistantApiCoreTypesCastAppInfo


class AssistantApiCameraReceiverCapabilities(UniversalBaseModel):
    """
    These capabilities present the capability of the device running camera receiver apps.
    """

    has_limited_camera_stream_capability: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasLimitedCameraStreamCapability"),
        pydantic.Field(
            alias="hasLimitedCameraStreamCapability",
            description="Whether the device has limited camera stream capability. If true, check supported_camera_receivers for detailed supported cameras.",
        ),
    ] = None
    """
    Whether the device has limited camera stream capability. If true, check supported_camera_receivers for detailed supported cameras.
    """

    supported_camera_receivers: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCoreTypesCastAppInfo]],
        FieldMetadata(alias="supportedCameraReceivers"),
        pydantic.Field(
            alias="supportedCameraReceivers",
            description="The camera receiver cast apps the device supports. Only used if has_limited_camera_stream_capability is true.",
        ),
    ] = None
    """
    The camera receiver cast apps the device supports. Only used if has_limited_camera_stream_capability is true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
