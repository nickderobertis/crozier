

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_anchor_thumbnail import VideoContentSearchAnchorThumbnail
from .video_content_search_named_entity import VideoContentSearchNamedEntity
from .video_content_search_token_timing_info import VideoContentSearchTokenTimingInfo
from .video_content_search_video_anchor_anchor_type import VideoContentSearchVideoAnchorAnchorType
from .video_content_search_video_anchor_filter_reason_item import VideoContentSearchVideoAnchorFilterReasonItem
from .video_content_search_video_anchor_score_info import VideoContentSearchVideoAnchorScoreInfo
from .video_content_search_visual_features import VideoContentSearchVisualFeatures


class VideoContentSearchVideoAnchor(UniversalBaseModel):
    """
    Next ID: 23
    """

    anchor_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="anchorScore"),
        pydantic.Field(alias="anchorScore", description="The score indicating anchor confidence."),
    ] = None
    """
    The score indicating anchor confidence.
    """

    anchor_type: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorAnchorType],
        FieldMetadata(alias="anchorType"),
        pydantic.Field(alias="anchorType", description="Specifies the type of the anchor."),
    ] = None
    """
    Specifies the type of the anchor.
    """

    context_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contextText"),
        pydantic.Field(
            alias="contextText", description="Context text from ASR of long duration, used for longT5 models."
        ),
    ] = None
    """
    Context text from ASR of long duration, used for longT5 models.
    """

    destination_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="destinationUrl"),
        pydantic.Field(
            alias="destinationUrl",
            description="When set, this is the link that should be used when clicking on a video anchor. This should jump to the given time in the video.",
        ),
    ] = None
    """
    When set, this is the link that should be used when clicking on a video anchor. This should jump to the given time in the video.
    """

    duration: typing.Optional[str] = pydantic.Field(default=None)
    """
    The duration of the video anchor in milliseconds.
    """

    entity_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="entityScore"),
        pydantic.Field(
            alias="entityScore", description="The score indicating the usefulness of the entity identified by 'mid'."
        ),
    ] = None
    """
    The score indicating the usefulness of the entity identified by 'mid'.
    """

    filter_reason: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchVideoAnchorFilterReasonItem]],
        FieldMetadata(alias="filterReason"),
        pydantic.Field(alias="filterReason", description="If is_filtered is true, this field illustrates the reasons."),
    ] = None
    """
    If is_filtered is true, this field illustrates the reasons.
    """

    is_filtered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFiltered"),
        pydantic.Field(alias="isFiltered", description="If true, the anchor is filtered and not served online."),
    ] = None
    """
    If true, the anchor is filtered and not served online.
    """

    is_safe: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSafe"),
        pydantic.Field(
            alias="isSafe", description="Convenience field that consolidates signals for whether this label is safe."
        ),
    ] = None
    """
    Convenience field that consolidates signals for whether this label is safe.
    """

    is_scuti_bad: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isScutiBad"),
        pydantic.Field(alias="isScutiBad", description="whether this label is bad by go/scuti"),
    ] = None
    """
    whether this label is bad by go/scuti
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text label of the video anchor.
    """

    label_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="labelScore"),
        pydantic.Field(alias="labelScore", description="The score indicating label confidence."),
    ] = None
    """
    The score indicating label confidence.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The mid of the video anchor.
    """

    named_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchNamedEntity]],
        FieldMetadata(alias="namedEntity"),
        pydantic.Field(alias="namedEntity", description="Specifies named enitities the label has."),
    ] = None
    """
    Specifies named enitities the label has.
    """

    precision_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="precisionScore"),
        pydantic.Field(
            alias="precisionScore",
            description="The precision for which the anchor should trigger. For example, if the desired precision is 95%, anchors with precision_score < 0.95 should be removed.",
        ),
    ] = None
    """
    The precision for which the anchor should trigger. For example, if the desired precision is 95%, anchors with precision_score < 0.95 should be removed.
    """

    score_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoAnchorScoreInfo],
        FieldMetadata(alias="scoreInfo"),
        pydantic.Field(alias="scoreInfo", description="Additional scoring info used for debugging."),
    ] = None
    """
    Additional scoring info used for debugging.
    """

    starburst_features: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVisualFeatures],
        FieldMetadata(alias="starburstFeatures"),
        pydantic.Field(
            alias="starburstFeatures",
            description="Visual tokens for the anchor. Eg. starbust feature vectors for several frames concatenated together.",
        ),
    ] = None
    """
    Visual tokens for the anchor. Eg. starbust feature vectors for several frames concatenated together.
    """

    thumbnail: typing.Optional[VideoContentSearchAnchorThumbnail] = pydantic.Field(default=None)
    """
    Data about the thumbnail to display for this anchor.
    """

    thumbnail_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="thumbnailUrl"),
        pydantic.Field(alias="thumbnailUrl", description="The url for a frame to display for this anchor."),
    ] = None
    """
    The url for a frame to display for this anchor.
    """

    time: typing.Optional[str] = pydantic.Field(default=None)
    """
    The time stamp of the video anchor in milliseconds.
    """

    token_timing_info: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchTokenTimingInfo]],
        FieldMetadata(alias="tokenTimingInfo"),
        pydantic.Field(alias="tokenTimingInfo", description="Timing info for each token in the anchor label."),
    ] = None
    """
    Timing info for each token in the anchor label.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoAnchor)
