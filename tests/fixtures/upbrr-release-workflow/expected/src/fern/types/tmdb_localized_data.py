

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TmdbLocalizedData(UniversalBaseModel):
    content_rating: typing_extensions.Annotated[
        str, FieldMetadata(alias="ContentRating"), pydantic.Field(alias="ContentRating")
    ]
    episode_overview: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeOverview"), pydantic.Field(alias="EpisodeOverview")
    ]
    episode_title: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeTitle"), pydantic.Field(alias="EpisodeTitle")
    ]
    genres: typing_extensions.Annotated[str, FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    overview: typing_extensions.Annotated[str, FieldMetadata(alias="Overview"), pydantic.Field(alias="Overview")]
    poster: typing_extensions.Annotated[str, FieldMetadata(alias="Poster"), pydantic.Field(alias="Poster")]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]
    trailer_url: typing_extensions.Annotated[str, FieldMetadata(alias="TrailerURL"), pydantic.Field(alias="TrailerURL")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
