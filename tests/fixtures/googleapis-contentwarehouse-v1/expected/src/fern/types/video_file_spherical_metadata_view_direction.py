

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoFileSphericalMetadataViewDirection(UniversalBaseModel):
    heading_degrees: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="headingDegrees"), pydantic.Field(alias="headingDegrees")
    ] = None
    pitch_degrees: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="pitchDegrees"), pydantic.Field(alias="pitchDegrees")
    ] = None
    roll_degrees: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="rollDegrees"), pydantic.Field(alias="rollDegrees")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
