

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RemoteRunRepoDataRequest(UniversalBaseModel):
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
