

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payeeaccountrestricted_description import PayeeaccountrestrictedDescription
from .payeeaccountrestricted_issue import PayeeaccountrestrictedIssue


class Payeeaccountrestricted(UniversalBaseModel):
    issue: typing.Optional[PayeeaccountrestrictedIssue] = None
    description: typing.Optional[PayeeaccountrestrictedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
