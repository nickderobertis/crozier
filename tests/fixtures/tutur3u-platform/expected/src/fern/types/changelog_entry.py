

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .changelog_entry_content import ChangelogEntryContent


class ChangelogEntry(UniversalBaseModel):
    id: str
    title: str
    slug: str
    content: typing.Optional[ChangelogEntryContent] = None
    summary: typing.Optional[str] = None
    category: str
    version: typing.Optional[str] = None
    cover_image_url: typing.Optional[str] = None
    is_published: typing.Optional[bool] = None
    published_at: typing.Optional[dt.datetime] = None
    creator_id: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
