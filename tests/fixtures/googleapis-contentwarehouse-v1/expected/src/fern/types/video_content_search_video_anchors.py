

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_anchors_thumbnail_info import VideoContentSearchAnchorsThumbnailInfo
from .video_content_search_entity_group_info import VideoContentSearchEntityGroupInfo
from .video_content_search_video_anchor import VideoContentSearchVideoAnchor
from .video_content_search_video_anchors_anchor_type import VideoContentSearchVideoAnchorsAnchorType
from .video_content_search_video_anchors_filter_reason_item import VideoContentSearchVideoAnchorsFilterReasonItem
from .video_content_search_video_anchors_merged_anchors_sources_item import (
    VideoContentSearchVideoAnchorsMergedAnchorsSourcesItem,
)
from .video_content_search_video_anchors_score_info import VideoContentSearchVideoAnchorsScoreInfo
from .video_content_search_video_introduction import VideoContentSearchVideoIntroduction


class VideoContentSearchVideoAnchors(UniversalBaseModel):
    """
    A video can have a list of text anchors, which have different anchor types. Next ID: 15
    """

    anchor_type: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorsAnchorType],
        FieldMetadata(alias="anchorType"),
        pydantic.Field(alias="anchorType"),
    ] = None
    entity_group_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchEntityGroupInfo],
        FieldMetadata(alias="entityGroupInfo"),
        pydantic.Field(
            alias="entityGroupInfo", description="The list of entity groups derived from the caption entities."
        ),
    ] = None
    """
    The list of entity groups derived from the caption entities.
    """

    experimental_predicted_queryless_toc_usefulness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalPredictedQuerylessTocUsefulness"),
        pydantic.Field(
            alias="experimentalPredictedQuerylessTocUsefulness",
            description="Same as above, but used for experimenting with new models.",
        ),
    ] = None
    """
    Same as above, but used for experimenting with new models.
    """

    filter_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchVideoAnchorsFilterReasonItem]],
        FieldMetadata(alias="filterReason"),
        pydantic.Field(alias="filterReason", description="If is_filtered is true, this field illustrates the reasons."),
    ] = None
    """
    If is_filtered is true, this field illustrates the reasons.
    """

    is_filtered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFiltered"),
        pydantic.Field(alias="isFiltered", description="If true, the anchor set is filtered and not served online."),
    ] = None
    """
    If true, the anchor set is filtered and not served online.
    """

    merged_anchors_sources: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchVideoAnchorsMergedAnchorsSourcesItem]],
        FieldMetadata(alias="mergedAnchorsSources"),
        pydantic.Field(
            alias="mergedAnchorsSources",
            description="The anchor sources being used to generate this merged anchors. This field is filled only when this is a merged anchor.",
        ),
    ] = None
    """
    The anchor sources being used to generate this merged anchors. This field is filled only when this is a merged anchor.
    """

    predicted_queryless_toc_usefulness: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="predictedQuerylessTocUsefulness"),
        pydantic.Field(
            alias="predictedQuerylessTocUsefulness",
            description="The score that predicts the usefulness of this anchor set on the Huh table of contents eval without considering the query.",
        ),
    ] = None
    """
    The score that predicts the usefulness of this anchor set on the Huh table of contents eval without considering the query.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The quality of the anchor set.
    """

    score_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorsScoreInfo],
        FieldMetadata(alias="scoreInfo"),
        pydantic.Field(alias="scoreInfo", description="Additional scoring info used for debugging."),
    ] = None
    """
    Additional scoring info used for debugging.
    """

    should_serve_thumbnails: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="shouldServeThumbnails"),
        pydantic.Field(
            alias="shouldServeThumbnails",
            description="Whether or not thumbnails should be displayed when serving anchors.",
        ),
    ] = None
    """
    Whether or not thumbnails should be displayed when serving anchors.
    """

    thumbnail_forced: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="thumbnailForced"),
        pydantic.Field(
            alias="thumbnailForced",
            description="This field indicates that the thumbnail should be hidden but is forced to show.",
        ),
    ] = None
    """
    This field indicates that the thumbnail should be hidden but is forced to show.
    """

    thumbnail_set_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchAnchorsThumbnailInfo],
        FieldMetadata(alias="thumbnailSetInfo"),
        pydantic.Field(alias="thumbnailSetInfo", description="Information about the set of thumbnails."),
    ] = None
    """
    Information about the set of thumbnails.
    """

    video_anchor: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchVideoAnchor]],
        FieldMetadata(alias="videoAnchor"),
        pydantic.Field(alias="videoAnchor"),
    ] = None
    video_introduction: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoIntroduction],
        FieldMetadata(alias="videoIntroduction"),
        pydantic.Field(alias="videoIntroduction", description="Information about the video's introduction segment."),
    ] = None
    """
    Information about the video's introduction segment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoAnchors)
