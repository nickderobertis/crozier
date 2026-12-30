

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_video_actions import VideoContentSearchVideoActions
from .video_content_search_video_anchors import VideoContentSearchVideoAnchors
from .video_content_search_video_info import VideoContentSearchVideoInfo
from .video_content_search_video_score_info import VideoContentSearchVideoScoreInfo


class VideoContentSearchVideoAnchorSets(UniversalBaseModel):
    """
    One video can have multiple types of text anchors. For example, https://www.youtube.com/watch?v=Rtk0I5PVOIc has both list anchors and OCR anchors.
    """

    video_actions: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoActions],
        FieldMetadata(alias="videoActions"),
        pydantic.Field(alias="videoActions"),
    ] = None
    video_anchors: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchVideoAnchors]],
        FieldMetadata(alias="videoAnchors"),
        pydantic.Field(alias="videoAnchors"),
    ] = None
    video_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoInfo],
        FieldMetadata(alias="videoInfo"),
        pydantic.Field(alias="videoInfo"),
    ] = None
    video_score_info: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVideoScoreInfo],
        FieldMetadata(alias="videoScoreInfo"),
        pydantic.Field(alias="videoScoreInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchVideoAnchorSets)
