

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ani_list_airing_episode import AniListAiringEpisode
from .ani_list_external_link import AniListExternalLink
from .ani_list_studio import AniListStudio
from .ani_list_tag import AniListTag
from .ani_list_trailer import AniListTrailer


class AniListMetadata(UniversalBaseModel):
    ani_list_id: typing_extensions.Annotated[int, FieldMetadata(alias="AniListID"), pydantic.Field(alias="AniListID")]
    average_score: typing_extensions.Annotated[
        int, FieldMetadata(alias="AverageScore"), pydantic.Field(alias="AverageScore")
    ]
    banner_image: typing_extensions.Annotated[
        str, FieldMetadata(alias="BannerImage"), pydantic.Field(alias="BannerImage")
    ]
    country_of_origin: typing_extensions.Annotated[
        str, FieldMetadata(alias="CountryOfOrigin"), pydantic.Field(alias="CountryOfOrigin")
    ]
    cover_color: typing_extensions.Annotated[str, FieldMetadata(alias="CoverColor"), pydantic.Field(alias="CoverColor")]
    cover_extra_large: typing_extensions.Annotated[
        str, FieldMetadata(alias="CoverExtraLarge"), pydantic.Field(alias="CoverExtraLarge")
    ]
    cover_large: typing_extensions.Annotated[str, FieldMetadata(alias="CoverLarge"), pydantic.Field(alias="CoverLarge")]
    cover_medium: typing_extensions.Annotated[
        str, FieldMetadata(alias="CoverMedium"), pydantic.Field(alias="CoverMedium")
    ]
    description: typing_extensions.Annotated[
        str, FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ]
    duration: typing_extensions.Annotated[int, FieldMetadata(alias="Duration"), pydantic.Field(alias="Duration")]
    end_date: typing_extensions.Annotated[str, FieldMetadata(alias="EndDate"), pydantic.Field(alias="EndDate")]
    episodes: typing_extensions.Annotated[int, FieldMetadata(alias="Episodes"), pydantic.Field(alias="Episodes")]
    external_links: typing_extensions.Annotated[
        typing.List[AniListExternalLink], FieldMetadata(alias="ExternalLinks"), pydantic.Field(alias="ExternalLinks")
    ]
    favourites: typing_extensions.Annotated[int, FieldMetadata(alias="Favourites"), pydantic.Field(alias="Favourites")]
    format: typing_extensions.Annotated[str, FieldMetadata(alias="Format"), pydantic.Field(alias="Format")]
    genres: typing_extensions.Annotated[typing.List[str], FieldMetadata(alias="Genres"), pydantic.Field(alias="Genres")]
    is_adult: typing_extensions.Annotated[bool, FieldMetadata(alias="IsAdult"), pydantic.Field(alias="IsAdult")]
    malid: typing_extensions.Annotated[int, FieldMetadata(alias="MALID"), pydantic.Field(alias="MALID")]
    mean_score: typing_extensions.Annotated[int, FieldMetadata(alias="MeanScore"), pydantic.Field(alias="MeanScore")]
    next_airing_episode: typing_extensions.Annotated[
        AniListAiringEpisode, FieldMetadata(alias="NextAiringEpisode"), pydantic.Field(alias="NextAiringEpisode")
    ]
    popularity: typing_extensions.Annotated[int, FieldMetadata(alias="Popularity"), pydantic.Field(alias="Popularity")]
    season: typing_extensions.Annotated[str, FieldMetadata(alias="Season"), pydantic.Field(alias="Season")]
    season_year: typing_extensions.Annotated[int, FieldMetadata(alias="SeasonYear"), pydantic.Field(alias="SeasonYear")]
    site_url: typing_extensions.Annotated[str, FieldMetadata(alias="SiteURL"), pydantic.Field(alias="SiteURL")]
    source: typing_extensions.Annotated[str, FieldMetadata(alias="Source"), pydantic.Field(alias="Source")]
    start_date: typing_extensions.Annotated[str, FieldMetadata(alias="StartDate"), pydantic.Field(alias="StartDate")]
    status: typing_extensions.Annotated[str, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")]
    studios: typing_extensions.Annotated[
        typing.List[AniListStudio], FieldMetadata(alias="Studios"), pydantic.Field(alias="Studios")
    ]
    synonyms: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Synonyms"), pydantic.Field(alias="Synonyms")
    ]
    tags: typing_extensions.Annotated[
        typing.List[AniListTag], FieldMetadata(alias="Tags"), pydantic.Field(alias="Tags")
    ]
    title_english: typing_extensions.Annotated[
        str, FieldMetadata(alias="TitleEnglish"), pydantic.Field(alias="TitleEnglish")
    ]
    title_native: typing_extensions.Annotated[
        str, FieldMetadata(alias="TitleNative"), pydantic.Field(alias="TitleNative")
    ]
    title_romaji: typing_extensions.Annotated[
        str, FieldMetadata(alias="TitleRomaji"), pydantic.Field(alias="TitleRomaji")
    ]
    title_user_preferred: typing_extensions.Annotated[
        str, FieldMetadata(alias="TitleUserPreferred"), pydantic.Field(alias="TitleUserPreferred")
    ]
    trailer: typing_extensions.Annotated[
        AniListTrailer, FieldMetadata(alias="Trailer"), pydantic.Field(alias="Trailer")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
