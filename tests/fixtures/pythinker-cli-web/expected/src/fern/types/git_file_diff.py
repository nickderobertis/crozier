

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .git_file_diff_status import GitFileDiffStatus


class GitFileDiff(UniversalBaseModel):
    """
    Single file git diff statistics
    """

    path: str = pydantic.Field()
    """
    File path
    """

    additions: int = pydantic.Field()
    """
    Number of added lines
    """

    deletions: int = pydantic.Field()
    """
    Number of deleted lines
    """

    status: GitFileDiffStatus = pydantic.Field()
    """
    File change status
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
