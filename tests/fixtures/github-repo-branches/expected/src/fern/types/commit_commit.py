

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .commit_commit_tree import CommitCommitTree
from .nullable_git_user import NullableGitUser
from .verification import Verification


class CommitCommit(UniversalBaseModel):
    url: str
    author: NullableGitUser
    committer: NullableGitUser
    message: str
    comment_count: int
    tree: CommitCommitTree
    verification: typing.Optional[Verification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
