

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaYouTubePlaylistInfo(UniversalBaseModel):
    num_vids_playable_in_woodstock: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="numVidsPlayableInWoodstock"),
        pydantic.Field(
            alias="numVidsPlayableInWoodstock",
            description="Count of videos in the YouTube playlist that are playable in WoodStock. For performance reasons the maximum value this field can reach is capped, see: kMaxVideosPerPlaylistForSearchMetadata.",
        ),
    ] = None
    """
    Count of videos in the YouTube playlist that are playable in WoodStock. For performance reasons the maximum value this field can reach is capped, see: kMaxVideosPerPlaylistForSearchMetadata.
    """

    video_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="videoCount"),
        pydantic.Field(alias="videoCount", description="Total number of videos present in the retrieved playlist."),
    ] = None
    """
    Total number of videos present in the retrieved playlist.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
