

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .drishti_dense_feature_data import DrishtiDenseFeatureData
from .image_data import ImageData


class VideoContentSearchAnchorThumbnailInfo(UniversalBaseModel):
    color_entropy: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="colorEntropy"),
        pydantic.Field(alias="colorEntropy", description="Entropy of the clustered color distribution."),
    ] = None
    """
    Entropy of the clustered color distribution.
    """

    image_data: typing_extensions.Annotated[
        typing.Optional[ImageData],
        FieldMetadata(alias="imageData"),
        pydantic.Field(alias="imageData", description="Thumbnail image data for SafeSearch classification."),
    ] = None
    """
    Thumbnail image data for SafeSearch classification.
    """

    is_unsafe: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isUnsafe"),
        pydantic.Field(
            alias="isUnsafe",
            description="Convenience field that consolidates signals for whether this thumbnail is safe.",
        ),
    ] = None
    """
    Convenience field that consolidates signals for whether this thumbnail is safe.
    """

    starburst_v4embedding: typing_extensions.Annotated[
        typing.Optional[DrishtiDenseFeatureData],
        FieldMetadata(alias="starburstV4Embedding"),
        pydantic.Field(alias="starburstV4Embedding", description="64d float vector of starburst v4 embedings."),
    ] = None
    """
    64d float vector of starburst v4 embedings.
    """

    thumbnail_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailBytes"),
        pydantic.Field(alias="thumbnailBytes", description="The raw data for a thumbnail."),
    ] = None
    """
    The raw data for a thumbnail.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchAnchorThumbnailInfo)
