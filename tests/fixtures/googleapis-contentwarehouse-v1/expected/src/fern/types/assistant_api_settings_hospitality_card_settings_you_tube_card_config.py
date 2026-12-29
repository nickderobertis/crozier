

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsHospitalityCardSettingsYouTubeCardConfig(UniversalBaseModel):
    """
    Configuration for YouTube video card (Stargazer tile).
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageUrl"),
        pydantic.Field(
            alias="imageUrl",
            description="URL of image to go on card. The URL must be a public link accessible from ZeroState.",
        ),
    ] = None
    """
    URL of image to go on card. The URL must be a public link accessible from ZeroState.
    """

    playlist_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="playlistId"),
        pydantic.Field(
            alias="playlistId",
            description="ID of YouTube playlist to play on card tap. A playlist is used instead of a single video id to avoid autoplaying related videos. The playlist and the videos it contains must be public or unlisted to be accessible from ZeroState.",
        ),
    ] = None
    """
    ID of YouTube playlist to play on card tap. A playlist is used instead of a single video id to avoid autoplaying related videos. The playlist and the videos it contains must be public or unlisted to be accessible from ZeroState.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text on card (i.e., video title).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
