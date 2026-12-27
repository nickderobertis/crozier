

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks
from .title_item_type import TitleItemType


class TitleItem(UniversalBaseModel):
    """
    The default projection returned by /titles. `?columns=` can additionally select any of trailer_url, directed_by, chronology, post_credit_scenes, imdb_id, studio, timeline_chronology_order, updated_at.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Movie or TV show ID
    """

    type: typing.Optional[TitleItemType] = pydantic.Field(default=None)
    """
    Content type
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Movie or TV show title
    """

    release_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Release date. Null for announced titles with no date yet (e.g. Blade) — unlike /upcoming, these are included and sorted last under the default order
    """

    overview: typing.Optional[str] = pydantic.Field(default=None)
    """
    Synopsis
    """

    cover_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Cover image URL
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
    Whether the title is part of the official MCU
    """

    phase: typing.Optional[int] = pydantic.Field(default=None)
    """
    Phase to which the title belongs
    """

    saga: typing.Optional[str] = pydantic.Field(default=None)
    """
    Saga to which the title belongs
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
