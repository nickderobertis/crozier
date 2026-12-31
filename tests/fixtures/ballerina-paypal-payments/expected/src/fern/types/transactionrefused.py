

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transactionrefused_description import TransactionrefusedDescription
from .transactionrefused_issue import TransactionrefusedIssue


class Transactionrefused(UniversalBaseModel):
    issue: typing.Optional[TransactionrefusedIssue] = None
    description: typing.Optional[TransactionrefusedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
