

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .person import Person
from .title_card import TitleCard
from .title_details_genres_item import TitleDetailsGenresItem
from .title_details_keywords_item import TitleDetailsKeywordsItem
from .title_details_videos_item import TitleDetailsVideosItem


class TitleDetails(TitleCard):
    runtime: typing.Optional[int] = None
    status: typing.Optional[str] = None
    tagline: typing.Optional[str] = None
    genres: typing.List[TitleDetailsGenresItem]
    keywords: typing.List[TitleDetailsKeywordsItem]
    cast: typing.List[Person]
    crew: typing.List[Person]
    collection_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="collectionId"), pydantic.Field(alias="collectionId")
    ] = None
    number_of_seasons: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numberOfSeasons"), pydantic.Field(alias="numberOfSeasons")
    ] = None
    number_of_episodes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numberOfEpisodes"), pydantic.Field(alias="numberOfEpisodes")
    ] = None
    external_ids: typing_extensions.Annotated[
        typing.Dict[str, typing.Any], FieldMetadata(alias="externalIds"), pydantic.Field(alias="externalIds")
    ]
    videos: typing.List[TitleDetailsVideosItem]
    logo_path: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="logoPath"), pydantic.Field(alias="logoPath")
    ] = None
    certification: typing.Optional[str] = None
    recommendations: typing.List[TitleCard]
    similar: typing.List[TitleCard]
    watch_providers: typing_extensions.Annotated[
        typing.Dict[str, typing.Any],
        FieldMetadata(alias="watchProviders"),
        pydantic.Field(alias="watchProviders", description="Raw TMDB watch/providers.results keyed by region."),
    ]
    """
    Raw TMDB watch/providers.results keyed by region.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
