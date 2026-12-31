

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Collections(UniversalBaseModel):
    collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    The collection key.
    """

    icon: typing.Optional[str] = None
    note: typing.Optional[str] = None
    display_template: typing.Optional[str] = None
    hidden: typing.Optional[bool] = None
    singleton: typing.Optional[bool] = None
    translations: typing.Optional[typing.Any] = None
    archive_field: typing.Optional[str] = None
    archive_app_filter: typing.Optional[bool] = None
    archive_value: typing.Optional[str] = None
    unarchive_value: typing.Optional[str] = None
    sort_field: typing.Optional[str] = None
    accountability: typing.Optional[str] = None
    color: typing.Optional[str] = None
    item_duplication_fields: typing.Optional[typing.Any] = None
    sort: typing.Optional[int] = None
    group: typing.Optional["CollectionsGroup"] = None
    collapse: typing.Optional[str] = None
    preview_url: typing.Optional[str] = None
    versioning: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .collections_group import CollectionsGroup

update_forward_refs(Collections, CollectionsGroup=CollectionsGroup)
