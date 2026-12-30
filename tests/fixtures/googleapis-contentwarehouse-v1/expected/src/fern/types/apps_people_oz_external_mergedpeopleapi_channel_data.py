

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiChannelData(UniversalBaseModel):
    channel_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="channelId"),
        pydantic.Field(alias="channelId", description="Unique ID that corresponds to a Youtube channel."),
    ] = None
    """
    Unique ID that corresponds to a Youtube channel.
    """

    comment_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="commentCount"),
        pydantic.Field(alias="commentCount", description="Number of comments for a given Youtube channel."),
    ] = None
    """
    Number of comments for a given Youtube channel.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the channel.
    """

    playlist_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="playlistCount"), pydantic.Field(alias="playlistCount")
    ] = None
    profile_picture_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profilePictureUrl"),
        pydantic.Field(
            alias="profilePictureUrl",
            description="A FIFE URL pointing to the channel's profile image (go/avatar-fife-urls) with default fife url options. Also refer to go/people-api-concepts:photos for People API's FIFE best practices. The image could be up to a couple of days stale, though it is much fresher in practice. If a fresh image is required, contact the YouTubeAccountProfileService. The URL itself expires ~30 days after generation.",
        ),
    ] = None
    """
    A FIFE URL pointing to the channel's profile image (go/avatar-fife-urls) with default fife url options. Also refer to go/people-api-concepts:photos for People API's FIFE best practices. The image could be up to a couple of days stale, though it is much fresher in practice. If a fresh image is required, contact the YouTubeAccountProfileService. The URL itself expires ~30 days after generation.
    """

    profile_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="profileUrl"),
        pydantic.Field(alias="profileUrl", description="URL of user's Youtube channel profile."),
    ] = None
    """
    URL of user's Youtube channel profile.
    """

    subscriber_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="subscriberCount"),
        pydantic.Field(alias="subscriberCount", description="Number of subscribers for a given Youtube channel."),
    ] = None
    """
    Number of subscribers for a given Youtube channel.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the YouTube channel
    """

    uses_youtube_names: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesYoutubeNames"),
        pydantic.Field(
            alias="usesYoutubeNames",
            description="Whether or not the channel's profile has a title/avatar that is canonical in YouTube. Used to determine if the product profile card should be part of the core persona or have their own persona.",
        ),
    ] = None
    """
    Whether or not the channel's profile has a title/avatar that is canonical in YouTube. Used to determine if the product profile card should be part of the core persona or have their own persona.
    """

    video_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="videoCount"),
        pydantic.Field(alias="videoCount", description="Number of videos uploaded in a given Youtube channel."),
    ] = None
    """
    Number of videos uploaded in a given Youtube channel.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
