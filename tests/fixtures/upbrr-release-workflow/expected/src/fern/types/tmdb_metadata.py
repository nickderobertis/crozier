

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tmdb_company import TmdbCompany
from .tmdb_country import TmdbCountry
from .tmdb_localized_data import TmdbLocalizedData
from .tmdb_network import TmdbNetwork


class TmdbMetadata(UniversalBaseModel):
    anime: typing_extensions.Annotated[bool, FieldMetadata(alias="Anime"), pydantic.Field(alias="Anime")]
    backdrop: typing_extensions.Annotated[str, FieldMetadata(alias="Backdrop"), pydantic.Field(alias="Backdrop")]
    cast: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Cast"), pydantic.Field(alias="Cast")]
    category: typing_extensions.Annotated[str, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")]
    certification: typing_extensions.Annotated[
        str, FieldMetadata(alias="Certification"), pydantic.Field(alias="Certification")
    ]
    creators: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Creators"), pydantic.Field(alias="Creators")
    ]
    demographic: typing_extensions.Annotated[
        str, FieldMetadata(alias="Demographic"), pydantic.Field(alias="Demographic")
    ]
    directors: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Directors"), pydantic.Field(alias="Directors")
    ]
    first_air_date: typing_extensions.Annotated[
        str, FieldMetadata(alias="FirstAirDate"), pydantic.Field(alias="FirstAirDate")
    ]
    genre_i_ds: typing_extensions.Annotated[str, FieldMetadata(alias="GenreIDs"), pydantic.Field(alias="GenreIDs")]
    genres: typing_extensions.Annotated[str, FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    imdbid: typing_extensions.Annotated[int, FieldMetadata(alias="IMDBID"), pydantic.Field(alias="IMDBID")]
    im_db_mismatch: typing_extensions.Annotated[
        bool, FieldMetadata(alias="IMDbMismatch"), pydantic.Field(alias="IMDbMismatch")
    ]
    keywords: typing_extensions.Annotated[str, FieldMetadata(alias="Keywords"), pydantic.Field(alias="Keywords")]
    last_air_date: typing_extensions.Annotated[
        str, FieldMetadata(alias="LastAirDate"), pydantic.Field(alias="LastAirDate")
    ]
    localized: typing_extensions.Annotated[
        typing.Dict[str, TmdbLocalizedData], FieldMetadata(alias="Localized"), pydantic.Field(alias="Localized")
    ]
    localized_titles: typing_extensions.Annotated[
        typing.Dict[str, str], FieldMetadata(alias="LocalizedTitles"), pydantic.Field(alias="LocalizedTitles")
    ]
    logo: typing_extensions.Annotated[str, FieldMetadata(alias="Logo"), pydantic.Field(alias="Logo")]
    malid: typing_extensions.Annotated[int, FieldMetadata(alias="MALID"), pydantic.Field(alias="MALID")]
    mismatched_im_db_id: typing_extensions.Annotated[
        int, FieldMetadata(alias="MismatchedIMDbID"), pydantic.Field(alias="MismatchedIMDbID")
    ]
    networks: typing_extensions.Annotated[
        typing.List[TmdbNetwork], FieldMetadata(alias="Networks"), pydantic.Field(alias="Networks")
    ]
    origin_country: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="OriginCountry"), pydantic.Field(alias="OriginCountry")
    ]
    original_language: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalLanguage"), pydantic.Field(alias="OriginalLanguage")
    ]
    original_title: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalTitle"), pydantic.Field(alias="OriginalTitle")
    ]
    overview: typing_extensions.Annotated[str, FieldMetadata(alias="Overview"), pydantic.Field(alias="Overview")]
    poster: typing_extensions.Annotated[str, FieldMetadata(alias="Poster"), pydantic.Field(alias="Poster")]
    production_companies: typing_extensions.Annotated[
        typing.List[TmdbCompany],
        FieldMetadata(alias="ProductionCompanies"),
        pydantic.Field(alias="ProductionCompanies"),
    ]
    production_countries: typing_extensions.Annotated[
        typing.List[TmdbCountry],
        FieldMetadata(alias="ProductionCountries"),
        pydantic.Field(alias="ProductionCountries"),
    ]
    release_date: typing_extensions.Annotated[
        str, FieldMetadata(alias="ReleaseDate"), pydantic.Field(alias="ReleaseDate")
    ]
    retrieved_aka: typing_extensions.Annotated[
        str, FieldMetadata(alias="RetrievedAKA"), pydantic.Field(alias="RetrievedAKA")
    ]
    runtime: typing_extensions.Annotated[int, FieldMetadata(alias="Runtime"), pydantic.Field(alias="Runtime")]
    tmdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TMDBID"), pydantic.Field(alias="TMDBID")]
    tmdb_logo: typing_extensions.Annotated[str, FieldMetadata(alias="TMDBLogo"), pydantic.Field(alias="TMDBLogo")]
    tmdb_poster_path: typing_extensions.Annotated[
        str, FieldMetadata(alias="TMDBPosterPath"), pydantic.Field(alias="TMDBPosterPath")
    ]
    tmdb_type: typing_extensions.Annotated[str, FieldMetadata(alias="TMDBType"), pydantic.Field(alias="TMDBType")]
    tvdbid: typing_extensions.Annotated[int, FieldMetadata(alias="TVDBID"), pydantic.Field(alias="TVDBID")]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]
    you_tube: typing_extensions.Annotated[str, FieldMetadata(alias="YouTube"), pydantic.Field(alias="YouTube")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
