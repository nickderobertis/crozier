

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invalidresourceid_description import InvalidresourceidDescription
from .invalidresourceid_issue import InvalidresourceidIssue


class Invalidresourceid(UniversalBaseModel):
    issue: typing.Optional[InvalidresourceidIssue] = None
    description: typing.Optional[InvalidresourceidDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
