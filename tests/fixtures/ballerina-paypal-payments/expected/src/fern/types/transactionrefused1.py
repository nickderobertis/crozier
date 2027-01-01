

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transactionrefused1description import Transactionrefused1Description
from .transactionrefused1issue import Transactionrefused1Issue


class Transactionrefused1(UniversalBaseModel):
    issue: typing.Optional[Transactionrefused1Issue] = None
    description: typing.Optional[Transactionrefused1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
