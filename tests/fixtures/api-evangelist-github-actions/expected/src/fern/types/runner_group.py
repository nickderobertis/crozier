

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunnerGroup(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    visibility: typing.Optional[str] = None
    default: typing.Optional[bool] = None
    runners_url: typing.Optional[str] = None
    inherited: typing.Optional[bool] = None
    allows_public_repositories: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
