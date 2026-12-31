

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .comments_collection import CommentsCollection
from .comments_user_created import CommentsUserCreated
from .comments_user_updated import CommentsUserUpdated


class Comments(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for this single collection preset.
    """

    collection: typing.Optional[CommentsCollection] = pydantic.Field(default=None)
    """
    The collection of the item the Comment is created for.
    """

    item: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item the Comment is created for.
    """

    comment: typing.Optional[str] = pydantic.Field(default=None)
    """
    User comment. This will store the comments that show up in the right sidebar of the item edit page in the admin app.
    """

    date_created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the Comment was created.
    """

    date_updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the Comment was updated.
    """

    user_created: typing.Optional[CommentsUserCreated] = pydantic.Field(default=None)
    """
    User that created the Comment.
    """

    user_updated: typing.Optional[CommentsUserUpdated] = pydantic.Field(default=None)
    """
    User that updated the Comment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Comments)
