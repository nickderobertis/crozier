

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payeraccountlockedorclosed_description import PayeraccountlockedorclosedDescription
from .payeraccountlockedorclosed_issue import PayeraccountlockedorclosedIssue


class Payeraccountlockedorclosed(UniversalBaseModel):
    issue: typing.Optional[PayeraccountlockedorclosedIssue] = None
    description: typing.Optional[PayeraccountlockedorclosedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
