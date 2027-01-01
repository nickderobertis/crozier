

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .changelog_entry import ChangelogEntry
from .changelog_entry_list_response_pagination import ChangelogEntryListResponsePagination


class ChangelogEntryListResponse(UniversalBaseModel):
    data: typing.List[ChangelogEntry]
    pagination: ChangelogEntryListResponsePagination

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
