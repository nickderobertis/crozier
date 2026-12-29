

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunSpecRequestRepoData_Remote(UniversalBaseModel):
    """
    The repo data such as the current branch and commit.
    """

    repo_type: typing.Literal["remote"] = "remote"
    repo_name: str
    repo_branch: typing.Optional[str] = None
    repo_hash: typing.Optional[str] = None
    repo_diff: typing.Optional[bytes] = None
    repo_config_name: typing.Optional[str] = None
    repo_config_email: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunSpecRequestRepoData_Local(UniversalBaseModel):
    """
    The repo data such as the current branch and commit.
    """

    repo_type: typing.Literal["local"] = "local"
    repo_dir: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RunSpecRequestRepoData_Virtual(UniversalBaseModel):
    """
    The repo data such as the current branch and commit.
    """

    repo_type: typing.Literal["virtual"] = "virtual"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RunSpecRequestRepoData = typing_extensions.Annotated[
    typing.Union[RunSpecRequestRepoData_Remote, RunSpecRequestRepoData_Local, RunSpecRequestRepoData_Virtual],
    pydantic.Field(discriminator="repo_type"),
]
