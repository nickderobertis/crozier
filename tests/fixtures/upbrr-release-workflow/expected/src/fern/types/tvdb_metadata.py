

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tvdb_episode_metadata import TvdbEpisodeMetadata
from .tvdb_name_disambiguation import TvdbNameDisambiguation


class TvdbMetadata(UniversalBaseModel):
    aliases: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Aliases"), pydantic.Field(alias="Aliases")
    ]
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
    episode_season: typing_extensions.Annotated[
        int, FieldMetadata(alias="EpisodeSeason"), pydantic.Field(alias="EpisodeSeason")
    ]
    episodes: typing_extensions.Annotated[
        typing.List[TvdbEpisodeMetadata], FieldMetadata(alias="Episodes"), pydantic.Field(alias="Episodes")
    ]
    first_aired: typing_extensions.Annotated[str, FieldMetadata(alias="FirstAired"), pydantic.Field(alias="FirstAired")]
    genres: typing_extensions.Annotated[str, FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    has_english: typing_extensions.Annotated[
        bool, FieldMetadata(alias="HasEnglish"), pydantic.Field(alias="HasEnglish")
    ]
    name: typing_extensions.Annotated[str, FieldMetadata(alias="Name"), pydantic.Field(alias="Name")]
    name_disambiguation: typing_extensions.Annotated[
        TvdbNameDisambiguation, FieldMetadata(alias="NameDisambiguation"), pydantic.Field(alias="NameDisambiguation")
    ]
    name_english: typing_extensions.Annotated[
        str, FieldMetadata(alias="NameEnglish"), pydantic.Field(alias="NameEnglish")
    ]
    network: typing_extensions.Annotated[str, FieldMetadata(alias="Network"), pydantic.Field(alias="Network")]
    original_country: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalCountry"), pydantic.Field(alias="OriginalCountry")
    ]
    original_language: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalLanguage"), pydantic.Field(alias="OriginalLanguage")
    ]
    overview: typing_extensions.Annotated[str, FieldMetadata(alias="Overview"), pydantic.Field(alias="Overview")]
    overview_english: typing_extensions.Annotated[
        str, FieldMetadata(alias="OverviewEnglish"), pydantic.Field(alias="OverviewEnglish")
    ]
    poster: typing_extensions.Annotated[str, FieldMetadata(alias="Poster"), pydantic.Field(alias="Poster")]
    status: typing_extensions.Annotated[str, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")]
    tvdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]
    year_confidence: typing_extensions.Annotated[
        str, FieldMetadata(alias="YearConfidence"), pydantic.Field(alias="YearConfidence")
    ]
    year_from_alias: typing_extensions.Annotated[
        bool, FieldMetadata(alias="YearFromAlias"), pydantic.Field(alias="YearFromAlias")
    ]
    year_source: typing_extensions.Annotated[str, FieldMetadata(alias="YearSource"), pydantic.Field(alias="YearSource")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
