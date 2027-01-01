

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payeeaccountlockedorclosed_description import PayeeaccountlockedorclosedDescription
from .payeeaccountlockedorclosed_issue import PayeeaccountlockedorclosedIssue


class Payeeaccountlockedorclosed(UniversalBaseModel):
    issue: typing.Optional[PayeeaccountlockedorclosedIssue] = None
    description: typing.Optional[PayeeaccountlockedorclosedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
