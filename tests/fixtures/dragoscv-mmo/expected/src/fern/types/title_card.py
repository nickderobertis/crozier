

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_kind import MediaKind


class TitleCard(UniversalBaseModel):
    kind: MediaKind
    tmdb_id: typing_extensions.Annotated[int, FieldMetadata(alias="tmdbId"), pydantic.Field(alias="tmdbId")]
    title: str
    original_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalTitle"), pydantic.Field(alias="originalTitle")
    ] = None
    overview: typing.Optional[str] = None
    poster_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="posterPath"), pydantic.Field(alias="posterPath")
    ] = None
    backdrop_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="backdropPath"), pydantic.Field(alias="backdropPath")
    ] = None
    release_date: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseDate"), pydantic.Field(alias="releaseDate")
    ] = None
    vote_average: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="voteAverage"), pydantic.Field(alias="voteAverage")
    ] = None
    vote_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="voteCount"), pydantic.Field(alias="voteCount")
    ] = None
    popularity: typing.Optional[float] = None
    genre_ids: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="genreIds"), pydantic.Field(alias="genreIds")
    ]
    in_library: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inLibrary"),
        pydantic.Field(alias="inLibrary", description="Present in this server's library_index."),
    ] = None
    """
    Present in this server's library_index.
    """

    progress: typing.Optional[float] = pydantic.Field(default=None)
    """
    Watched fraction (continue rows).
    """

    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
