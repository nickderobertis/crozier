

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .youtube_comments_clustering_mini_stanza import YoutubeCommentsClusteringMiniStanza


class VideoContentSearchCommentAnchorSetFeaturesComment(UniversalBaseModel):
    """
    A structure that represents a comment. Fields 1 through 6 are designed to store responses from the 3P YouTube Data API (see https://developers.google.com/youtube/v3/docs/comments). Field 7 is used to store the Google-internal representation of the comment; if it is populated, then all other fields may be empty. Next ID: 8
    """

    comment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="commentId"),
        pydantic.Field(alias="commentId", description="The ID that YouTube uses to uniquely identify the comment."),
    ] = None
    """
    The ID that YouTube uses to uniquely identify the comment.
    """

    like_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="likeCount"),
        pydantic.Field(
            alias="likeCount", description="The total number of likes (positive ratings) the comment has received."
        ),
    ] = None
    """
    The total number of likes (positive ratings) the comment has received.
    """

    mini_stanza: typing_extensions.Annotated[
        typing.Optional[YoutubeCommentsClusteringMiniStanza],
        FieldMetadata(alias="miniStanza"),
        pydantic.Field(
            alias="miniStanza",
            description="The MiniStanza object that represents the comment. If populated, all other fields in this message may be empty.",
        ),
    ] = None
    """
    The MiniStanza object that represents the comment. If populated, all other fields in this message may be empty.
    """

    published_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publishedAt"),
        pydantic.Field(
            alias="publishedAt",
            description="The date and time when the comment was orignally published, specified in ISO 8601 format.",
        ),
    ] = None
    """
    The date and time when the comment was orignally published, specified in ISO 8601 format.
    """

    text_display: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textDisplay"),
        pydantic.Field(alias="textDisplay", description="The comment's text, in HTML."),
    ] = None
    """
    The comment's text, in HTML.
    """

    text_original: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textOriginal"),
        pydantic.Field(alias="textOriginal", description="The original, raw text of the comment."),
    ] = None
    """
    The original, raw text of the comment.
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="The date and time when the comment was last updated, specified in ISO 8601 format.",
        ),
    ] = None
    """
    The date and time when the comment was last updated, specified in ISO 8601 format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(VideoContentSearchCommentAnchorSetFeaturesComment)
