

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorizationsreauthorize400details import Authorizationsreauthorize400Details


class AuthorizationsReauthorize400(UniversalBaseModel):
    details: typing.Optional[typing.List[Authorizationsreauthorize400Details]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
