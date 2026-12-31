

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorizationsvoid422details import Authorizationsvoid422Details


class AuthorizationsVoid422(UniversalBaseModel):
    details: typing.Optional[typing.List[Authorizationsvoid422Details]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
