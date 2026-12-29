

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_understanding_indexing_feature import ImageUnderstandingIndexingFeature
from .image_understanding_indexing_image_region import ImageUnderstandingIndexingImageRegion
from .image_understanding_indexing_label_group import ImageUnderstandingIndexingLabelGroup


class ImageUnderstandingIndexingAnnotation(UniversalBaseModel):
    """
    Annotation packs various recognition, detection, embedding, and parsing results. One Annotation per bounding box detection.
    """

    feature: typing.Optional[typing.List[ImageUnderstandingIndexingFeature]] = pydantic.Field(default=None)
    """
    Multiple feature embeddings for this bounding box.
    """

    label_group: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageUnderstandingIndexingLabelGroup]],
        FieldMetadata(alias="labelGroup"),
        pydantic.Field(alias="labelGroup", description="Multiple label annotations for this bounding box."),
    ] = None
    """
    Multiple label annotations for this bounding box.
    """

    roi: typing.Optional[ImageUnderstandingIndexingImageRegion] = pydantic.Field(default=None)
    """
    Detected bounding box. Leave it not set for whole image annotation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
