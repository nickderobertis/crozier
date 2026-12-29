

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repo_exists_action import RepoExistsAction


class RepoSpecRequest(UniversalBaseModel):
    local_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The path to the Git repo on the user's machine. Relative paths are resolved relative to the parent directory of the the configuration file. Mutually exclusive with `url`
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Git repo URL. Mutually exclusive with `local_path`
    """

    branch: typing.Optional[str] = pydantic.Field(default=None)
    """
    The repo branch. Defaults to the active branch for local paths and the default branch for URLs
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    The commit hash
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The repo path inside the run container. Relative paths are resolved relative to the working directory
    """

    if_exists: typing.Optional[RepoExistsAction] = pydantic.Field(default=None)
    """
    The action to be taken if `path` exists and is not empty. One of: `error`, `skip`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
