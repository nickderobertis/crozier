

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorizationalreadycaptured_description import AuthorizationalreadycapturedDescription
from .authorizationalreadycaptured_issue import AuthorizationalreadycapturedIssue


class Authorizationalreadycaptured(UniversalBaseModel):
    issue: typing.Optional[AuthorizationalreadycapturedIssue] = None
    description: typing.Optional[AuthorizationalreadycapturedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
