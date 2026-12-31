

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .presets_collection import PresetsCollection
from .presets_role import PresetsRole
from .presets_user import PresetsUser


class Presets(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for this single collection preset.
    """

    bookmark: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name for the bookmark. If this is set, the preset will be considered a bookmark.
    """

    user: typing.Optional[PresetsUser] = pydantic.Field(default=None)
    """
    The unique identifier of the user to whom this collection preset applies.
    """

    role: typing.Optional[PresetsRole] = pydantic.Field(default=None)
    """
    The unique identifier of a role in the platform. If `user` is null, this will be used to apply the collection preset or bookmark for all users in the role.
    """

    collection: typing.Optional[PresetsCollection] = pydantic.Field(default=None)
    """
    What collection this collection preset is used for.
    """

    search: typing.Optional[str] = pydantic.Field(default=None)
    """
    Search query.
    """

    layout: typing.Optional[str] = pydantic.Field(default=None)
    """
    Key of the layout that is used.
    """

    layout_query: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Layout query that's saved per layout type. Controls what data is fetched on load. These follow the same format as the JS SDK parameters.
    """

    layout_options: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Options of the views. The properties in here are controlled by the layout.
    """

    refresh_interval: typing.Optional[int] = None
    filter: typing.Optional[typing.Any] = None
    icon: typing.Optional[str] = None
    color: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Presets)
