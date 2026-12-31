

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProviderIdSet(UniversalBaseModel):
    imdb_id: typing_extensions.Annotated[int, FieldMetadata(alias="imdbId"), pydantic.Field(alias="imdbId")]
    mal_id: typing_extensions.Annotated[int, FieldMetadata(alias="malId"), pydantic.Field(alias="malId")]
    tmdb_id: typing_extensions.Annotated[int, FieldMetadata(alias="tmdbId"), pydantic.Field(alias="tmdbId")]
    tvdb_id: typing_extensions.Annotated[int, FieldMetadata(alias="tvdbId"), pydantic.Field(alias="tvdbId")]
    tvmaze_id: typing_extensions.Annotated[int, FieldMetadata(alias="tvmazeId"), pydantic.Field(alias="tvmazeId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
