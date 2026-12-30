

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_categories import EventCategories
from .event_event_type import EventEventType
from .in_page_event_config import InPageEventConfig


class Event(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this Event is archived
    """

    category: typing.Optional[EventCategories] = None
    config: typing.Optional[InPageEventConfig] = None
    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation date for this Event
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description for this Event
    """

    event_type: typing.Optional[EventEventType] = pydantic.Field(default=None)
    """
    The type of this Event
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier of the Event
    """

    is_classic: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not this Event is a classic Event. If true, this Event is read-only
    """

    is_editable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this Event may be edited
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique string identifier for this Event within the Project
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time the Event was modified
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human readable name for this Event
    """

    page_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Page ID associated with this Event
    """

    project_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of this Event's parent Project
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
