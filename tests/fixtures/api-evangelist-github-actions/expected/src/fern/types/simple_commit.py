

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .simple_commit_author import SimpleCommitAuthor
from .simple_commit_committer import SimpleCommitCommitter


class SimpleCommit(UniversalBaseModel):
    id: typing.Optional[str] = None
    tree_id: typing.Optional[str] = None
    message: typing.Optional[str] = None
    timestamp: typing.Optional[dt.datetime] = None
    author: typing.Optional[SimpleCommitAuthor] = None
    committer: typing.Optional[SimpleCommitCommitter] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
