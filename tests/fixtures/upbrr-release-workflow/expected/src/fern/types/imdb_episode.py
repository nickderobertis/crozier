

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .imdb_release_date import ImdbReleaseDate


class ImdbEpisode(UniversalBaseModel):
    episode_text: typing_extensions.Annotated[
        str, FieldMetadata(alias="EpisodeText"), pydantic.Field(alias="EpisodeText")
    ]
    id: typing_extensions.Annotated[str, FieldMetadata(alias="ID"), pydantic.Field(alias="ID")]
    release_date: typing_extensions.Annotated[
        ImdbReleaseDate, FieldMetadata(alias="ReleaseDate"), pydantic.Field(alias="ReleaseDate")
    ]
    release_year: typing_extensions.Annotated[
        int, FieldMetadata(alias="ReleaseYear"), pydantic.Field(alias="ReleaseYear")
    ]
    season: typing_extensions.Annotated[int, FieldMetadata(alias="Season"), pydantic.Field(alias="Season")]
    title: typing_extensions.Annotated[str, FieldMetadata(alias="Title"), pydantic.Field(alias="Title")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
