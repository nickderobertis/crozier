

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.resource_links import ResourceLinks
from .get_api_v1search_response_data_item_type import GetApiV1SearchResponseDataItemType


class GetApiV1SearchResponseDataItem(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Movie ID
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Movie title
    """

    release_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    Movie release date
    """

    box_office: typing.Optional[int] = pydantic.Field(default=None)
    """
    Movie box office as a decimal
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Movie duration in minutes
    """

    overview: typing.Optional[str] = pydantic.Field(default=None)
    """
    Movie description
    """

    cover_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Movie url image
    """

    trailer_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    YouTube movie trailer URL
    """

    directed_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of who directed the movie
    """

    phase: typing.Optional[int] = pydantic.Field(default=None)
    """
    Phase to which the movie belongs
    """

    saga: typing.Optional[str] = pydantic.Field(default=None)
    """
    Saga to which the movie belongs
    """

    chronology: typing.Optional[int] = pydantic.Field(default=None)
    """
    Position of the movie in chronological order
    """

    post_credit_scenes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of post-credit scenes in the movie
    """

    imdb_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    IMDB ID
    """

    studio: typing.Optional[str] = pydantic.Field(default=None)
    """
    Production studio (e.g., Marvel Studios, FOX, Sony)
    """

    continuity: typing.Optional[str] = pydantic.Field(default=None)
    """
    Story/branding group (e.g., MCU, FOX X-Men Universe)
    """

    multiverse_designation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Multiverse Earth designation (e.g., Earth-616, Earth-838)
    """

    is_mcu: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the movie is part of the official MCU
    """

    type: typing.Optional[GetApiV1SearchResponseDataItemType] = pydantic.Field(default=None)
    """
    Content type discriminator
    """

    timeline_chronology_order: typing.Optional[int] = pydantic.Field(default=None)
    """
    Chronological order within the universe
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of the last update to the movie record
    """

    links: typing_extensions.Annotated[
        typing.Optional[ResourceLinks], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    last_aired_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    TV Show last episode date
    """

    season: typing.Optional[int] = pydantic.Field(default=None)
    """
    TV Show's season number
    """

    number_episodes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of episodes of the tv show
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character's real name
    """

    alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character's superhero/villain alias
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character description
    """

    image_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character image URL
    """

    played_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    Actor name(s); recast characters list all, comma-separated
    """

    variant_of: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the character this is a variant of
    """

    first_appearance_movie_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the movie where the character first appears
    """

    first_appearance_tvshow_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    ID of the TV show where the character first appears
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the character was created in the database
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
