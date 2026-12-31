

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .decimalprecision_description import DecimalprecisionDescription
from .decimalprecision_issue import DecimalprecisionIssue


class Decimalprecision(UniversalBaseModel):
    issue: typing.Optional[DecimalprecisionIssue] = None
    description: typing.Optional[DecimalprecisionDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
