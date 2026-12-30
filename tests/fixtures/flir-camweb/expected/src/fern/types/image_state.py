

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_state_stream import ImageStateStream


class ImageState(UniversalBaseModel):
    stream: typing.Optional[ImageStateStream] = None
    flip_horizontal: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="flipHorizontal"), pydantic.Field(alias="flipHorizontal")
    ] = None
    flip_vertical: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="flipVertical"), pydantic.Field(alias="flipVertical")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
