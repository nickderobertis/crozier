

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ani_list_metadata import AniListMetadata
from .imdb_metadata import ImdbMetadata
from .t_vmaze_metadata import TVmazeMetadata
from .tmdb_metadata import TmdbMetadata
from .tvdb_metadata import TvdbMetadata


class ProviderDisplayDetails(UniversalBaseModel):
    ani_list: typing_extensions.Annotated[
        typing.Optional[AniListMetadata], FieldMetadata(alias="AniList"), pydantic.Field(alias="AniList")
    ] = None
    imdb: typing_extensions.Annotated[
        typing.Optional[ImdbMetadata], FieldMetadata(alias="IMDB"), pydantic.Field(alias="IMDB")
    ] = None
    tmdb: typing_extensions.Annotated[
        typing.Optional[TmdbMetadata], FieldMetadata(alias="TMDB"), pydantic.Field(alias="TMDB")
    ] = None
    tvdb: typing_extensions.Annotated[
        typing.Optional[TvdbMetadata], FieldMetadata(alias="TVDB"), pydantic.Field(alias="TVDB")
    ] = None
    t_vmaze: typing_extensions.Annotated[
        typing.Optional[TVmazeMetadata], FieldMetadata(alias="TVmaze"), pydantic.Field(alias="TVmaze")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
