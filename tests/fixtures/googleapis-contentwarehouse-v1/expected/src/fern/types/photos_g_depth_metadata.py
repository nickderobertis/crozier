

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosGDepthMetadata(UniversalBaseModel):
    """
    Metadata in the GDepth XMP block. Note that GDepth::Data is not copied into this message.
    """

    far: typing.Optional[float] = pydantic.Field(default=None)
    """
    Depth map far plane distance.
    """

    format: typing.Optional[str] = pydantic.Field(default=None)
    """
    Depth map format.
    """

    image_height: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageHeight"),
        pydantic.Field(alias="imageHeight", description="Depth map source image height."),
    ] = None
    """
    Depth map source image height.
    """

    image_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageWidth"),
        pydantic.Field(alias="imageWidth", description="Depth map source image width."),
    ] = None
    """
    Depth map source image width.
    """

    mime: typing.Optional[str] = pydantic.Field(default=None)
    """
    Depth map mime type.
    """

    near: typing.Optional[float] = pydantic.Field(default=None)
    """
    Depth map near plane distance.
    """

    units: typing.Optional[str] = pydantic.Field(default=None)
    """
    Depth map units of distance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
