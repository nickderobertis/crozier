

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invalidcurrencycode_description import InvalidcurrencycodeDescription
from .invalidcurrencycode_issue import InvalidcurrencycodeIssue


class Invalidcurrencycode(UniversalBaseModel):
    issue: typing.Optional[InvalidcurrencycodeIssue] = None
    description: typing.Optional[InvalidcurrencycodeDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
