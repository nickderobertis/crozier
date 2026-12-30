

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .image_base_thumbnail_metadata import ImageBaseThumbnailMetadata
from .video_content_search_anchor_thumbnail_info import VideoContentSearchAnchorThumbnailInfo


class VideoContentSearchAnchorThumbnail(UniversalBaseModel):
    """
    Properties of the thumbnail image to show for an anchor.
    """

    imagesearch_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imagesearchDocid"),
        pydantic.Field(
            alias="imagesearchDocid", description="Serving docid for the thumbnail in the images-tbn tables."
        ),
    ] = None
    """
    Serving docid for the thumbnail in the images-tbn tables.
    """

    is_thumbnail_missing: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isThumbnailMissing"),
        pydantic.Field(
            alias="isThumbnailMissing", description="Set to true when no thumbnail could be generated for this anchor."
        ),
    ] = None
    """
    Set to true when no thumbnail could be generated for this anchor.
    """

    serving_metadata: typing_extensions.Annotated[
        typing.Optional[ImageBaseThumbnailMetadata],
        FieldMetadata(alias="servingMetadata"),
        pydantic.Field(
            alias="servingMetadata",
            description="Metadata about the anchor thumbnail computed by Amarna, including dimensions and the size in bytes.",
        ),
    ] = None
    """
    Metadata about the anchor thumbnail computed by Amarna, including dimensions and the size in bytes.
    """

    thumbnail_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchAnchorThumbnailInfo],
        FieldMetadata(alias="thumbnailInfo"),
        pydantic.Field(alias="thumbnailInfo", description="Information about the thumbnail anchor."),
    ] = None
    """
    Information about the thumbnail anchor.
    """

    timestamp_ms: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="timestampMs"),
        pydantic.Field(alias="timestampMs", description="Millisecond timestamp of the frame used for the thumbnail."),
    ] = None
    """
    Millisecond timestamp of the frame used for the thumbnail.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchAnchorThumbnail)
