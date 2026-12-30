

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_comment_anchor_set_features_comment import VideoContentSearchCommentAnchorSetFeaturesComment


class VideoContentSearchCommentAnchorSetFeatures(UniversalBaseModel):
    """
    A message containing set-level comment anchor features. Next ID: 3
    """

    replies: typing.Optional[typing.List[VideoContentSearchCommentAnchorSetFeaturesComment]] = None
    root_comment: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchCommentAnchorSetFeaturesComment],
        FieldMetadata(alias="rootComment"),
        pydantic.Field(alias="rootComment"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchCommentAnchorSetFeatures)
