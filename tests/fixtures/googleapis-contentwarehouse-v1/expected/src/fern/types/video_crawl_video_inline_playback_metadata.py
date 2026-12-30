

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoCrawlVideoInlinePlaybackMetadata(UniversalBaseModel):
    """
    This message is used to store information about Inline Playback in the VideoWebAttachment portion of the websearch index. LINT.IfChange
    """

    expiration_timestamp_sec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expirationTimestampSec"),
        pydantic.Field(
            alias="expirationTimestampSec",
            description="Timestamp (measured in seconds since epoch) when a video may not be used for inline playback in the interest feed.",
        ),
    ] = None
    """
    Timestamp (measured in seconds since epoch) when a video may not be used for inline playback in the interest feed.
    """

    google_analytics_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleAnalyticsId"),
        pydantic.Field(
            alias="googleAnalyticsId",
            description="Publisher's Google Analytics Id to which we can report view metrics.",
        ),
    ] = None
    """
    Publisher's Google Analytics Id to which we can report view metrics.
    """

    playback_country_blacklist: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="playbackCountryBlacklist"),
        pydantic.Field(
            alias="playbackCountryBlacklist",
            description="All two-letter codes for countries where this video may NOT be played.",
        ),
    ] = None
    """
    All two-letter codes for countries where this video may NOT be played.
    """

    playback_country_whitelist: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="playbackCountryWhitelist"),
        pydantic.Field(
            alias="playbackCountryWhitelist",
            description="All two-letter codes for countries where this video may be played. If empty, then all countries not on the blacklist are allowed for playback.",
        ),
    ] = None
    """
    All two-letter codes for countries where this video may be played. If empty, then all countries not on the blacklist are allowed for playback.
    """

    transcode_itags: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="transcodeItags"),
        pydantic.Field(alias="transcodeItags", description="Set of transcodes which are available for the video."),
    ] = None
    """
    Set of transcodes which are available for the video.
    """

    vast_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="vastTag"),
        pydantic.Field(
            alias="vastTag",
            description="VAST tag for ads to be played along with this video. Currently, we only support VAST tags from Doubleclick and FreeWheel.",
        ),
    ] = None
    """
    VAST tag for ads to be played along with this video. Currently, we only support VAST tags from Doubleclick and FreeWheel.
    """

    video_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoId"),
        pydantic.Field(
            alias="videoId",
            description="Identifier video is known by in the video infrastructure. The format given here is the YoutubeId format (base-64) used in Venom; for Viper/Bandaid/ StreamingURLService, convert to ContentIdHex.",
        ),
    ] = None
    """
    Identifier video is known by in the video infrastructure. The format given here is the YoutubeId format (base-64) used in Venom; for Viper/Bandaid/ StreamingURLService, convert to ContentIdHex.
    """

    video_url_on_external_cdn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoUrlOnExternalCdn"),
        pydantic.Field(
            alias="videoUrlOnExternalCdn",
            description="Set if the video is hosted on an external CDN, in which case it is not to be transcoded and hosted at Google for the Interest Feed.",
        ),
    ] = None
    """
    Set if the video is hosted on an external CDN, in which case it is not to be transcoded and hosted at Google for the Interest Feed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
