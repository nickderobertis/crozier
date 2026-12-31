

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchedGithubRepository(UniversalBaseModel):
    id: typing.Optional[int] = None
    github_configuration: typing.Optional[int] = None
    project: typing.Optional[int] = None
    repository_owner: typing.Optional[str] = None
    repository_name: typing.Optional[str] = None
    tagging_enabled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
