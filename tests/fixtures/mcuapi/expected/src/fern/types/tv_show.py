

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks


class TvShow(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    TV Show ID
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    TV Show title
    """

    release_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    TV Show release date
    """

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

    overview: typing.Optional[str] = pydantic.Field(default=None)
    """
    TV Show description
    """

    cover_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    TV Show url image
    """

    trailer_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    TV Show url trailer
    """

    directed_by: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of who directed the tv show
    """

    phase: typing.Optional[int] = pydantic.Field(default=None)
    """
    Phase to which the tv show belongs
    """

    saga: typing.Optional[str] = pydantic.Field(default=None)
    """
    Saga to which the tv show belongs
    """

    chronology: typing.Optional[int] = pydantic.Field(default=None)
    """
    Position of the tv show in chronological order
    """

    post_credit_scenes: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of post-credit scenes in the tv show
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
    Whether the TV show is part of the official MCU
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content type
    """

    timeline_chronology_order: typing.Optional[int] = pydantic.Field(default=None)
    """
    Chronological order within the universe
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of the last update to the tv show record
    """

    links: typing_extensions.Annotated[
        typing.Optional[ResourceLinks], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
