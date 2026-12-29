

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_event_event_type import CustomEventEventType
from .event_categories import EventCategories


class CustomEvent(UniversalBaseModel):
    archived: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to archive this Event
    """

    category: typing.Optional[EventCategories] = None
    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation date for this Event
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of this Event
    """

    event_type: typing.Optional[CustomEventEventType] = pydantic.Field(default=None)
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
    Whether or not this Event may be edited
    """

    key: str = pydantic.Field()
    """
    Unique string identifier for this Event within the Project
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human readable name for this Event. If unspecified, defaults to the key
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
