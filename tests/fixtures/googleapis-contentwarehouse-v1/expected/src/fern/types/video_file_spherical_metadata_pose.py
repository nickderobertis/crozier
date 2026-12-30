

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoFileSphericalMetadataPose(UniversalBaseModel):
    """
    Specifies the compass heading, pitch & roll for the origin of the projection. The origin for the "equirectangular" projection is the center of the image. The origin for the other projection types is defined as the location in the image that corresponds to the origin of an "equirectangular" projection.
    """

    heading_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="headingDegrees"), pydantic.Field(alias="headingDegrees")
    ] = None
    pitch_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="pitchDegrees"), pydantic.Field(alias="pitchDegrees")
    ] = None
    roll_degrees: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="rollDegrees"), pydantic.Field(alias="rollDegrees")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
