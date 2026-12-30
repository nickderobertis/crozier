

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_frame_identifier_multi_thumbnail_variant import (
    ImageRepositoryFrameIdentifierMultiThumbnailVariant,
)
from .image_repository_frame_identifier_preview_frame_zero_variant import (
    ImageRepositoryFrameIdentifierPreviewFrameZeroVariant,
)
from .image_repository_frame_identifier_thumbnail_variant import ImageRepositoryFrameIdentifierThumbnailVariant


class ImageRepositoryFrameIdentifier(UniversalBaseModel):
    """
    Identifier for frames associated with a video.
    """

    multi_thumbnail_variant: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFrameIdentifierMultiThumbnailVariant],
        FieldMetadata(alias="multiThumbnailVariant"),
        pydantic.Field(alias="multiThumbnailVariant"),
    ] = None
    preview_frame_zero_variant: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFrameIdentifierPreviewFrameZeroVariant],
        FieldMetadata(alias="previewFrameZeroVariant"),
        pydantic.Field(alias="previewFrameZeroVariant"),
    ] = None
    thumbnail_variant: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryFrameIdentifierThumbnailVariant],
        FieldMetadata(alias="thumbnailVariant"),
        pydantic.Field(alias="thumbnailVariant"),
    ] = None
    timestamp_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timestampMs"),
        pydantic.Field(
            alias="timestampMs", description="Offset of the frame from the beginning of the video (in milliseconds)."
        ),
    ] = None
    """
    Offset of the frame from the beginning of the video (in milliseconds).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
