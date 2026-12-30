

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoFileSphericalMetadataFovBounds(UniversalBaseModel):
    end_tilt_in_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="endTiltInDegrees"), pydantic.Field(alias="endTiltInDegrees")
    ] = None
    end_yaw_in_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="endYawInDegrees"), pydantic.Field(alias="endYawInDegrees")
    ] = None
    start_tilt_in_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="startTiltInDegrees"), pydantic.Field(alias="startTiltInDegrees")
    ] = None
    start_yaw_in_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="startYawInDegrees"), pydantic.Field(alias="startYawInDegrees")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
