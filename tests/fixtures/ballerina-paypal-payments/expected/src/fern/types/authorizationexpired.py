

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorizationexpired_description import AuthorizationexpiredDescription
from .authorizationexpired_issue import AuthorizationexpiredIssue


class Authorizationexpired(UniversalBaseModel):
    issue: typing.Optional[AuthorizationexpiredIssue] = None
    description: typing.Optional[AuthorizationexpiredDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
