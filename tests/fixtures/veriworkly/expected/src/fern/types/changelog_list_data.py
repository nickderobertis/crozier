

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .changelog_entry import ChangelogEntry
from .offset_pagination_meta import OffsetPaginationMeta


class ChangelogListData(OffsetPaginationMeta):
    items: typing.List[ChangelogEntry]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
