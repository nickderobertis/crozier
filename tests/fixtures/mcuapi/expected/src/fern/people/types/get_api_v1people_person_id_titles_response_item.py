

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.resource_links import ResourceLinks
from .get_api_v1people_person_id_titles_response_item_type import GetApiV1PeoplePersonIdTitlesResponseItemType


class GetApiV1PeoplePersonIdTitlesResponseItem(UniversalBaseModel):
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

    type: typing.Optional[GetApiV1PeoplePersonIdTitlesResponseItemType] = pydantic.Field(default=None)
    """
    Content type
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

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Person's role for this title
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
