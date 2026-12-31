

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .decimalsnotsupported_description import DecimalsnotsupportedDescription
from .decimalsnotsupported_issue import DecimalsnotsupportedIssue


class Decimalsnotsupported(UniversalBaseModel):
    issue: typing.Optional[DecimalsnotsupportedIssue] = None
    description: typing.Optional[DecimalsnotsupportedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
