

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks


class Character(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Character ID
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

    continuity: typing.Optional[str] = pydantic.Field(default=None)
    """
    Story/branding group (e.g., MCU, FOX X-Men Universe)
    """

    multiverse_designation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Multiverse Earth designation (e.g., Earth-616, Earth-838)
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

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the character was last updated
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
