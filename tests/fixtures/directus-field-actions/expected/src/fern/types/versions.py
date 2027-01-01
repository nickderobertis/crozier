

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .versions_collection import VersionsCollection
from .versions_user_created import VersionsUserCreated
from .versions_user_updated import VersionsUserUpdated


class Versions(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Primary key of the Content Version.
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    Key of the Content Version, used as the value for the "version" query parameter.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive name of the Content Version.
    """

    collection: typing.Optional[VersionsCollection] = pydantic.Field(default=None)
    """
    Name of the collection the Content Version is created on.
    """

    item: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item the Content Version is created on.
    """

    hash: typing.Optional[str] = None
    date_created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the Content Version was created.
    """

    date_updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the Content Version was last updated.
    """

    user_created: typing.Optional[VersionsUserCreated] = pydantic.Field(default=None)
    """
    User that created the Content Version.
    """

    user_updated: typing.Optional[VersionsUserUpdated] = pydantic.Field(default=None)
    """
    User that last updated the Content Version.
    """

    delta: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The current changes compared to the main version of the item.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Versions)
