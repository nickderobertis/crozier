

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .git_file_diff import GitFileDiff


class GitDiffStats(UniversalBaseModel):
    """
    Git diff statistics for a work directory.
    """

    is_git_repo: bool = pydantic.Field()
    """
    Whether the directory is a git repo
    """

    has_changes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether there are uncommitted changes
    """

    total_additions: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total added lines
    """

    total_deletions: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total deleted lines
    """

    files: typing.Optional[typing.List[GitFileDiff]] = pydantic.Field(default=None)
    """
    Per-file diff stats
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message if any
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
