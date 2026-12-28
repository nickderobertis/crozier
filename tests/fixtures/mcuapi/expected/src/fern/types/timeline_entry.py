

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .resource_links import ResourceLinks


class TimelineEntry(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Movie or TV show ID
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Movie or TV show title
    """

    chronology_order: typing.Optional[int] = pydantic.Field(default=None)
    """
    Chronological order within the universe
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content type (movie or tvshow)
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
