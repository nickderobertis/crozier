

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .commit_author import CommitAuthor
from .commit_commit import CommitCommit
from .commit_committer import CommitCommitter
from .commit_parents_item import CommitParentsItem
from .commit_stats import CommitStats
from .diff_entry import DiffEntry


class Commit(UniversalBaseModel):
    """
    Commit
    """

    url: str
    sha: str
    node_id: str
    html_url: str
    comments_url: str
    commit: CommitCommit
    author: CommitAuthor
    committer: CommitCommitter
    parents: typing.List[CommitParentsItem]
    stats: typing.Optional[CommitStats] = None
    files: typing.Optional[typing.List[DiffEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
