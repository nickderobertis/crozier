

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks


class Stats(UniversalBaseModel):
    movies: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of movies
    """

    tvshows: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of TV shows
    """

    characters: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of characters
    """

    people: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of people
    """

    titles: typing.Optional[int] = pydantic.Field(default=None)
    """
    movies + tvshows
    """

    continuities: typing.Optional[int] = pydantic.Field(default=None)
    """
    Distinct non-null continuity values across movies + tvshows only
    """

    designations: typing.Optional[int] = pydantic.Field(default=None)
    """
    Distinct non-null multiverse_designation values across movies + tvshows + characters
    """

    last_updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Max updated_at across movies, tvshows and characters; null when all three tables are empty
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
