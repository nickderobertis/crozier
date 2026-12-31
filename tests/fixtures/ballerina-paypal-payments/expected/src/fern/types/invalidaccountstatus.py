

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invalidaccountstatus_description import InvalidaccountstatusDescription
from .invalidaccountstatus_issue import InvalidaccountstatusIssue


class Invalidaccountstatus(UniversalBaseModel):
    issue: typing.Optional[InvalidaccountstatusIssue] = None
    description: typing.Optional[InvalidaccountstatusDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
