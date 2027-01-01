

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .revisions_collection import RevisionsCollection
from .revisions_version import RevisionsVersion


class Revisions(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the revision.
    """

    activity: typing.Optional["RevisionsActivity"] = pydantic.Field(default=None)
    """
    Unique identifier for the activity record.
    """

    collection: typing.Optional[RevisionsCollection] = pydantic.Field(default=None)
    """
    Collection of the updated item.
    """

    item: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary key of updated item.
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Copy of item state at time of update.
    """

    delta: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Changes between the previous and the current revision.
    """

    parent: typing.Optional[int] = pydantic.Field(default=None)
    """
    If the current item was updated relationally, this is the id of the parent revision record
    """

    version: typing.Optional[RevisionsVersion] = pydantic.Field(default=None)
    """
    Associated version of this revision.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .activity import Activity
from .activity_revisions_item import ActivityRevisionsItem
from .revisions_activity import RevisionsActivity

update_forward_refs(
    Revisions, Activity=Activity, ActivityRevisionsItem=ActivityRevisionsItem, RevisionsActivity=RevisionsActivity
)
