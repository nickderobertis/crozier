

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class VersionInfo(UniversalBaseModel):
    major: typing.Optional[int] = None
    minor: typing.Optional[int] = None
    patch: typing.Optional[int] = None
    branch: typing.Optional[str] = None
    variant: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
