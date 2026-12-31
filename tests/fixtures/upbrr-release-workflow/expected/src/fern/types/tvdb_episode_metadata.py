

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TvdbEpisodeMetadata(UniversalBaseModel):
    episode_aired: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeAired"), pydantic.Field(alias="EpisodeAired")
    ]
    episode_image: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeImage"), pydantic.Field(alias="EpisodeImage")
    ]
    episode_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeName"), pydantic.Field(alias="EpisodeName")
    ]
    episode_name_english: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeNameEnglish"), pydantic.Field(alias="EpisodeNameEnglish")
    ]
    episode_number: typing_extensions.Annotated[
        int, FieldMetadata(alias="EpisodeNumber"), pydantic.Field(alias="EpisodeNumber")
    ]
    episode_overview: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeOverview"), pydantic.Field(alias="EpisodeOverview")
    ]
    episode_overview_english: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeOverviewEnglish"), pydantic.Field(alias="EpisodeOverviewEnglish")
    ]
    id: typing_extensions.Annotated[int, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    season_number: typing_extensions.Annotated[
        int, FieldMetadata(alias="SeasonNumber"), pydantic.Field(alias="SeasonNumber")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
