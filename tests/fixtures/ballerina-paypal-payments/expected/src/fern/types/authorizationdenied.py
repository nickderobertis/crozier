

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorizationdenied_description import AuthorizationdeniedDescription
from .authorizationdenied_issue import AuthorizationdeniedIssue


class Authorizationdenied(UniversalBaseModel):
    issue: typing.Optional[AuthorizationdeniedIssue] = None
    description: typing.Optional[AuthorizationdeniedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
