

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .photos_vision_groundtruthdb_normalized_bounding_box import PhotosVisionGroundtruthdbNormalizedBoundingBox


class ImageUnderstandingIndexingImageRegion(UniversalBaseModel):
    """
    Image region produced by a detector.
    """

    box: typing.Optional[PhotosVisionGroundtruthdbNormalizedBoundingBox] = pydantic.Field(default=None)
    """
    Bounding box normalized to [0,1] scale independent on the image size. For example if the original image has the size 1600x1200, the rectangle [200, 200, 800, 600] from the image would have a normalized bounding box [1/8, 1/6, 1/2, 1/2].
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Box confidence score. This is used to store the confidence of the box proposal, not the score associated with any specific labels. The box proposal confidence score is a float number per region between [0, 1] indicating how likely a box contains an "object".
    """

    version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
