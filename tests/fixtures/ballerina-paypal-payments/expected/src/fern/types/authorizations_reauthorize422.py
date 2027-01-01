

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorizationsreauthorize422details import Authorizationsreauthorize422Details


class AuthorizationsReauthorize422(UniversalBaseModel):
    details: typing.Optional[typing.List[Authorizationsreauthorize422Details]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
