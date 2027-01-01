

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .imdb_edition_detail import ImdbEditionDetail
from .imdb_episode import ImdbEpisode
from .imdb_person import ImdbPerson
from .imdb_season_summary import ImdbSeasonSummary
from .imdbaka import Imdbaka


class ImdbMetadata(UniversalBaseModel):
    aka: typing_extensions.Annotated[str, FieldMetadata(alias="AKA"), pydantic.Field(alias="AKA")]
    akas: typing_extensions.Annotated[typing.List[Imdbaka], FieldMetadata(alias="Akas"), pydantic.Field(alias="Akas")]
    country: typing_extensions.Annotated[str, FieldMetadata(alias="Country"), pydantic.Field(alias="Country")]
    country_list: typing_extensions.Annotated[
        str, FieldMetadata(alias="CountryList"), pydantic.Field(alias="CountryList")
    ]
    cover: typing_extensions.Annotated[str, FieldMetadata(alias="Cover"), pydantic.Field(alias="Cover")]
    creators: typing_extensions.Annotated[
        typing.List[ImdbPerson], FieldMetadata(alias="Creators"), pydantic.Field(alias="Creators")
    ]
    directors: typing_extensions.Annotated[
        typing.List[ImdbPerson], FieldMetadata(alias="Directors"), pydantic.Field(alias="Directors")
    ]
    edition_details: typing_extensions.Annotated[
        typing.Dict[str, ImdbEditionDetail],
        FieldMetadata(alias="EditionDetails"),
        pydantic.Field(alias="EditionDetails"),
    ]
    editions: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Editions"), pydantic.Field(alias="Editions")
    ]
    end_year: typing_extensions.Annotated[int, FieldMetadata(alias="EndYear"), pydantic.Field(alias="EndYear")]
    episodes: typing_extensions.Annotated[
        typing.List[ImdbEpisode], FieldMetadata(alias="Episodes"), pydantic.Field(alias="Episodes")
    ]
    genres: typing_extensions.Annotated[str, FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    im_db_id_text: typing_extensions.Annotated[
        str, FieldMetadata(alias="IMDbIDText"), pydantic.Field(alias="IMDbIDText")
    ]
    im_db_url: typing_extensions.Annotated[str, FieldMetadata(alias="IMDbURL"), pydantic.Field(alias="IMDbURL")]
    original_language: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalLanguage"), pydantic.Field(alias="OriginalLanguage")
    ]
    plot: typing_extensions.Annotated[str, FieldMetadata(alias="Plot"), pydantic.Field(alias="Plot")]
    rating: typing_extensions.Annotated[float, FieldMetadata(alias="Rating"), pydantic.Field(alias="Rating")]
    rating_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="RatingCount"), pydantic.Field(alias="RatingCount")
    ]
    rating_text: typing_extensions.Annotated[str, FieldMetadata(alias="RatingText"), pydantic.Field(alias="RatingText")]
    runtime_minutes: typing_extensions.Annotated[
        int, FieldMetadata(alias="RuntimeMinutes"), pydantic.Field(alias="RuntimeMinutes")
    ]
    runtime_text: typing_extensions.Annotated[
        str, FieldMetadata(alias="RuntimeText"), pydantic.Field(alias="RuntimeText")
    ]
    seasons_summary: typing_extensions.Annotated[
        typing.List[ImdbSeasonSummary], FieldMetadata(alias="SeasonsSummary"), pydantic.Field(alias="SeasonsSummary")
    ]
    sound_mixes: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="SoundMixes"), pydantic.Field(alias="SoundMixes")
    ]
    stars: typing_extensions.Annotated[
        typing.List[ImdbPerson], FieldMetadata(alias="Stars"), pydantic.Field(alias="Stars")
    ]
    tv_year: typing_extensions.Annotated[int, FieldMetadata(alias="TVYear"), pydantic.Field(alias="TVYear")]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    type: typing_extensions.Annotated[str, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")]
    writers: typing_extensions.Annotated[
        typing.List[ImdbPerson], FieldMetadata(alias="Writers"), pydantic.Field(alias="Writers")
    ]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
