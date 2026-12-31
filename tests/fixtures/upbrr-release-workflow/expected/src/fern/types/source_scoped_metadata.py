

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ani_list_metadata import AniListMetadata
from .bluray_metadata import BlurayMetadata
from .imdb_metadata import ImdbMetadata
from .prepared_generation import PreparedGeneration
from .provider_availability_evidence import ProviderAvailabilityEvidence
from .t_vmaze_metadata import TVmazeMetadata
from .tmdb_metadata import TmdbMetadata
from .tvdb_metadata import TvdbMetadata


class SourceScopedMetadata(UniversalBaseModel):
    ani_list: typing_extensions.Annotated[
        typing.Optional[AniListMetadata], FieldMetadata(alias="AniList"), pydantic.Field(alias="AniList")
    ] = None
    bluray: typing_extensions.Annotated[
        typing.Optional[BlurayMetadata], FieldMetadata(alias="Bluray"), pydantic.Field(alias="Bluray")
    ] = None
    generation: typing_extensions.Annotated[
        PreparedGeneration, FieldMetadata(alias="Generation"), pydantic.Field(alias="Generation")
    ]
    imdb: typing_extensions.Annotated[
        typing.Optional[ImdbMetadata], FieldMetadata(alias="IMDB"), pydantic.Field(alias="IMDB")
    ] = None
    provider_availability: typing_extensions.Annotated[
        typing.List[ProviderAvailabilityEvidence],
        FieldMetadata(alias="ProviderAvailability"),
        pydantic.Field(alias="ProviderAvailability"),
    ]
    source_path: typing_extensions.Annotated[str, FieldMetadata(alias="SourcePath"), pydantic.Field(alias="SourcePath")]
    tmdb: typing_extensions.Annotated[
        typing.Optional[TmdbMetadata], FieldMetadata(alias="TMDB"), pydantic.Field(alias="TMDB")
    ] = None
    tvdb: typing_extensions.Annotated[
        typing.Optional[TvdbMetadata], FieldMetadata(alias="TVDB"), pydantic.Field(alias="TVDB")
    ] = None
    t_vmaze: typing_extensions.Annotated[
        typing.Optional[TVmazeMetadata], FieldMetadata(alias="TVmaze"), pydantic.Field(alias="TVmaze")
    ] = None
    updated_at: typing_extensions.Annotated[str, FieldMetadata(alias="UpdatedAt"), pydantic.Field(alias="UpdatedAt")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
