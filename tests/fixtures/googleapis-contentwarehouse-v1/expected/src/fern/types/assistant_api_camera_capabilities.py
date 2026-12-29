

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCameraCapabilities(UniversalBaseModel):
    """
    These capabilities represent the camera features associated with the device.
    """

    face_match_capable: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="faceMatchCapable"),
        pydantic.Field(alias="faceMatchCapable", description="Whether the device supports Face Match."),
    ] = None
    """
    Whether the device supports Face Match.
    """

    has_camera: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCamera"),
        pydantic.Field(alias="hasCamera", description="Whether the device has a camera."),
    ] = None
    """
    Whether the device has a camera.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
