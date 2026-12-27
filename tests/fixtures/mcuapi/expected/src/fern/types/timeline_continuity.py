

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .timeline_entry import TimelineEntry


class TimelineContinuity(UniversalBaseModel):
    continuity: typing.Optional[str] = pydantic.Field(default=None)
    """
    Story/branding group (e.g., MCU, FOX X-Men Universe)
    """

    multiverse_designation: typing.Optional[str] = pydantic.Field(default=None)
    """
    Multiverse Earth designation (e.g., Earth-616, Earth-838)
    """

    entries: typing.Optional[typing.List[TimelineEntry]] = pydantic.Field(default=None)
    """
    Chronologically ordered list of movies and TV shows
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
