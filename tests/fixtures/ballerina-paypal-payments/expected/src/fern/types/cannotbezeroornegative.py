

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cannotbezeroornegative_description import CannotbezeroornegativeDescription
from .cannotbezeroornegative_issue import CannotbezeroornegativeIssue


class Cannotbezeroornegative(UniversalBaseModel):
    issue: typing.Optional[CannotbezeroornegativeIssue] = None
    description: typing.Optional[CannotbezeroornegativeDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
