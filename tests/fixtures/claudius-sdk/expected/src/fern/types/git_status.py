

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .git_file_status import GitFileStatus


class GitStatus(UniversalBaseModel):
    branch: typing.Optional[str] = None
    upstream: typing.Optional[str] = None
    ahead: float
    behind: float
    staged: typing.List[GitFileStatus]
    unstaged: typing.List[GitFileStatus]
    untracked: typing.List[GitFileStatus]
    conflicted: typing.List[GitFileStatus]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
