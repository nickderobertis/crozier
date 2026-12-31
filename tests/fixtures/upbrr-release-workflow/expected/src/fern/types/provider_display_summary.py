

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProviderDisplaySummary(UniversalBaseModel):
    backdrop_url: typing_extensions.Annotated[
        str, FieldMetadata(alias="BackdropURL"), pydantic.Field(alias="BackdropURL")
    ]
    category: typing_extensions.Annotated[str, FieldMetadata(alias="Category"), pydantic.Field(alias="Category")]
    country: typing_extensions.Annotated[str, FieldMetadata(alias="Country"), pydantic.Field(alias="Country")]
    date: typing_extensions.Annotated[str, FieldMetadata(alias="Date"), pydantic.Field(alias="Date")]
    end_date: typing_extensions.Annotated[str, FieldMetadata(alias="EndDate"), pydantic.Field(alias="EndDate")]
    genres: typing_extensions.Annotated[str, FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    keywords: typing_extensions.Annotated[str, FieldMetadata(alias="Keywords"), pydantic.Field(alias="Keywords")]
    media_type: typing_extensions.Annotated[str, FieldMetadata(alias="MediaType"), pydantic.Field(alias="MediaType")]
    original_language: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalLanguage"), pydantic.Field(alias="OriginalLanguage")
    ]
    original_title: typing_extensions.Annotated[
        str, FieldMetadata(alias="OriginalTitle"), pydantic.Field(alias="OriginalTitle")
    ]
    overview: typing_extensions.Annotated[str, FieldMetadata(alias="Overview"), pydantic.Field(alias="Overview")]
    poster_url: typing_extensions.Annotated[str, FieldMetadata(alias="PosterURL"), pydantic.Field(alias="PosterURL")]
    rating: typing_extensions.Annotated[float, FieldMetadata(alias="Rating"), pydantic.Field(alias="Rating")]
    rating_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="RatingCount"), pydantic.Field(alias="RatingCount")
    ]
    runtime_minutes: typing_extensions.Annotated[
        int, FieldMetadata(alias="RuntimeMinutes"), pydantic.Field(alias="RuntimeMinutes")
    ]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    trailer_url: typing_extensions.Annotated[str, FieldMetadata(alias="TrailerURL"), pydantic.Field(alias="TrailerURL")]
    year: typing_extensions.Annotated[int, FieldMetadata(alias="Year"), pydantic.Field(alias="Year")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
