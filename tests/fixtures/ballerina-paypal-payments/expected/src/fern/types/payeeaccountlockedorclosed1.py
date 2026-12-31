

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payeeaccountlockedorclosed1description import Payeeaccountlockedorclosed1Description


class Payeeaccountlockedorclosed1(UniversalBaseModel):
    description: typing.Optional[Payeeaccountlockedorclosed1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
