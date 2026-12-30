

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoFileSphericalMetadataEquirectProjection(UniversalBaseModel):
    """
    Specifies usage of equirectangular projection. More specifically, these are the proportion of projection cropped from each edge not covered by the video frame. For uncropped frame, all values are 0. For v1 metadata, this contains CroppedArea information (CroppedAreaLeftPixels, CroppedAreaTopPixels, CroppedAreaImageWidthPixels, CroppedAreaImageHeightPixels)
    """

    projection_bounds_bottom: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="projectionBoundsBottom"),
        pydantic.Field(alias="projectionBoundsBottom"),
    ] = None
    projection_bounds_left: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="projectionBoundsLeft"), pydantic.Field(alias="projectionBoundsLeft")
    ] = None
    projection_bounds_right: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="projectionBoundsRight"),
        pydantic.Field(alias="projectionBoundsRight"),
    ] = None
    projection_bounds_top: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="projectionBoundsTop"), pydantic.Field(alias="projectionBoundsTop")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
