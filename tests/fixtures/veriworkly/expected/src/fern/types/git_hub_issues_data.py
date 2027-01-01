

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .git_hub_item import GitHubItem
from .offset_pagination_meta import OffsetPaginationMeta


class GitHubIssuesData(OffsetPaginationMeta):
    items: typing.List[GitHubItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
