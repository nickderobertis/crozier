

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .image_moosedog_crawl_state import ImageMoosedogCrawlState
from .image_repository_content_based_video_metadata import ImageRepositoryContentBasedVideoMetadata
from .image_repository_video_properties_vertical_indexing_info_video import (
    ImageRepositoryVideoPropertiesVerticalIndexingInfoVideo,
)
from .video_crawl_video_inline_playback_metadata import VideoCrawlVideoInlinePlaybackMetadata


class ImageRepositoryVideoProperties(UniversalBaseModel):
    audio_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="audioOnly"),
        pydantic.Field(
            alias="audioOnly",
            description="Both audio- and audio-video-files are treated as videos during indexing (whether they share a container format, like .mp4, or not, like .mp3). This bool indicates that there's no video track, just an audio track.",
        ),
    ] = None
    """
    Both audio- and audio-video-files are treated as videos during indexing (whether they share a container format, like .mp4, or not, like .mp3). This bool indicates that there's no video track, just an audio track.
    """

    content_based_metadata: typing_extensions.Annotated[
        typing.Optional[ImageRepositoryContentBasedVideoMetadata],
        FieldMetadata(alias="contentBasedMetadata"),
        pydantic.Field(alias="contentBasedMetadata", description="Information derived from fetched video bytes."),
    ] = None
    """
    Information derived from fetched video bytes.
    """

    crawl_state: typing_extensions.Annotated[
        typing.Optional[ImageMoosedogCrawlState],
        FieldMetadata(alias="crawlState"),
        pydantic.Field(alias="crawlState", description="The raw crawl state."),
    ] = None
    """
    The raw crawl state.
    """

    first_crawl_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstCrawlTimestampSec"),
        pydantic.Field(
            alias="firstCrawlTimestampSec",
            description="Timestamp of the first time that the video was successfully crawled.",
        ),
    ] = None
    """
    Timestamp of the first time that the video was successfully crawled.
    """

    first_processing_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstProcessingTimestampSec"),
        pydantic.Field(
            alias="firstProcessingTimestampSec",
            description="Timestamp when this video's videoProperties is populated for the first time, measured in seconds since epoch.",
        ),
    ] = None
    """
    Timestamp when this video's videoProperties is populated for the first time, measured in seconds since epoch.
    """

    indexed_verticals: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryVideoPropertiesVerticalIndexingInfoVideo]],
        FieldMetadata(alias="indexedVerticals"),
        pydantic.Field(
            alias="indexedVerticals",
            description="Proto to store vertical indexing information for the document. The video can be indexed to multiple verticals, including video search. It can also be indexed only in verticals, not in video search.",
        ),
    ] = None
    """
    Proto to store vertical indexing information for the document. The video can be indexed to multiple verticals, including video search. It can also be indexed only in verticals, not in video search.
    """

    inline_playback: typing_extensions.Annotated[
        typing.Optional[VideoCrawlVideoInlinePlaybackMetadata],
        FieldMetadata(alias="inlinePlayback"),
        pydantic.Field(
            alias="inlinePlayback",
            description="DEPRECATED: please use content_based_metadata.inline_playback. Metadata related to Inline playback on the Interest Feed",
        ),
    ] = None
    """
    DEPRECATED: please use content_based_metadata.inline_playback. Metadata related to Inline playback on the Interest Feed
    """

    last_crawl_request_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastCrawlRequestTimestampSec"),
        pydantic.Field(
            alias="lastCrawlRequestTimestampSec",
            description="Timestamp when this video's last crawling is requested, measured in seconds since epoch.",
        ),
    ] = None
    """
    Timestamp when this video's last crawling is requested, measured in seconds since epoch.
    """

    last_processing_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastProcessingTimestampSec"),
        pydantic.Field(
            alias="lastProcessingTimestampSec",
            description="Last timestamp when this video's videoProperties is populated, measured in seconds since epoch.",
        ),
    ] = None
    """
    Last timestamp when this video's videoProperties is populated, measured in seconds since epoch.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    This is the video url taken from the key of the Amarna references table row corresponding to this message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ImageRepositoryVideoProperties)
