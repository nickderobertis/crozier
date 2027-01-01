

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .activity_action import ActivityAction
from .activity_collection import ActivityCollection
from .activity_user import ActivityUser


class Activity(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the object.
    """

    action: typing.Optional[ActivityAction] = pydantic.Field(default=None)
    """
    Action that was performed.
    """

    user: typing.Optional[ActivityUser] = pydantic.Field(default=None)
    """
    The user who performed this action.
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the action happened.
    """

    ip: typing.Optional[str] = pydantic.Field(default=None)
    """
    The IP address of the user at the time the action took place.
    """

    user_agent: typing.Optional[str] = pydantic.Field(default=None)
    """
    User agent string of the browser the user used when the action took place.
    """

    collection: typing.Optional[ActivityCollection] = pydantic.Field(default=None)
    """
    Collection identifier in which the item resides.
    """

    item: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the item the action applied to. This is always a string, even for integer primary keys.
    """

    origin: typing.Optional[str] = pydantic.Field(default=None)
    """
    Origin of the request when the action took place.
    """

    revisions: typing.Optional[typing.List["ActivityRevisionsItem"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .activity_revisions_item import ActivityRevisionsItem
from .revisions import Revisions
from .revisions_activity import RevisionsActivity

update_forward_refs(
    Activity, ActivityRevisionsItem=ActivityRevisionsItem, Revisions=Revisions, RevisionsActivity=RevisionsActivity
)
